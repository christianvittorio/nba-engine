"""Licensed RotoWire/lineup feed adapter with NBA-ID and current-roster checks.

The input is a normalized JSON feed supplied privately as ROTOWIRE_LINEUPS_JSON.
It must include exactly five starters per team; additional rotation players are optional. No website scraping, credentials, or raw provider payloads are committed.
"""
import argparse
import json
import os
import re
import sqlite3
import unicodedata
import unicodedata
from datetime import datetime, timezone, timedelta
from urllib.request import Request, urlopen
from urllib.parse import urlencode
from urllib.parse import urlencode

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
                    if p_status not in ("expected", "confirmed"):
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
                # A lineup feed confirms a role, not medical availability.
                # Without an explicit official NBA injury-report status,
                # keep the player conditional even when the lineup is confirmed.
                availability = "expected_available"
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



ROTOWIRE_LINEUPS_API = "https://api.rotowire.com/Basketball/NBA/Lineups.php"
ROTOWIRE_DEPTH_API = "https://api.rotowire.com/Basketball/NBA/DepthChart.php"


def _get(obj, *keys, default=None):
    if not isinstance(obj, dict):
        return default
    for key in keys:
        if key in obj and obj[key] is not None:
            return obj[key]
    lowered = {str(k).lower(): v for k, v in obj.items()}
    for key in keys:
        value = lowered.get(str(key).lower())
        if value is not None:
            return value
    return default


def _name_key(value):
    value = unicodedata.normalize("NFKD", str(value or ""))
    return "".join(ch.lower() for ch in value if ch.isalnum())


def _team_code(team):
    raw = _get(team, "Code", "TeamCode", "Abbreviation", "Abbr", "TeamAbbr")
    if not raw:
        raw = _get(_get(team, "Team", "team", default={}), "Code", "TeamCode", "Abbreviation", "Abbr")
    if raw:
        value = str(raw).upper()
        aliases = {
            "GS": "GSW", "NO": "NOP", "NY": "NYK", "SA": "SAS",
            "UTAH": "UTA", "WSH": "WAS", "PHO": "PHX", "BRK": "BKN",
        }
        return aliases.get(value, value)
    return None


def _lineup_status(value):
    if isinstance(value, bool):
        return "confirmed" if value else "expected"
    if value is None or str(value).strip() == "":
        return "expected"
    value = str(value).strip().lower()
    if any(token in value for token in ("confirm", "official", "locked")):
        return "confirmed"
    if any(token in value for token in ("expect", "project", "probable", "tentative", "active")):
        return "expected"
    if value in ("false", "no", "0"):
        return "expected"
    raise ValueError("unrecognized RotoWire lineup status")


def _historical_player_name(con, player_id):
    # Some newly drafted players are present in current-roster membership before
    # the season roster-name lookup is populated. Player box-score rows retain
    # the source name in stats_json, so use that as a name-only fallback.
    if not con.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name='player_game_stats'"
    ).fetchone():
        return None
    rows = con.execute(
        "SELECT stats_json FROM player_game_stats WHERE player_id=? "
        "ORDER BY season DESC,game_id DESC LIMIT 8",
        (player_id,),
    ).fetchall()
    for (raw,) in rows:
        try:
            obj = json.loads(raw)
        except (TypeError, ValueError):
            continue
        for key in ("player", "player_name", "name", "full_name", "canonical_name"):
            value = obj.get(key)
            if isinstance(value, str) and value.strip():
                return value.strip()
    return None


def _current_roster_name_map(con, team_id, game_date):
    if not con.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name='gpt_v2_lineup_priors'"
    ).fetchone():
        raise ValueError("current NBA roster table missing while mapping RotoWire names")
    rows = con.execute(
        "SELECT p.player_id,p.canonical_name FROM gpt_v2_lineup_priors r "
        "LEFT JOIN players p ON p.player_id=r.player_id "
        "WHERE r.team_id=? AND r.asof_date=("
        "SELECT max(asof_date) FROM gpt_v2_lineup_priors "
        "WHERE team_id=? AND asof_date<=?)",
        (team_id, team_id, game_date),
    ).fetchall()
    exact = {}
    by_last_initial = {}
    suffixes = {"jr", "sr", "ii", "iii", "iv"}
    for pid, canonical in rows:
        canonical = canonical or _historical_player_name(con, pid)
        if not canonical:
            continue
        exact.setdefault(_name_key(canonical), []).append(pid)
        parts = str(canonical).split()
        if len(parts) < 2:
            continue
        first = _name_key(parts[0])[:1]
        last_parts = parts[1:]
        if last_parts and _name_key(last_parts[-1]) in suffixes:
            last_parts = last_parts[:-1]
        last_keys = {_name_key(" ".join(last_parts))}
        # Roster labels can include middle initials (e.g. "Mikel J. Brown")
        # while RotoWire displays only first and last names. Index both the
        # complete surname tail and its final token; ambiguity still fails closed.
        if last_parts:
            last_keys.add(_name_key(last_parts[-1]))
        for last_key in last_keys:
            if last_key:
                by_last_initial.setdefault((last_key, first), []).append(pid)
    return exact, by_last_initial


def _map_rotowire_player(con, team_id, game_date, player):
    direct = _get(player, "NBAId", "NbaId", "NBA_ID", "NBAPlayerId", "NBAPlayerID")
    if direct is not None and str(direct).isdigit():
        candidate = "player:nba:" + str(direct)
        member = con.execute(
            "SELECT 1 FROM gpt_v2_lineup_priors WHERE player_id=? AND team_id=? "
            "AND asof_date=(SELECT max(asof_date) FROM gpt_v2_lineup_priors "
            "WHERE team_id=? AND asof_date<=?)",
            (candidate, team_id, team_id, game_date),
        ).fetchone()
        if member:
            return candidate
        raise ValueError("RotoWire NBA ID does not match current team membership")
    first = _get(player, "FirstName", "First", "first_name")
    last = _get(player, "LastName", "Last", "last_name")
    full = _get(player, "Name", "PlayerName", "FullName")
    if (not first or not last) and full:
        parts = str(full).split()
        if len(parts) >= 2:
            first, last = parts[0], " ".join(parts[1:])
    if not first or not last:
        raise ValueError("RotoWire player name missing; cannot reconcile NBA player ID")
    exact, by_last_initial = _current_roster_name_map(con, team_id, game_date)
    full_key = _name_key(str(first) + " " + str(last))
    matches = exact.get(full_key, [])
    if not matches:
        last_parts = str(last).split()
        suffixes = {"jr", "sr", "ii", "iii", "iv"}
        if last_parts and _name_key(last_parts[-1]) in suffixes:
            last_parts = last_parts[:-1]
        matches = by_last_initial.get((_name_key(" ".join(last_parts)), _name_key(first)[:1]), [])
    if len(matches) != 1:
        roster_rows = con.execute(
            "SELECT r.player_id,p.canonical_name FROM gpt_v2_lineup_priors r "
            "LEFT JOIN players p ON p.player_id=r.player_id "
            "WHERE r.team_id=? AND r.asof_date=("
            "SELECT max(asof_date) FROM gpt_v2_lineup_priors "
            "WHERE team_id=? AND asof_date<=?)",
            (team_id,team_id,game_date),
        ).fetchall()
        diagnostic = []
        for candidate_id, candidate_name in roster_rows:
            history_name = _historical_player_name(con,candidate_id)
            combined = " ".join(x for x in (candidate_name,history_name) if x)
            if (not combined or _name_key(last) in _name_key(combined)
                    or _name_key(first)[:1] in _name_key(combined)[:1]):
                diagnostic.append({
                    "player_id":candidate_id,"canonical_name":candidate_name,
                    "box_score_name":history_name,
                })
        raise ValueError(
            "RotoWire player name did not map uniquely to current NBA roster: "
            + str(first) + " " + str(last)
            + f"; team_id={team_id}; roster_rows={len(roster_rows)}; "
            + f"candidate_diagnostics={diagnostic[:12]}"
        )
    return matches[0]


def _team_players(team_obj, game_obj, prefix):
    for key in ("Players", "Lineup", "Starters", "StartingLineup", "StartingPlayers"):
        value = _get(team_obj, key)
        if isinstance(value, list):
            return value
        if isinstance(value, dict):
            nested = _get(value, "Players", "Starters", "StartingLineup")
            if isinstance(nested, list):
                return nested
    for key in (prefix + "Players", prefix + "Lineup", prefix + "Starters"):
        value = _get(game_obj, key)
        if isinstance(value, list):
            return value
    return []


def _team_objects(game_obj):
    home = _get(game_obj, "HomeTeam", "Home", "home_team", "homeTeam")
    away = _get(game_obj, "AwayTeam", "Away", "away_team", "awayTeam")
    if isinstance(home, str):
        home = {"Code": home, "Players": _get(game_obj, "HomePlayers", "HomeLineup", "HomeStarters"), "Status": _get(game_obj, "HomeStatus")}
    if isinstance(away, str):
        away = {"Code": away, "Players": _get(game_obj, "AwayPlayers", "AwayLineup", "AwayStarters"), "Status": _get(game_obj, "AwayStatus")}
    if isinstance(home, dict) and isinstance(away, dict):
        return home, away
    teams = _get(game_obj, "Teams", "teams")
    if isinstance(teams, list):
        for team in teams:
            flag = _get(team, "Home", "IsHome", "home", "is_home")
            if flag is True:
                home = team
            elif flag is False:
                away = team
    if isinstance(home, dict) and isinstance(away, dict):
        return home, away
    raise ValueError("RotoWire API game is missing explicit home/away team objects")



def _import_rotowire_depth_chart(depth_payload, con, code_to_id, scheduled, now):
    teams = _get(depth_payload, "Teams", "teams")
    if not isinstance(teams, list):
        raise ValueError("RotoWire depth-chart API response has no Teams array")
    by_code = {_team_code(team): team for team in teams if _team_code(team)}
    team_dates = {}
    for game in scheduled:
        for team_id in (game["home_team_id"], game["away_team_id"]):
            team_dates.setdefault(team_id, set()).add(str(game["game_date_eastern"])[:10])
    con.execute(
        "CREATE TABLE IF NOT EXISTS gpt_v2_rotowire_depth_roster("
        "team_id TEXT,game_date TEXT,player_id TEXT,position TEXT,depth_rank INTEGER,"
        "overall_rank INTEGER,rotowire_player_id TEXT,retrieved_at TEXT,source TEXT,"
        "PRIMARY KEY(team_id,game_date,player_id,retrieved_at))"
    )
    summary = {}
    for team_id, dates in team_dates.items():
        code = next((c for c, tid in code_to_id.items() if tid == team_id), None)
        team = by_code.get(code)
        if not team:
            raise ValueError("RotoWire depth chart missing current team: " + str(code))
        raw_players = _get(team, "Players", "players")
        if not isinstance(raw_players, list):
            raise ValueError("RotoWire depth chart has no Players array for " + str(code))
        mapped = []
        for player in raw_players:
            pid = _map_rotowire_player(con, team_id, sorted(dates)[0], player)
            try:
                rank = int(_get(player, "Rank", "rank", default=99))
            except (ValueError, TypeError):
                rank = 99
            try:
                overall = int(_get(player, "_Rank", "OverallRank", "overall_rank", default=rank))
            except (ValueError, TypeError):
                overall = rank
            mapped.append({
                "player_id": pid,
                "position": _get(player, "Position", "Pos"),
                "depth_rank": rank,
                "overall_rank": overall,
                "rotowire_player_id": str(_get(player, "Id", "PlayerId", default="")),
            })
        if len(mapped) < 8 or len({p["player_id"] for p in mapped}) != len(mapped):
            raise ValueError("RotoWire depth chart has fewer than 8 unique mapped players for " + str(code))
        for game_date in dates:
            for player in mapped:
                con.execute(
                    "INSERT OR REPLACE INTO gpt_v2_rotowire_depth_roster VALUES(?,?,?,?,?,?,?,?,?)",
                    (team_id,game_date,player["player_id"],player["position"],
                     player["depth_rank"],player["overall_rank"],
                     player["rotowire_player_id"],iso(now),"rotowire_api")
                )
        summary[code] = len(mapped)
    con.commit()
    return summary

def _normalize_rotowire_api(payload, depth_payload, con, now):
    if not isinstance(payload, dict):
        raise ValueError("RotoWire lineups API response is not an object")
    raw_games = _get(payload, "Games", "games", "Lineups", "lineups")
    if not isinstance(raw_games, list):
        raise ValueError("RotoWire lineups API response has no Games array")
    team_rows = con.execute("SELECT team_id,current_name FROM teams").fetchall()
    code_to_id = {}
    for team_id, raw_code in team_rows:
        code = str(raw_code).upper()
        aliases = {
            "GS": "GSW", "NO": "NOP", "NY": "NYK", "SA": "SAS",
            "UTAH": "UTA", "WSH": "WAS", "PHO": "PHX", "BRK": "BKN",
        }
        code_to_id[aliases.get(code, code)] = team_id
    scheduled = [
        dict(row) for row in con.execute(
            "SELECT game_id,game_date_eastern,tip_utc,home_team_id,away_team_id "
            "FROM games WHERE status='scheduled' AND tip_utc>?",
            (iso(now),),
        ).fetchall()
    ]
    schedule = {}
    for game in scheduled:
        hcode = next((c for c, tid in code_to_id.items() if tid == game["home_team_id"]), None)
        acode = next((c for c, tid in code_to_id.items() if tid == game["away_team_id"]), None)
        if hcode and acode:
            schedule[(str(game["game_date_eastern"])[:10], acode, hcode)] = game
    depth_summary = _import_rotowire_depth_chart(
        depth_payload, con, code_to_id, scheduled, now
    )
    top_date = _get(payload, "Date", "date")
    normalized_games = []
    for raw_game in raw_games:
        home_obj, away_obj = _team_objects(raw_game)
        home_code, away_code = _team_code(home_obj), _team_code(away_obj)
        if not home_code or not away_code:
            raise ValueError("RotoWire API game is missing home/away team codes")
        game_date = _get(raw_game, "Date", "GameDate", "date", "game_date", default=top_date)
        if game_date:
            game_date = str(game_date)[:10]
        game = schedule.get((game_date, away_code, home_code)) if game_date else None
        if game is None:
            matches = [
                value for (date, away, home), value in schedule.items()
                if away == away_code and home == home_code
            ]
            if len(matches) == 1:
                game = matches[0]
                game_date = str(game["game_date_eastern"])[:10]
        if game is None:
            continue
        updated = (
            _get(raw_game, "UpdatedAt", "LastUpdated", "DateTime", "Updated")
            or _get(payload, "UpdatedAt", "LastUpdated")
            or iso(now)
        )
        try:
            updated = iso(utc(str(updated)))
        except (ValueError, TypeError):
            updated = iso(now)
        teams = []
        for is_home, team_obj, code, prefix in (
            (True, home_obj, home_code, "Home"),
            (False, away_obj, away_code, "Away"),
        ):
            team_id = code_to_id.get(code)
            if not team_id:
                raise ValueError("RotoWire team code is not in NBA team map: " + code)
            players = _team_players(team_obj, raw_game, prefix)
            if not players:
                raise ValueError("RotoWire API returned no player list for " + code)
            team_status = _lineup_status(
                _get(team_obj, "LineupStatus", "Status", "StarterStatus", "Confirmed")
            )
            normalized_players = []
            starter_count = 0
            for player in players:
                if not isinstance(player, dict):
                    raise ValueError("RotoWire player row is not an object")
                role_raw = _get(player, "Role", "LineupRole", "RosterRole")
                starter_flag = _get(player, "Starter", "IsStarter", "Starting", "IsStarting")
                if role_raw is not None:
                    role_text = str(role_raw).lower()
                    if "start" in role_text:
                        role = "starter"
                    elif "bench" in role_text or "rotation" in role_text:
                        role = "rotation"
                    else:
                        raise ValueError("unrecognized RotoWire player role")
                elif starter_flag is not None:
                    role = "starter" if bool(starter_flag) else "rotation"
                elif len(players) == 5:
                    role = "starter"
                else:
                    raise ValueError("RotoWire API player roles missing for list larger than five")
                if role == "starter":
                    starter_count += 1
                player_status = _lineup_status(
                    _get(player, "LineupStatus", "Status", "Availability", default=team_status)
                )
                pid = _map_rotowire_player(con, team_id, str(game["game_date_eastern"]), player)
                normalized_players.append({
                    "player_id": "nba:" + pid.split(":")[-1],
                    "role": role,
                    "status": player_status,
                    "position": _get(player, "Position", "Pos"),
                    "since": updated,
                })
            if starter_count != 5:
                raise ValueError("RotoWire API did not provide exactly five starters for " + code)
            teams.append({
                "home": is_home,
                "team_abbr": code,
                "status": team_status,
                "updated_at": updated,
                "players": normalized_players,
            })
        normalized_games.append({
            "source_game_id": game["game_id"].split(":")[-1],
            "game_date": str(game["game_date_eastern"])[:10],
            "teams": teams,
        })
    if not normalized_games:
        raise ValueError("RotoWire API response had no matchups matching the current NBA schedule")
    return {"games": normalized_games, "depth_chart_summary": depth_summary}


def _fetch_rotowire_lineups(api_key):
    query = urlencode({"key": api_key, "format": "json"})
    url = ROTOWIRE_LINEUPS_API + "?" + query
    request = Request(
        url,
        headers={"Accept": "application/json", "User-Agent": "GPT-Engine/1.0"},
    )
    with urlopen(request, timeout=25) as response:
        payload = json.load(response)
    return payload


def _fetch_rotowire_endpoint(endpoint, api_key):
    query = urlencode({"key": api_key, "format": "json"})
    url = endpoint + "?" + query
    request = Request(
        url,
        headers={"Accept": "application/json", "User-Agent": "GPT-Engine/1.0"},
    )
    with urlopen(request, timeout=25) as response:
        return json.load(response)

def main():
    parser = argparse.ArgumentParser()
    from pathlib import Path
    parser.add_argument("--db", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = {"status": "NOT_CONFIGURED", "team_lineups": 0}
    try:
        rotowire = os.environ.get("ROTOWIRE_LINEUPS_JSON")
        rotowire_key = os.environ.get("ROTOWIRE_API_KEY")
        generic = os.environ.get("GPT_V2_LICENSED_LINEUPS_JSON")
        key = os.environ.get("PROPLINE_API_KEY")
        with sqlite3.connect(args.db) as con:
            con.row_factory = sqlite3.Row
            now = datetime.now(timezone.utc)
            if rotowire_key:
                lineups_payload = _fetch_rotowire_endpoint(ROTOWIRE_LINEUPS_API, rotowire_key)
                depth_payload = _fetch_rotowire_endpoint(ROTOWIRE_DEPTH_API, rotowire_key)
                normalized = _normalize_rotowire_api(lineups_payload, depth_payload, con, now)
                result = import_feed(con, normalized, now, "rotowire_licensed_normalized")
                result["depth_chart"] = normalized["depth_chart_summary"]
                result["source"] = "rotowire_api"
            elif rotowire:
                result = import_feed(con, json.loads(rotowire), now, "rotowire_licensed_normalized")
            elif generic:
                result = import_feed(con, json.loads(generic), now, "licensed_normalized_input")
            elif key:
                request = Request(URL, headers={"X-API-Key": key, "Accept": "application/json"})
                with urlopen(request, timeout=20) as response:
                    payload = json.load(response)
                result = import_feed(con, payload, now, "propline")
            else:
                # Public RotoWire HTML is the default source. No API credential
                # or subscriber session is required for today's public lineup page.
                from GPT_ENGINE_V2.rotowire_public import fetch_public_lineups
                payload = fetch_public_lineups(con, now)
                result = import_feed(con, payload, now, "rotowire_public_html")
                result["source_url"] = payload["source_url"]
                result["slate_date"] = payload["slate_date"]
    except Exception as error:
        result = {
            "status": "SOURCE_ERROR",
            "team_lineups": 0,
            "error": type(error).__name__,
            "detail": str(error) if isinstance(error, ValueError) else None,
        }
    args.output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result), flush=True)


if __name__ == "__main__":
    main()
