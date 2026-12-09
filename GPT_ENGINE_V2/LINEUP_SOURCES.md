# Lineup handling

The moneyline forecast now fails closed unless a fresh licensed RotoWire rotation is available for both teams. The normalized feed must contain 8-12 rotation players per team, exactly five tagged as `starter`, and NBA player IDs in `nba:<id>` form. Remaining players use `rotation` or `bench`. Each player and team must be tagged `expected` or `confirmed`, with an observation timestamp. The workflow refreshes the NBA daily roster table first and reconciles every supplied player ID to that team's current roster before the model runs.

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

Each team must provide 8-12 unique players; the example above shows one player only. Supply both teams and all rotation players. NBA IDs are mandatory. A player not found on the latest NBA daily roster, a stale feed, duplicate IDs, an OUT/Doubtful starter, or fewer than eight eligible rotation players blocks the forecast.

The latest official NBA injury PDF is captured from the NBA.com injury-report index. OUT and Doubtful players are removed from the rotation. Questionable, Doubtful and Probable players are handled through conditional rotation scenarios weighted by the historical official-report play model. Players without an official status retain the RotoWire source state (`expected_available`), never `confirmed_available`. Unknown availability in the supplied rotation blocks the forecast.

The pipeline compares the baseline rotation simulation, the injury-adjusted scenario estimate, the trained team ensemble, the advanced stack and fresh two-way market no-vig probability. The team ensemble and advanced stack remain shadow models until prospective validation. The primary probability is explicitly conditional on the supplied RotoWire rotation and is not automatically a betting recommendation.

If RotoWire, current NBA roster membership, or fresh official injury coverage for both teams is missing, the report must say **NO BET — DATA INCOMPLETE** and omit a model win probability. No historical roster/start-rate fallback is allowed for the moneyline forecast.

Optional alternative source: https://prop-line.com/docs. The existing `PROPLINE_API_KEY` and `GPT_V2_LICENSED_LINEUPS_JSON` inputs remain available for other research paths, but they do not satisfy the RotoWire moneyline gate. No RotoWire scraping, subscriptions or credentials are created. Raw provider responses and credentials are not committed; store derived lineup IDs and timestamps only where the provider license permits it.
