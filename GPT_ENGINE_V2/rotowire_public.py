"""Public RotoWire NBA starting-lineup page scraper.

Only fetches the publicly accessible current-day lineup page. It does not
request authenticated API endpoints or subscriber-only tomorrow/depth-chart
content. Bench rotations are completed from the project's independently
captured current NBA roster and prior player participation data.
"""
from datetime import datetime
from html.parser import HTMLParser
import re
from urllib.request import Request, urlopen

LINEUPS_URL = "https://www.rotowire.com/basketball/nba-lineups.php"
TEAM_NBA_IDS = {
    "ATL":"1610612737","BOS":"1610612738","BKN":"1610612751","CHA":"1610612766",
    "CHI":"1610612741","CLE":"1610612739","DAL":"1610612742","DEN":"1610612743",
    "DET":"1610612765","GSW":"1610612744","HOU":"1610612745","IND":"1610612754",
    "LAC":"1610612746","LAL":"1610612747","MEM":"1610612763","MIA":"1610612748",
    "MIL":"1610612749","MIN":"1610612750","NOP":"1610612740","NYK":"1610612752",
    "OKC":"1610612760","ORL":"1610612753","PHI":"1610612755","PHX":"1610612756",
    "POR":"1610612757","SAC":"1610612758","SAS":"1610612759","TOR":"1610612761",
    "UTA":"1610612762","WAS":"1610612764",
}
TEAM_ALIASES = {
    "76ers":"PHI", "Philadelphia 76ers":"PHI", "Bucks":"MIL", "Milwaukee Bucks":"MIL",
    "Bulls":"CHI", "Chicago Bulls":"CHI", "Cavaliers":"CLE", "Cleveland Cavaliers":"CLE",
    "Celtics":"BOS", "Boston Celtics":"BOS", "Clippers":"LAC", "LA Clippers":"LAC",
    "Grizzlies":"MEM", "Memphis Grizzlies":"MEM", "Hawks":"ATL", "Atlanta Hawks":"ATL",
    "Heat":"MIA", "Miami Heat":"MIA", "Hornets":"CHA", "Charlotte Hornets":"CHA",
    "Jazz":"UTA", "Utah Jazz":"UTA", "Kings":"SAC", "Sacramento Kings":"SAC",
    "Knicks":"NYK", "New York Knicks":"NYK", "Lakers":"LAL", "Los Angeles Lakers":"LAL",
    "Magic":"ORL", "Orlando Magic":"ORL", "Mavericks":"DAL", "Dallas Mavericks":"DAL",
    "Nets":"BKN", "Brooklyn Nets":"BKN", "Nuggets":"DEN", "Denver Nuggets":"DEN",
    "Pacers":"IND", "Indiana Pacers":"IND", "Pelicans":"NOP", "New Orleans Pelicans":"NOP",
    "Pistons":"DET", "Detroit Pistons":"DET", "Raptors":"TOR", "Toronto Raptors":"TOR",
    "Rockets":"HOU", "Houston Rockets":"HOU", "Spurs":"SAS", "San Antonio Spurs":"SAS",
    "Suns":"PHX", "Phoenix Suns":"PHX", "Thunder":"OKC", "Oklahoma City Thunder":"OKC",
    "Timberwolves":"MIN", "Minnesota Timberwolves":"MIN", "Trail Blazers":"POR",
    "Portland Trail Blazers":"POR", "Warriors":"GSW", "Golden State Warriors":"GSW",
    "Wizards":"WAS", "Washington Wizards":"WAS",
}
POSITIONS = {"PG":"PG", "SG":"SG", "SF":"SF", "PF":"PF", "C":"C"}
POSITION_HEADINGS = {
    "point guard":"PG", "shooting guard":"SG", "small forward":"SF",
    "power forward":"PF", "center":"C",
}
BLOCK_TAGS = {"address","article","br","dd","div","dl","dt","h1","h2","h3","h4",
              "h5","header","li","main","p","section","td","th","tr"}


class _VisibleText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag in BLOCK_TAGS:
            self.parts.append("\n")
        metadata = dict(attrs)
        team_terms = [alias.lower() for alias in TEAM_ALIASES]
        team_codes = set(TEAM_ALIASES.values())
        for key in ("alt", "title", "aria-label", "data-team", "data-team-abbr", "data-team-code"):
            value = metadata.get(key)
            if value and value.strip():
                lowered = value.strip().lower()
                if value.strip().upper() in team_codes or any(term in lowered for term in team_terms):
                    self.parts.append(value.strip() + " ")
        href = metadata.get("href")
        if href and (
            re.search(r"/teams?(?:/|\.php)|[?&]team=", href, re.I)
            or any(re.sub(r"[^a-z0-9]", "", alias.lower()) in
                   re.sub(r"[^a-z0-9]", "", href.lower()) for alias in TEAM_ALIASES)
        ):
            self.parts.append(href.strip() + " ")

    def handle_endtag(self, tag):
        if tag in BLOCK_TAGS:
            self.parts.append("\n")

    def handle_data(self, data):
        value = " ".join(data.replace("\xa0", " ").split())
        if value:
            self.parts.append(value + " ")


def visible_lines(html):
    parser = _VisibleText()
    parser.feed(html)
    raw = "".join(parser.parts)
    return [re.sub(r"\s+", " ", x).strip() for x in raw.splitlines() if x.strip()]


def _clean_player_name(value):
    value = re.sub(r"\([^)]*\)", " ", value)
    value = re.sub(r"\b(?:Ques|Questionable|Probable|Doubtful|Out|OFS|TW)\b.*$", "", value, flags=re.I)
    value = re.sub(r"[^A-Za-zÀ-ÿ.'’ -]", " ", value)
    words = [x for x in value.split() if x not in {"*", "•"}]
    if len(words) < 2:
        return None
    # RotoWire commonly displays "First M. Last" or "F. Last".
    return {"FirstName": words[0].rstrip("."), "LastName": words[-1].rstrip(".")}


def _date_from_lines(lines):
    joined = " ".join(lines)
    match = re.search(r"Starting lineups for ([A-Za-z]+ \d{1,2}, \d{4})", joined, re.I)
    if not match:
        raise ValueError("RotoWire public lineup page did not expose its slate date")
    return datetime.strptime(match.group(1), "%B %d, %Y").date().isoformat()


def _team_codes_from_context(lines, marker, codes):
    # RotoWire renders the matchup header as franchise names (e.g. "Raptors
    # (10-13) Thunder (12-12)"). Prefer that visible text over image/anchor
    # abbreviations, which may not be present as ordinary HTML text nodes.
    aliases = sorted(TEAM_ALIASES.items(), key=lambda item: len(item[0]), reverse=True)
    window = lines[:marker]
    for line in reversed(window):
        found = []
        for alias, code in aliases:
            match = re.search(r"(?<![A-Za-z])" + re.escape(alias) + r"(?![A-Za-z])", line, re.I)
            if match and code in codes and code not in {x[1] for x in found}:
                found.append((match.start(), code))
        if len(found) >= 2:
            return [code for _, code in sorted(found)[:2]]
    # Some page layouts put the two team names in separate text blocks. Keep
    # the last two distinct franchise names in document order from this card.
    alias_occurrences = []
    for line in window:
        line_matches = []
        for alias, code in aliases:
            match = re.search(r"(?<![A-Za-z])" + re.escape(alias) + r"(?![A-Za-z])", line, re.I)
            if match and code in codes:
                line_matches.append((match.start(), code))
        for _, code in sorted(line_matches):
            if code not in alias_occurrences:
                alias_occurrences.append(code)
    if len(alias_occurrences) >= 2:
        return alias_occurrences[-2:]
    occurrences = []
    for line in window:
        occurrences.extend(
            token for token in re.findall(r"\b[A-Z]{2,4}\b", line.upper())
            if token in codes
        )
    reverse_pair = []
    for token in reversed(occurrences):
        if token not in reverse_pair:
            reverse_pair.append(token)
        if len(reverse_pair) == 2:
            break
    return list(reversed(reverse_pair))


def _starter_rows(lines, start, stop):
    rows = []
    i = start + 1
    while i < stop:
        line = lines[i].strip()
        if line.upper().startswith("MAY NOT PLAY") or line.lower().startswith("referees"):
            break
        match = re.match(r"^(PG|SG|SF|PF|C)\b\s*(.*)$", line, re.I)
        if not match:
            i += 1
            continue
        pos = match.group(1).upper()
        candidate = match.group(2).strip()
        i += 1
        if not candidate:
            while i < stop:
                candidate = lines[i].strip()
                i += 1
                if candidate and candidate.upper() not in POSITIONS and not candidate.lower().startswith(("projected minutes","on/off court")):
                    break
        player = _clean_player_name(candidate)
        if player and pos not in {p["Position"] for p in rows}:
            rows.append({**player, "Position": pos, "Role": "starter"})
    return rows


def parse_public_lineups(html, con, retrieved_at):
    lines = visible_lines(html)
    slate_date = _date_from_lines(lines)
    team_rows = con.execute("SELECT team_id,current_name FROM teams").fetchall()
    known_team_ids = {str(team_id) for team_id, _ in team_rows}
    # NBA franchise IDs are stable and are the identifiers used by this
    # warehouse. Resolve every public page abbreviation against those IDs,
    # not the teams.current_name display labels.
    code_to_id = {
        code: "team:nba:" + nba_id
        for code, nba_id in TEAM_NBA_IDS.items()
        if "team:nba:" + nba_id in known_team_ids
    }
    id_to_code = {v:k for k,v in code_to_id.items()}
    codes = set(code_to_id)
    markers = [i for i, line in enumerate(lines)
               if re.search(r"(?:Expected|Confirmed) Lineup", line, re.I)]
    if len(markers) < 2:
        raise ValueError("RotoWire public page contains no readable starting-lineup cards")
    scheduled = con.execute(
        "SELECT game_id,game_date_eastern,tip_utc,home_team_id,away_team_id "
        "FROM games WHERE status='scheduled' AND game_date_eastern=? AND tip_utc>?",
        (slate_date, retrieved_at.isoformat().replace("+00:00","Z")),
    ).fetchall()
    schedule = {frozenset((id_to_code.get(row[3]), id_to_code.get(row[4]))): row
                for row in scheduled if id_to_code.get(row[3]) and id_to_code.get(row[4])}
    normalized = []
    for pair_index in range(0, len(markers)-1, 2):
        first, second = markers[pair_index], markers[pair_index+1]
        found = _team_codes_from_context(lines, first, codes)
        if len(found) != 2:
            continue
        away_home = frozenset(found)
        game = schedule.get(away_home)
        if game is None:
            continue
        game_id, game_date, tip_utc, home_id, away_id = game
        home_code, away_code = id_to_code[home_id], id_to_code[away_id]
        team_by_code = {}
        marker_stops = (
            (first, second),
            (second, next((m for m in markers[pair_index+2:] if m > second), len(lines))),
        )
        from GPT_ENGINE_V2.live_lineups import _map_rotowire_player
        for marker_index, stop in marker_stops:
            starters = _starter_rows(lines, marker_index, stop)
            if len(starters) != 5 or {p["Position"] for p in starters} != set(POSITIONS):
                continue
            marker = lines[marker_index].lower()
            status = "confirmed" if "confirmed" in marker else "expected"
            # Team-code display order can differ from the lineup-card order.
            # Match each five-player card to exactly one current NBA roster.
            team_matches = []
            mapping_errors = []
            for code in found:
                tid = code_to_id[code]
                mapped_players = []
                try:
                    for player in starters:
                        mapped_players.append(_map_rotowire_player(
                            con, tid, slate_date,
                            {"FirstName":player["FirstName"],"LastName":player["LastName"]},
                        ))
                except ValueError as exc:
                    mapping_errors.append(f"{code}: {exc}")
                    continue
                if len(mapped_players) == 5 and len(set(mapped_players)) == 5:
                    team_matches.append((code, mapped_players))
            if len(team_matches) != 1:
                raise ValueError(
                    "RotoWire starting five did not reconcile to exactly one current NBA team: "
                    + ", ".join(p["FirstName"]+" "+p["LastName"] for p in starters)
                    + f"; candidate_team_codes={found}; matched_teams={[x[0] for x in team_matches]}"
                    + f"; mapping_errors={mapping_errors}"
                    + f"; html_context={lines[max(0, marker_index-40):marker_index]}"
                )
            code, mapped_players = team_matches[0]
            team_by_code[code] = {
                "team_abbr": code, "status": status,
                "updated_at": retrieved_at.isoformat().replace("+00:00","Z"),
                "players": [{
                    "role":"starter","status":status,"player_id":"nba:"+pid.split(":")[-1],
                    "position":p["Position"],"since":retrieved_at.isoformat().replace("+00:00","Z"),
                } for p,pid in zip(starters,mapped_players)],
            }
        # The parsed lineup cards must reconcile to both scheduled teams.
        if set(team_by_code) != {home_code, away_code}:
            continue
        normalized.append({
            "source_game_id": game_id.split(":")[-1],
            "game_date": slate_date,
            "teams": [
                {"home":True, **team_by_code[home_code]},
                {"home":False, **team_by_code[away_code]},
            ],
        })
    if not normalized:
        raise ValueError("No RotoWire public lineup cards matched the current NBA schedule and roster")
    return {"games":normalized, "source_url":LINEUPS_URL, "slate_date":slate_date}


def fetch_public_lineups(con, retrieved_at):
    request = Request(
        LINEUPS_URL,
        headers={
            "User-Agent":"Mozilla/5.0 (compatible; GPT-Engine/1.0; +https://github.com/christianvittorio/nba-engine)",
            "Accept":"text/html,application/xhtml+xml",
            "Accept-Language":"en-US,en;q=0.9",
        },
    )
    with urlopen(request, timeout=25) as response:
        html = response.read().decode(response.headers.get_content_charset() or "utf-8", errors="replace")
    return parse_public_lineups(html, con, retrieved_at)
