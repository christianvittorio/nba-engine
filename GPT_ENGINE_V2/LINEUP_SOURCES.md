# RotoWire and lineup handling

## Public RotoWire source — no API key

The scheduled Manila workflow scrapes the publicly accessible current-day NBA starting-lineup page:

- https://www.rotowire.com/basketball/nba-lineups.php

It reads the visible slate date, matchup, expected/confirmed starting-five labels, positions and player names. The page is fetched directly by the GitHub Actions runner using a normal HTTP request; no API credential, account cookie, browser session, or private endpoint is used.

The scraper does not request the subscriber-only tomorrow lineup page or subscriber-only depth-chart team sections. RotoWire states that its expected lineups are estimates and that lineups are only confirmed when an official NBA source provides confirmation. Accordingly, the model labels public-page expected starters as expected, not confirmed.

RotoWire's public depth-chart page exposes some teams but explicitly reserves most team charts for subscribers. The automation does not attempt to bypass those restrictions.

## NBA ID and current-roster reconciliation

Every scraped starter is mapped by name to a unique NBA player ID on the current NBA team roster snapshot. The current roster snapshot is independently refreshed from the project's NBA data source before the RotoWire scrape. Ambiguous names, wrong-team membership, missing roster data, stale lineups, or an incomplete five-player starting group block the affected team.

## Bench rotation completion

Because the full RotoWire depth chart is not publicly visible for every team, the engine completes each public five-player starting lineup using the independently captured current NBA roster plus prior-date player participation and minutes from the project's historical warehouse.

- Only players on the latest current-team roster snapshot are eligible.
- Recent prior participation is required before a player enters the simulated rotation.
- OUT and Doubtful players are removed.
- Questionable and Probable designations remain conditional and are handled by the injury scenario model.
- A player absent from the official injury report is marked as an expected rotation assumption, not as medically confirmed active.
- The engine requires at least eight reconciled rotation players for its player-event simulation. If it cannot establish the minimum, it blocks the affected moneyline forecast.

## Official injury coverage

The latest official NBA injury PDF is captured from the NBA.com injury-report index. Each listed player must be reconciled to an NBA ID. If the PDF cannot be captured, is stale, a listed player cannot be mapped, or either team's injury coverage is missing, the engine blocks the forecast. The delayed NBA stats archive is diagnostic fallback only; it cannot satisfy the production moneyline gate.

## Moneyline outputs

The report compares:

1. Base rotation simulation, with Questionable/Probable players assumed in
2. Injury-adjusted scenario-weighted probability
3. Trained team ensemble (shadow until prospective validation)
4. Advanced stack (shadow until prospective validation)
5. Fresh two-way market no-vig probability

The primary model probability is conditional on the public RotoWire expected starting five, current NBA roster, historical participation-based rotation completion, official injury report and stated availability assumptions. It is a research estimate, not automatically a betting recommendation.

If the public RotoWire page, current NBA roster membership, complete NBA-ID reconciliation, minimum rotation coverage, or fresh official injury coverage for both teams is missing, the report must say **NO BET — DATA INCOMPLETE** and omit the model win probability. No historical roster/start-rate fallback may be presented as a RotoWire-confirmed lineup.
