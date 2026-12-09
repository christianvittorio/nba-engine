# RotoWire and lineup handling

The moneyline forecast fails closed unless fresh licensed RotoWire lineups and depth charts are available for both teams.

## Runtime source

Add the user's RotoWire API key in GitHub:

**Repository → Settings → Secrets and variables → Actions → New repository secret**

- Name: `ROTOWIRE_API_KEY`
- Value: the API key from the user's RotoWire API account

The workflow calls these authenticated endpoints on each eligible model run:

- `https://api.rotowire.com/Basketball/NBA/Lineups.php?key=...&format=json`
- `https://api.rotowire.com/Basketball/NBA/DepthChart.php?key=...&format=json`

The lineup endpoint supplies projected/confirmed starters with home/away context. The depth-chart endpoint supplies the current team roster and positional backup order. The API key is passed only at runtime; it is not committed or printed in logs.

RotoWire's API documentation says lineup data is typically updated as lineups are confirmed and recommends polling every five minutes starting two hours before tip. The model workflow fetches the endpoints on its scheduled run cadence. For a game-specific refresh after the first game of the Philippine-date slate has tipped, dispatch **GPT_ENGINE_V2 Manila daily** with `game_id` set to the exact NBA game ID (for example `game:nba:0022601230`). This single-game path still requires all source gates and refuses to run after that game's tip. It runs 10,000 Monte Carlo simulations, uploads an artifact only, and does not overwrite the full-slate library archive.

## NBA ID and team reconciliation

The NBA daily roster snapshot is refreshed before RotoWire ingestion. Every player from the RotoWire lineup and depth chart must map uniquely to an NBA player ID on that team's current NBA roster. Ambiguous names, unknown IDs, wrong-team assignments, stale roster snapshots, missing teams, or fewer than eight eligible rotation players block the forecast.

The five RotoWire starters are used first. The engine completes the 8–12 player rotation from the current RotoWire depth chart, not from an unrestricted historical-player fallback. OUT and Doubtful players are removed. Questionable and Probable players are retained for conditional play/out scenarios.

Players not listed on the official NBA injury report are labeled `expected_available`, not `confirmed_available`. This is a conditional assumption, not a confirmed active designation, and is called out in forecast quality flags.

The optional normalized JSON input `ROTOWIRE_LINEUPS_JSON` is retained for controlled adapter tests. It does not populate the authenticated depth-chart table and cannot pass the production moneyline gate by itself. The generic `GPT_V2_LICENSED_LINEUPS_JSON` and ProPline inputs likewise do not satisfy the RotoWire gate.

## Official injury coverage

The latest official NBA injury PDF is captured from the NBA.com injury-report index. Each listed player must be reconciled to an NBA ID. If the PDF cannot be captured, the report is stale, a listed player cannot be mapped, or either team's injury coverage is missing, the engine blocks the forecast. The delayed NBA stats archive is diagnostic fallback only; it cannot satisfy the production moneyline gate.

## Moneyline outputs

The report compares:

1. Base rotation simulation, with Questionable/Probable players assumed in
2. Injury-adjusted scenario-weighted probability
3. Trained team ensemble (shadow until prospective validation)
4. Advanced stack (shadow until prospective validation)
5. Fresh two-way market no-vig probability

The primary model probability is conditional on the RotoWire starters, current RotoWire depth chart, official injury report and the stated expected-availability assumptions. It is a research estimate, not automatically a betting recommendation.

If the RotoWire API, current NBA roster membership, complete NBA-ID reconciliation, or fresh official injury coverage for both teams is missing, the report must say **NO BET — DATA INCOMPLETE** and omit the model win probability. No historical roster/start-rate fallback is allowed for moneyline forecasts.
