"""Import timestamped official NBA injury-report PDF rows.

The NBA.com report index is the primary live source. The delayed public parquet
archive remains a fallback only. Missing or unresolved player IDs never become
available by default.
"""
from datetime import datetime, timedelta, timezone
from html.parser import HTMLParser
import argparse
import hashlib
import io
import json
import re
from pathlib import Path
import sqlite3
import unicodedata
from urllib.parse import urljoin, urlparse
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

import duckdb
from pypdf import PdfReader

from gpt_engine.v2.contracts import iso, utc
from gpt_engine.v2.warehouse import register_source, asof_availability
from GPT_ENGINE_V2.learning import identifier

SOURCE = "nba_official_injury_report"
REPORT_INDEX = "https://www.nba.com/players/injury-report"
BASE = "https://ak-static.cms.nba.com/referee/injury"
MANILA = ZoneInfo("Asia/Manila")
EASTERN = ZoneInfo("America/New_York")
STATUS = {
    "out": "out",
    "doubtful": "doubtful",
    "questionable": "questionable",
    "probable": "probable",
    "available": "confirmed_available",
}
TEAM_NAMES = {
    "Atlanta Hawks": "ATL", "Boston Celtics": "BOS",
    "Brooklyn Nets": "BKN", "Charlotte Hornets": "CHA",
    "Chicago Bulls": "CHI", "Cleveland Cavaliers": "CLE",
    "Dallas Mavericks": "DAL", "Denver Nuggets": "DEN",
    "Detroit Pistons": "DET", "Golden State Warriors": "GSW",
    "Houston Rockets": "HOU", "Indiana Pacers": "IND",
    "LA Clippers": "LAC", "Los Angeles Clippers": "LAC",
    "Los Angeles Lakers": "LAL", "Memphis Grizzlies": "MEM",
    "Miami Heat": "MIA", "Milwaukee Bucks": "MIL",
    "Minnesota Timberwolves": "MIN", "New Orleans Pelicans": "NOP",
    "New York Knicks": "NYK", "Oklahoma City Thunder": "OKC",
    "Orlando Magic": "ORL", "Philadelphia 76ers": "PHI",
    "Phoenix Suns": "PHX", "Portland Trail Blazers": "POR",
    "Sacramento Kings": "SAC", "San Antonio Spurs": "SAS",
    "Toronto Raptors": "TOR", "Utah Jazz": "UTA",
    "Washington Wizards": "WAS",
}
ALIASES = {
    "GS": "GSW", "NO": "NOP", "NY": "NYK", "SA": "SAS",
    "UTAH": "UTA", "WSH": "WAS", "PHO": "PHX", "BRK": "BKN",
}
LINK_RE = re.compile(
    r"Injury-Report_(\d{4}-\d{2}-\d{2})_(\d{2})_(\d{2})(AM|PM)\.pdf",
    re.I,
)
HEADER_RE = re.compile(
    r"(\d{2}/\d{2}/\d{4})\s+(\d{2}:\d{2})\s*\(ET\)\s*"
    r"([A-Z]{2,3})@([A-Z]{2,3})",
    re.I,
)
PLAYER_RE = re.compile(
    r"(?P<last>[A-ZÀ-ÖØ-Þ][\wÀ-ÖØ-öø-ÿ'.-]*(?:\s+(?:Jr\.|Sr\.|II|III|IV))?),"
    r"\s*(?P<first>[A-ZÀ-ÖØ-Þ][\wÀ-ÖØ-öø-ÿ'.-]+)\s+"
    r"(?P<status>Out|Doubtful|Questionable|Probable|Available)\b",
    re.I,
)


class _Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() != "a":
            return
        href = dict(attrs).get("href")
        if href and "Injury-Report_" in href and href.lower().endswith(".pdf"):
            self.hrefs.append(href)


def _latest_report_url(now):
    request = Request(
        REPORT_INDEX,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; GPT-Engine/1.0)",
            "Accept": "text/html",
        },
    )
    with urlopen(request, timeout=25) as response:
        html = response.read().decode("utf-8", errors="replace")
    parser = _Links()
    parser.feed(html)
    candidates = []
    local_now = now.astimezone(EASTERN)
    for href in parser.hrefs:
        match = LINK_RE.search(urlparse(href).path)
        if not match:
            continue
        day, hour, minute, ampm = match.groups()
        stamp = datetime.strptime(
            f"{day} {hour}:{minute} {ampm.upper()}",
            "%Y-%m-%d %I:%M %p",
        ).replace(tzinfo=EASTERN)
        if stamp <= local_now and local_now - stamp <= timedelta(hours=12):
            candidates.append((stamp, urljoin(REPORT_INDEX, href)))
    if not candidates:
        raise ValueError("No fresh official NBA injury PDF is linked for the current window")
    return max(candidates, key=lambda item: item[0])


def _name_key(value):
    value = unicodedata.normalize("NFKD", str(value or ""))
    value = "".join(ch for ch in value if not unicodedata.combining(ch))
    value = value.casefold()
    return re.sub(r"[^a-z0-9]+", "", value)


def _parse_report_text(text, report_time, games, con):
    team_ids = {}
    for team_id, code in con.execute(
        "SELECT team_id,current_name FROM teams WHERE current_name IS NOT NULL"
    ).fetchall():
        code = ALIASES.get(str(code).upper(), str(code).upper())
        team_ids[code] = team_id
    game_by_key = {}
    for gid, game in games.items():
        # Team IDs, not abbreviations, are stored in games. Resolve through
        # teams.current_name to avoid relying on display-name aliases.
        home_code = con.execute(
            "SELECT current_name FROM teams WHERE team_id=?", (game["home_team_id"],)
        ).fetchone()
        away_code = con.execute(
            "SELECT current_name FROM teams WHERE team_id=?", (game["away_team_id"],)
        ).fetchone()
        if not home_code or not away_code:
            continue
        h = ALIASES.get(str(home_code[0]).upper(), str(home_code[0]).upper())
        a = ALIASES.get(str(away_code[0]).upper(), str(away_code[0]).upper())
        game_by_key[(str(game["game_date_eastern"])[:10], a, h)] = (gid, game)

    player_rows = con.execute(
        "SELECT player_id,canonical_name FROM players WHERE canonical_name IS NOT NULL"
    ).fetchall()
    global_names = {}
    for pid, name in player_rows:
        global_names.setdefault(_name_key(name), []).append(pid)

    rows = []
    unresolved = []
    for match in PLAYER_RE.finditer(text):
        before = text[:match.start()]
        headers = list(HEADER_RE.finditer(before))
        if not headers:
            continue
        header = headers[-1]
        date_text, _, away_code, home_code = header.groups()
        game_date = datetime.strptime(date_text, "%m/%d/%Y").date().isoformat()
        away_code = ALIASES.get(away_code.upper(), away_code.upper())
        home_code = ALIASES.get(home_code.upper(), home_code.upper())
        selected = game_by_key.get((game_date, away_code, home_code))
        if not selected:
            continue
        gid, game = selected
        segment = text[header.end():match.start()]
        team_occurrences = []
        for team_name, code in TEAM_NAMES.items():
            for found in re.finditer(re.escape(team_name), segment, re.I):
                team_occurrences.append((found.start(), code))
        if not team_occurrences:
            continue
        code = max(team_occurrences, key=lambda item: item[0])[1]
        code = ALIASES.get(code, code)
        team_id = team_ids.get(code)
        if team_id not in (game["home_team_id"], game["away_team_id"]):
            continue

        last = match.group("last").strip()
        first = match.group("first").strip()
        canonical = f"{first} {last}"
        key = _name_key(canonical)
        matches = global_names.get(key, [])
        # If a player name is duplicated, use current daily roster membership
        # to disambiguate; otherwise fail closed and leave the status unresolved.
        if len(matches) > 1 and con.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='gpt_v2_lineup_priors'"
        ).fetchone():
            members = {
                r[0] for r in con.execute(
                    "SELECT player_id FROM gpt_v2_lineup_priors WHERE team_id=? "
                    "AND asof_date=(SELECT max(asof_date) FROM gpt_v2_lineup_priors WHERE team_id=?)",
                    (team_id, team_id),
                ).fetchall()
            }
            matches = [pid for pid in matches if pid in members]
        if len(matches) != 1:
            unresolved.append({"game_id":gid,"team_id":team_id,"player_name":canonical})
            continue
        rows.append({
            "game_id": gid,
            "team_id": team_id,
            "player_id": matches[0],
            "report_time": report_time,
            "status": match.group("status").lower(),
        })
    return rows, unresolved


def _capture_official_pdf(con, games, now):
    report_time, url = _latest_report_url(now)
    request = Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (compatible; GPT-Engine/1.0)"},
    )
    with urlopen(request, timeout=25) as response:
        payload = response.read()
    reader = PdfReader(io.BytesIO(payload))
    text = "\n".join(page.extract_text() or "" for page in reader.pages)
    rows, unresolved = _parse_report_text(text, report_time, games, con)
    if not rows:
        raise ValueError("Latest official NBA PDF contained no mapped rows for today's games")
    return rows, {
        "source_url": url,
        "report_time": iso(report_time),
        "unresolved_player_names": unresolved,
        "rows_parsed": len(rows),
    }


def import_rows(con, rows, games, retrieved):
    # Latest report version for each game; never mix stale statuses from
    # multiple report versions.
    grouped = {}
    for row in rows:
        gid = "game:nba:" + identifier(row["game_id"]).zfill(10)
        game = games.get(gid)
        if not game:
            continue
        stamp = iso(row["report_time"])
        if not utc(stamp) <= utc(retrieved) < utc(game["tip_utc"]):
            continue
        if utc(retrieved) - utc(stamp) > timedelta(hours=12):
            continue
        previous = grouped.get(gid)
        if previous is None or stamp > previous[0]:
            grouped[gid] = (stamp, [row])
        elif stamp == previous[0]:
            previous[1].append(row)

    register_source(
        con,
        SOURCE,
        "NBA official injury report PDF via NBA.com",
        REPORT_INDEX,
    )
    imported = missing = 0
    for gid, (stamp, items) in grouped.items():
        game = games[gid]
        for row in items:
            player = "player:nba:" + identifier(row["player_id"])
            team = "team:nba:" + identifier(row["team_id"])
            status = STATUS.get(str(row["status"]).lower())
            if (
                team not in (game["home_team_id"], game["away_team_id"])
                or not status
                or not con.execute("SELECT 1 FROM players WHERE player_id=?", (player,)).fetchone()
            ):
                missing += 1
                continue
            report_id = "official:" + hashlib.sha256(
                json.dumps([gid, player, stamp, status]).encode()
            ).hexdigest()[:32]
            con.execute(
                "INSERT OR IGNORE INTO availability_reports("
                "report_id,game_id,player_id,provider_status,normalized_status,"
                "is_confirmed,report_utc,source_id,source_timestamp,retrieved_at_utc,"
                "quality_flags_json) VALUES(?,?,?,?,?,?,?,?,?,?,?)",
                (
                    report_id, gid, player, str(row["status"]), status,
                    int(status == "confirmed_available"), stamp, SOURCE, stamp,
                    retrieved,
                    json.dumps(["nba_official_report_pdf", "not_confirmed_starting_lineup", "team:" + team]),
                ),
            )
            imported += 1
    con.commit()
    team_coverage = {}
    for gid, (stamp, _) in grouped.items():
        flags_rows = con.execute(
            "SELECT quality_flags_json FROM availability_reports "
            "WHERE game_id=? AND source_id=? AND report_utc=?",
            (gid, SOURCE, stamp),
        ).fetchall()
        team_coverage[gid] = sorted({
            flag[5:]
            for item in flags_rows
            for flag in json.loads(item[0] or "[]")
            if flag.startswith("team:")
        })
    return {
        "rows": imported,
        "unresolved": missing,
        "game_reports": {gid: stamp for gid, (stamp, _) in grouped.items()},
        "team_coverage": team_coverage,
        "retrieved_at": retrieved,
        "source": SOURCE,
        "coverage_limit": "Only players explicitly listed on the latest official report are assigned an injury status; unlisted players are not marked confirmed available.",
    }


def capture(con, target_day=None):
    con.row_factory = sqlite3.Row
    now = datetime.now(timezone.utc)
    day = datetime.fromisoformat(target_day).date() if target_day else now.astimezone(MANILA).date()
    games = {
        game["game_id"]: dict(game)
        for game in con.execute(
            "SELECT * FROM games WHERE status='scheduled' AND tip_utc IS NOT NULL"
        )
        if utc(game["tip_utc"]) > now
        and utc(game["tip_utc"]).astimezone(MANILA).date() == day
    }
    if not games:
        return {
            "rows": 0,
            "source": SOURCE,
            "retrieved_at": iso(now),
            "coverage_limit": "No future scheduled games for the target Manila date.",
        }
    try:
        rows, audit = _capture_official_pdf(con, games, now)
        retrieved=iso(datetime.now(timezone.utc))
        result = import_rows(con, rows, games, retrieved)
        con.execute(
            "CREATE TABLE IF NOT EXISTS gpt_v2_official_injury_audit("
            "game_id TEXT PRIMARY KEY,report_utc TEXT,retrieved_at_utc TEXT,"
            "source_url TEXT,unresolved_names_json TEXT,parsed_rows INTEGER)"
        )
        for gid in games:
            unresolved=[x for x in audit["unresolved_player_names"] if x["game_id"]==gid]
            con.execute(
                "INSERT OR REPLACE INTO gpt_v2_official_injury_audit VALUES(?,?,?,?,?,?)",
                (gid,audit["report_time"],retrieved,audit["source_url"],
                 json.dumps(unresolved),sum(1 for row in rows if row["game_id"]==gid))
            )
        con.commit()
        result.update(audit)
        return result
    except Exception as pdf_error:
        # Delayed archive fallback is retained, but its timestamp/coverage is
        # never described as a current official report if no rows are found.
        rows = []
        with duckdb.connect() as db:
            for season in sorted({game["season"] for game in games.values()}):
                ids = [
                    identifier(gid).zfill(10)
                    for gid, game in games.items()
                    if game["season"] == season
                ]
                url = f"{BASE}/injury_report/season={season}/data.parquet"
                frame = db.execute(
                    "SELECT game_id,team_id,player_id,report_time,status "
                    "FROM read_parquet(?) "
                    "WHERE lpad(CAST(game_id AS VARCHAR),10,'0') IN (SELECT unnest(?)) "
                    "AND report_time <= ?",
                    [url, ids, now],
                ).df()
                rows.extend(frame.to_dict("records"))
        retrieved=iso(datetime.now(timezone.utc))
        result = import_rows(con, rows, games, retrieved)
        con.execute(
            "CREATE TABLE IF NOT EXISTS gpt_v2_official_injury_audit("
            "game_id TEXT PRIMARY KEY,report_utc TEXT,retrieved_at_utc TEXT,"
            "source_url TEXT,unresolved_names_json TEXT,parsed_rows INTEGER)"
        )
        for gid in games:
            stamp=result.get("game_reports",{}).get(gid,retrieved)
            con.execute(
                "INSERT OR REPLACE INTO gpt_v2_official_injury_audit VALUES(?,?,?,?,?,?)",
                (gid,stamp,retrieved,"delayed_nba_stats_archive",
                 json.dumps([{"reason":"latest_official_pdf_not_captured",
                              "error":type(pdf_error).__name__}]),
                 sum(1 for row in rows if "game_id" in row and
                     "game:nba:"+identifier(row["game_id"]).zfill(10)==gid))
            )
        con.commit()
        result["pdf_source_error"] = type(pdf_error).__name__
        result["fallback"] = "delayed_nba_stats_archive"
        return result


def official_asof(con, game_id, cutoff):
    result = {row["player_id"]: row for row in asof_availability(con, game_id, cutoff)}
    rows = con.execute(
        "SELECT player_id,normalized_status,provider_status,report_utc,source_id,"
        "source_timestamp,retrieved_at_utc,quality_flags_json "
        "FROM availability_reports WHERE game_id=? AND source_id=? "
        "AND report_utc<=? AND retrieved_at_utc<=? ORDER BY report_utc DESC",
        (game_id, SOURCE, cutoff, cutoff),
    ).fetchall()
    if rows:
        latest = rows[0]["report_utc"]
        if utc(cutoff) - utc(latest) <= timedelta(hours=12):
            for row in rows:
                if row["report_utc"] != latest:
                    continue
                value = dict(row)
                flags = json.loads(value.get("quality_flags_json") or "[]")
                value["team_id"] = next(
                    (flag[5:] for flag in flags if flag.startswith("team:")),
                    None,
                )
                old = result.get(value["player_id"])
                if (
                    not old
                    or old["normalized_status"] == "unknown"
                    or utc(old["report_utc"]) <= utc(value["report_utc"])
                ):
                    result[value["player_id"]] = value
    return list(result.values())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--db", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--target-day")
    args = parser.parse_args()
    try:
        with sqlite3.connect(args.db) as con:
            report = capture(con, args.target_day)
    except Exception as error:
        report = {
            "source": SOURCE,
            "rows": 0,
            "error": type(error).__name__,
            "coverage_limit": "Official source unavailable; no injuries or active statuses fabricated.",
        }
        args.output.write_text(json.dumps(report, indent=2))
        print(json.dumps(report), flush=True)
        return 1
    args.output.write_text(json.dumps(report, indent=2))
    print(json.dumps(report), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
