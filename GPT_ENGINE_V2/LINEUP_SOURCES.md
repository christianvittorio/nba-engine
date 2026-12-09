# Lineup handling

The moneyline forecast now fails closed unless a fresh licensed RotoWire starting five is available for both teams. The normalized feed must contain exactly five players tagged as `starter`; optional rotation/bench players may also be supplied, up to 12 total. NBA player IDs in `nba:<id>` form are mandatory. Each player and team must be tagged `expected` or `confirmed`, with an observation timestamp. The workflow refreshes the NBA daily roster table first and reconciles every supplied player ID to that team's current roster before the model runs. The engine completes the 8-12 player rotation using recent actual participants filtered to the same current NBA roster.

Configure the repository Actions secret `ROTOWIRE_LINEUPS_JSON` with the licensed normalized JSON payload. The schema is:

```json
{
  "games": [{
    "source_game_id": "0022600001",
    "game_date": "2026-12-08",
    "teams": [{
      "home": true,
      "team_abbr": "MEM",
      "status": "expected",
      "updated_at": "2026-12-08T23:00:00Z",
      "players": [
        {
          "player_id": "nba:1234567",
          "role": "starter",
          "status": "expected",
          "position": "C",
          "since": "2026-12-08T23:00:00Z"
        }
      ]
    }]
  }]
}
```

Each team must provide exactly five unique starters; optional bench players can be included. The example above shows one player only. Supply both teams. NBA IDs are mandatory. A player not found on the latest NBA daily roster, a stale feed, duplicate IDs, an OUT/Doubtful starter, or fewer than eight eligible players after the current-roster rotation is completed blocks the forecast.

The latest official NBA injury PDF is captured from the NBA.com injury-report index. OUT and Doubtful players are removed from the rotation. Questionable and Probable players are handled through conditional rotation scenarios weighted by the historical official-report play model. For bench players not listed on the official report, the engine uses `expected_available` based on current roster membership and recent participation; it never relabels them `confirmed_available`. This remains a conditional assumption and is explicitly flagged in the forecast. Unknown status in a supplied RotoWire player blocks the forecast.

The pipeline compares the baseline rotation simulation, the injury-adjusted scenario estimate, the trained team ensemble, the advanced stack and fresh two-way market no-vig probability. The team ensemble and advanced stack remain shadow models until prospective validation. The primary probability is explicitly conditional on the supplied RotoWire rotation and is not automatically a betting recommendation.

If RotoWire, current NBA roster membership, or fresh official injury coverage for both teams is missing, the report must say **NO BET — DATA INCOMPLETE** and omit a model win probability. No historical roster/start-rate fallback is allowed for the moneyline forecast.

Optional alternative source: https://prop-line.com/docs. The existing `PROPLINE_API_KEY` and `GPT_V2_LICENSED_LINEUPS_JSON` inputs remain available for other research paths, but they do not satisfy the RotoWire moneyline gate. No RotoWire scraping, subscriptions or credentials are created. Raw provider responses and credentials are not committed; store derived lineup IDs and timestamps only where the provider license permits it.
