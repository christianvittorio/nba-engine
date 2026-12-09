"""Fail-closed moneyline roster/injury gate.

The gate is deliberately independent of the forecasting model. It validates
fresh source evidence and player identity before a moneyline probability can
be promoted to a decision. Missing evidence is a NO BET, never AVAILABLE.
"""
from __future__ import annotations

from datetime import datetime, timezone


def _dt(value):
    if not value:
        return None
    try:
        parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)
        return parsed.astimezone(timezone.utc)
    except (TypeError, ValueError):
        return None


def _nba_id(value):
    try:
        number = int(str(value))
        return str(number) if number > 0 else None
    except (TypeError, ValueError):
        return None


def validate_team(team, *, expected_team_id, now_utc, max_age_hours=12):
    """Validate one team record: nba_team_id, captured_at, roster, injuries."""
    errors = []
    if not isinstance(team, dict):
        return ["TEAM_EVIDENCE_MISSING"]
    if str(team.get("nba_team_id") or "") != str(expected_team_id):
        errors.append("TEAM_ID_MISMATCH")
    captured = _dt(team.get("captured_at"))
    now = _dt(now_utc)
    if captured is None or now is None:
        errors.append("ROSTER_CAPTURE_TIME_MISSING")
    elif captured > now:
        errors.append("ROSTER_CAPTURE_FROM_FUTURE")
    elif (now - captured).total_seconds() > max_age_hours * 3600:
        errors.append("ROSTER_STALE")
    roster = team.get("roster")
    injuries = team.get("injuries")
    if not isinstance(roster, list) or not roster:
        errors.append("ROSTER_MISSING")
        roster = []
    if not isinstance(injuries, list):
        errors.append("INJURY_FEED_MISSING")
        injuries = []
    ids = []
    for player in roster:
        pid = _nba_id(player.get("nba_id")) if isinstance(player, dict) else None
        if pid is None:
            errors.append("ROSTER_PLAYER_NBA_ID_MISSING")
            continue
        ids.append(pid)
        if str(player.get("nba_team_id") or expected_team_id) != str(expected_team_id):
            errors.append("PLAYER_TEAM_MEMBERSHIP_MISMATCH")
    if len(ids) != len(set(ids)):
        errors.append("DUPLICATE_NBA_PLAYER_ID")
    roster_ids = set(ids)
    injury_ids = set()
    for item in injuries:
        if not isinstance(item, dict):
            errors.append("INVALID_INJURY_ROW")
            continue
        pid = _nba_id(item.get("nba_id"))
        if pid is None:
            errors.append("INJURY_PLAYER_NBA_ID_UNRESOLVED")
            continue
        if pid not in roster_ids:
            errors.append("INJURY_PLAYER_NOT_ON_CURRENT_ROSTER")
        injury_ids.add(pid)
        status = str(item.get("status") or "unknown").strip().lower()
        if status not in {"out", "doubtful", "questionable", "probable",
                          "confirmed_available", "available"}:
            errors.append("INJURY_STATUS_UNKNOWN")
    # Coverage must explicitly account for every rostered player. A missing
    # row is not interpreted as healthy/available.
    if roster_ids - injury_ids:
        errors.append("INJURY_COVERAGE_INCOMPLETE")
    return sorted(set(errors))


def assess_moneyline_game(doc, *, now_utc, max_age_hours=12):
    """Return hard gate plus scenario metadata; never invent a probability."""
    evidence = doc.get("availability_evidence")
    if not isinstance(evidence, dict):
        return {
            "eligible": False, "decision": "NO BET — DATA INCOMPLETE",
            "errors": ["AVAILABILITY_EVIDENCE_MISSING"],
            "questionable_players": [], "out_players": [],
        }
    teams = evidence.get("teams", {})
    expected = {
        "home": doc.get("home_team_id"),
        "away": doc.get("away_team_id"),
    }
    errors = []
    all_roster_ids = {}
    for side, team_id in expected.items():
        team = teams.get(side) if isinstance(teams, dict) else None
        team_errors = validate_team(team, expected_team_id=team_id,
                                    now_utc=now_utc,
                                    max_age_hours=max_age_hours)
        errors.extend(f"{side.upper()}:{e}" for e in team_errors)
        if isinstance(team, dict) and isinstance(team.get("roster"), list):
            all_roster_ids[side] = {
                _nba_id(p.get("nba_id")) for p in team["roster"]
                if isinstance(p, dict) and _nba_id(p.get("nba_id"))
            }
    questionable, out = [], []
    for side in ("home", "away"):
        team = teams.get(side, {}) if isinstance(teams, dict) else {}
        for row in team.get("injuries", []) if isinstance(team, dict) else []:
            if not isinstance(row, dict):
                continue
            item = {"side": side, "nba_id": _nba_id(row.get("nba_id")),
                    "name": row.get("name")}
            status = str(row.get("status") or "unknown").lower()
            if status == "questionable":
                questionable.append(item)
            elif status == "out":
                out.append(item)
    eligible = not errors
    return {
        "eligible": eligible,
        "decision": "ELIGIBLE_FOR_MODEL" if eligible else "NO BET — DATA INCOMPLETE",
        "errors": sorted(set(errors)),
        "questionable_players": questionable,
        "out_players": out,
        "rotation_policy": {
            "out": "exclude_from_all_rotation_scenarios",
            "questionable": "evaluate_available_and_unavailable_scenarios",
            "unknown": "block_publication",
        },
    }
