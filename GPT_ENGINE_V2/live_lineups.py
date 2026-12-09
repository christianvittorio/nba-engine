"""Licensed RotoWire/lineup feed adapter with NBA-ID and current-roster checks.

The input is a normalized JSON feed supplied privately as ROTOWIRE_LINEUPS_JSON.
It must include exactly five starters per team; additional rotation players are optional. No website scraping, credentials, or raw provider payloads are committed.
"""
import argparse
import json
import os
import re
import sqlite3
from datetime import datetime, timezone, timedelta
from urllib.request import Request, urlopen

from gpt_engine.v2.contracts import utc, iso

URL = "https://api.prop-line.com/v1/sports/basketball_nba/lineups"
MIN_ROTATION = 5
MAX_ROTATION = 12


def _current_roster(con, team_id, game_date):
    if not con.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name='gpt_v2_lineup_priors'"
    ).fetchone():
        return None
    rows = con.execute(
        "SELECT player_id,asof_date,retrieved_at FROM gpt_v2_lineup_priors "
        "WHERE team_id=? AND asof_date<=? ORDER BY asof_date DESC",
        (team_id, game_date),
    ).fetchall()
    if not rows:
        return None
    latest = rows[0][1]
    return {r[0] for r in rows if r[1] == latest}


def import_feed(con, payload, now, source):
    con.execute(
        "CREATE TABLE IF NOT EXISTS gpt_v2_live_lineups("
        "game_id TEXT,team_id TEXT,observed_at TEXT,retrieved_at TEXT,"
        "source TEXT,status TEXT,players_json TEXT,"
        "PRIMARY KEY(game_id,team_id,retrieved_at,source))"
    )
    accepted = rejected = 0
    rejection_reasons = []
    for game in payload.get("games", []):
        raw = str(game.get("source_game_id", ""))
        if not raw.isdigit():
            rejected += 1
            continue
        gid = "game:nba:" + raw.zfill(10)
        g = con.execute(
            "SELECT game_date_eastern,tip_utc,home_team_id,away_team_id,status "
            "FROM games WHERE game_id=?", (gid,)
        ).fetchone()
        if not g or g[4] != "scheduled" or now >= utc(g[1]):
            continue
        if game.get("game_date") != g[0]:
            rejected += 1
            continue
        sides = set()
        pending = []
        for team in game.get("teams", []):
            try:
                if type(team.get("home")) is not bool:
                    raise ValueError("home")
                tid = g[2] if team["home"] else g[3]
                abbrev = con.execute(
                    "SELECT current_name FROM teams WHERE team_id=?", (tid,)
                ).fetchone()
                aliases = {
                    "GS": "GSW", "NO": "NOP", "NY": "NYK", "SA": "SAS",
                    "UTAH": "UTA", "WSH": "WAS", "PHO": "PHX", "BRK": "BKN",
                }
                def code(value):
                    return aliases.get(str(value).upper(), str(value).upper())
                if not abbrev or code(abbrev[0]) != code(team.get("team_abbr")) or tid in sides:
                    raise ValueError("team mismatch")
                status = team["status"]
                if status not in ("expected", "confirmed"):
                    raise ValueError("status")
                stamp = utc(team["updated_at"])
                if not now - timedelta(hours=36) <= stamp <= now:
                    raise ValueError("stale or future")
                raw_players = team.get("players", [])
                if not isinstance(raw_players, list) or not MIN_ROTATION <= len(raw_players) <= MAX_ROTATION:
                    raise ValueError("feed must contain five starters and at most 12 players")
                players = []
                seen = set()
                for p in raw_players:
                    role = p.get("role")
                    if role not in ("starter", "rotation", "bench"):
                        raise ValueError("invalid role")
                    p_status = p.get("status", status)
                    if p_status not in ("expected", "confirmed") or p_status != status:
                        raise ValueError("invalid player source status")
                    if utc(p["since"]) > now:
                        raise ValueError("future player status")
                    pid = str(p.get("player_id", ""))
                    if not re.fullmatch(r"nba:[0-9]+", pid):
                        raise ValueError("non NBA ID")
                    pid = "player:" + pid
                    if pid in seen:
                        raise ValueError("duplicate player")
                    seen.add(pid)
                    if not con.execute(
                        "SELECT 1 FROM players WHERE player_id=?", (pid,)
                    ).fetchone():
                        raise ValueError("unknown NBA player ID")
                    players.append({
                        "player_id": pid,
                        "role": role,
                        "position": p.get("position"),
                        "source_status": p_status,
                        "since": p["since"],
                    })
                starters = [p for p in players if p["role"] == "starter"]
                if len(starters) != 5:
                    raise ValueError("exactly five starters required")
                # If the current roster table exists, reconcile every supplied
                # NBA ID against the correct team's latest daily roster.
                membership = _current_roster(con, tid, g[0])
                if membership is not None and not seen <= membership:
                    raise ValueError("RotoWire player is not on current team roster")
                sides.add(tid)
                pending.append((
                    gid, tid, iso(stamp), iso(now), source, status,
                    json.dumps(players, sort_keys=True),
                ))
            except (ValueError, KeyError, TypeError, IndexError) as error:
                rejected += 1
                rejection_reasons.append(str(error))
        # The same player cannot be assigned to both teams.
        all_ids = [p["player_id"] for row in pending for p in json.loads(row[-1])]
        if len(all_ids) != len(set(all_ids)):
            rejected += len(pending)
            continue
        for row in pending:
            con.execute(
                "INSERT OR IGNORE INTO gpt_v2_live_lineups VALUES(?,?,?,?,?,?,?)",
                row,
            )
            accepted += 1
    con.commit()
    return {
        "source": source,
        "team_lineups": accepted,
        "rejected": rejected,
        "retrieved_at": iso(now),
        "minimum_rotation_players": MIN_ROTATION,
        "rejection_reasons": rejection_reasons,
    }


def lookup(con, game, doc, now):
    if not con.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name='gpt_v2_live_lineups'"
    ).fetchone():
        return {}
    known = {
        a["player_id"]: a["normalized_status"]
        for a in doc.get("availability_reports", [])
    }
    result = {}
    seen = set()
    rows = con.execute(
        "SELECT team_id,observed_at,retrieved_at,source,status,players_json "
        "FROM gpt_v2_live_lineups WHERE game_id=? "
        "ORDER BY retrieved_at DESC,observed_at DESC",
        (game["game_id"],),
    ).fetchall()
    for tid, stamp, retrieved, source, status, raw in rows:
        if tid in seen or tid not in (game["home_team_id"], game["away_team_id"]):
            continue
        if not now - timedelta(minutes=90) <= utc(retrieved) <= now < utc(game["tip_utc"]):
            continue
        seen.add(tid)
        if not now - timedelta(hours=36) <= utc(stamp) <= utc(retrieved):
            continue
        roster = json.loads(raw)
        starters = [p for p in roster if p.get("role") == "starter"]
        if len(starters) != 5 or len(roster) < MIN_ROTATION:
            continue
        # A stale source lineup with an OUT/Doubtful starter is not usable.
        if any(known.get(p["player_id"]) in ("out", "doubtful") for p in starters):
            continue
        rotation = []
        for p in roster:
            availability = known.get(p["player_id"])
            if availability in ("out", "doubtful"):
                continue
            if availability in (None, "unknown"):
                availability = (
                    "expected_available" if p["source_status"] == "expected"
                    else "confirmed_available"
                )
            rotation.append({**p, "availability": availability})
        if len(rotation) < MIN_ROTATION:
            continue
        result[tid] = {
            "status": "CONFIRMED" if status == "confirmed" else "SOURCE_EXPECTED",
            "source": source,
            "observed_at": stamp,
            "retrieved_at": retrieved,
            "players": starters,
            "rotation": rotation,
        }
    return result


def main():
    parser = argparse.ArgumentParser()
    from pathlib import Path
    parser.add_argument("--db", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = {"status": "NOT_CONFIGURED", "team_lineups": 0}
    try:
        rotowire = os.environ.get("ROTOWIRE_LINEUPS_JSON")
        generic = os.environ.get("GPT_V2_LICENSED_LINEUPS_JSON")
        key = os.environ.get("PROPLINE_API_KEY")
        with sqlite3.connect(args.db) as con:
            con.row_factory = sqlite3.Row
            now = datetime.now(timezone.utc)
            if rotowire:
                result = import_feed(
                    con, json.loads(rotowire), now, "rotowire_licensed_normalized"
                )
            elif generic:
                result = import_feed(
                    con, json.loads(generic), now, "licensed_normalized_input"
                )
            elif key:
                request = Request(URL, headers={"X-API-Key": key, "Accept": "application/json"})
                with urlopen(request, timeout=20) as response:
                    payload = json.load(response)
                result = import_feed(con, payload, now, "propline")
    except Exception as error:
        result = {
            "status": "SOURCE_ERROR",
            "team_lineups": 0,
            "error": type(error).__name__,
        }
    args.output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result), flush=True)


if __name__ == "__main__":
    main()
