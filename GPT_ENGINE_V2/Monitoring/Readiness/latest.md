# Daily report readiness — 2026-12-09 PHT

**INCOMPLETE**

Checked UTC: 2026-12-08T23:36:52.532265+00:00

Production job result: failure; gate: ELIGIBLE

This verifies committed archives and documented evidence, not prediction accuracy.

## Reports

- [Pregame](../../Library/Pregame/2026-12/nba-gpt-v2-2026-12-09-pregame-incomplete.md) — checksum verified

- [Player-Props](../../Library/Player-Props/2026-12/2026-12-09-player-props-incomplete.md) — checksum verified

- [Moneyline](../../Library/Moneyline/2026-12/2026-12-09-moneyline-incomplete.md) — checksum verified

- [Parlays](../../Library/Parlays/2026-12/2026-12-09-parlays-incomplete.md) — checksum verified

- [Niche](../../Library/Niche/2026-12/2026-12-09-niche-incomplete.md) — checksum verified

- [Model-Reviews](../../Library/Model-Reviews/2026-12/2026-12-09-model-review-incomplete.md) — checksum verified

## Missing evidence / integrity issues

- BOS @ ATL: readiness market_total_spread missing

- BOS @ ATL: readiness prop_quotes missing

- BOS @ ATL: readiness historical_dvp missing

- BOS @ ATL: readiness official_both_teams missing

- BOS @ ATL: readiness prior_results missing

- SAS @ MEM: readiness market_total_spread missing

- SAS @ MEM: readiness prop_quotes missing

- SAS @ MEM: readiness historical_dvp missing

- SAS @ MEM: readiness official_both_teams missing

- SAS @ MEM: readiness prior_results missing

- Player quote coverage 0/2

- Official injury source coverage 0/2

- game:nba:0022601229: market_total_spread

- game:nba:0022601229: prop_quotes

- game:nba:0022601229: historical_dvp

- game:nba:0022601229: official_both_teams

- game:nba:0022601229: prior_results

- game:nba:0022601230: market_total_spread

- game:nba:0022601230: prop_quotes

- game:nba:0022601230: historical_dvp

- game:nba:0022601230: official_both_teams

- game:nba:0022601230: prior_results

- Builder did not mark complete

## Per-game coverage

- game:nba:0022601229: forecast=PASS, fresh_moneyline=PASS, market_total_spread=MISSING, prop_quotes=MISSING, historical_dvp=MISSING, official_both_teams=MISSING, projected_both_teams=PASS, model_layers=PASS, prior_results=MISSING

Lineup evidence: {"both_confirmed": false, "both_teams": true, "teams": {"team:nba:1610612737": {"observed_at": null, "retrieved_at": "2026-12-08T23:36:03Z", "source": "historical_roster_and_start_rate", "status": "PROJECTED_NOT_CONFIRMED"}, "team:nba:1610612738": {"observed_at": null, "retrieved_at": "2026-12-08T23:36:03Z", "source": "historical_roster_and_start_rate", "status": "PROJECTED_NOT_CONFIRMED"}}}; confirmation is informational at initial report time.

- game:nba:0022601230: forecast=PASS, fresh_moneyline=PASS, market_total_spread=MISSING, prop_quotes=MISSING, historical_dvp=MISSING, official_both_teams=MISSING, projected_both_teams=PASS, model_layers=PASS, prior_results=MISSING

Lineup evidence: {"both_confirmed": false, "both_teams": true, "teams": {"team:nba:1610612759": {"observed_at": null, "retrieved_at": "2026-12-08T23:36:03Z", "source": "historical_roster_and_start_rate", "status": "PROJECTED_NOT_CONFIRMED"}, "team:nba:1610612763": {"observed_at": null, "retrieved_at": "2026-12-08T23:36:03Z", "source": "historical_roster_and_start_rate", "status": "PROJECTED_NOT_CONFIRMED"}}}; confirmation is informational at initial report time.

Build: https://github.com/christianvittorio/nba-engine/actions/runs/48188052708
