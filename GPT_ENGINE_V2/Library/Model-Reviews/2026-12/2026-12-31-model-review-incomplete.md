# GPT_ENGINE_V2 — 2026-12-31 PHT
Issued 2026-12-31T07:42:30.807274+08:00; first tip 2026-12-31T08:00:00+08:00; INCOMPLETE_RESEARCH.
Source commit: bf3360f958b2e375c56cab5eed0ae9d324838dfa. All simulations uncalibrated.
- No new forecast for NOP @ DET
- NOP @ DET: readiness forecast missing
- NOP @ DET: readiness moneyline_probability missing
- NOP @ DET: readiness market_total_spread missing
- NOP @ DET: readiness prop_quotes missing
- NOP @ DET: readiness historical_dvp missing
- NOP @ DET: readiness official_both_teams missing
- NOP @ DET: readiness projected_both_teams missing
- NOP @ DET: readiness model_layers missing
- NOP @ DET: readiness prior_results missing
- No new forecast for WAS @ TOR
- WAS @ TOR: readiness forecast missing
- WAS @ TOR: readiness moneyline_probability missing
- WAS @ TOR: readiness market_total_spread missing
- WAS @ TOR: readiness prop_quotes missing
- WAS @ TOR: readiness historical_dvp missing
- WAS @ TOR: readiness official_both_teams missing
- WAS @ TOR: readiness projected_both_teams missing
- WAS @ TOR: readiness model_layers missing
- WAS @ TOR: readiness prior_results missing
- No new forecast for BOS @ CHI
- BOS @ CHI: readiness forecast missing
- BOS @ CHI: readiness moneyline_probability missing
- BOS @ CHI: readiness market_total_spread missing
- BOS @ CHI: readiness prop_quotes missing
- BOS @ CHI: readiness historical_dvp missing
- BOS @ CHI: readiness official_both_teams missing
- BOS @ CHI: readiness projected_both_teams missing
- BOS @ CHI: readiness model_layers missing
- BOS @ CHI: readiness prior_results missing
- No new forecast for PHI @ PHX
- PHI @ PHX: readiness forecast missing
- PHI @ PHX: readiness moneyline_probability missing
- PHI @ PHX: readiness market_total_spread missing
- PHI @ PHX: readiness prop_quotes missing
- PHI @ PHX: readiness historical_dvp missing
- PHI @ PHX: readiness official_both_teams missing
- PHI @ PHX: readiness projected_both_teams missing
- PHI @ PHX: readiness model_layers missing
- PHI @ PHX: readiness prior_results missing
- No new forecast for NYK @ UTA
- NYK @ UTA: readiness forecast missing
- NYK @ UTA: readiness moneyline_probability missing
- NYK @ UTA: readiness market_total_spread missing
- NYK @ UTA: readiness prop_quotes missing
- NYK @ UTA: readiness historical_dvp missing
- NYK @ UTA: readiness official_both_teams missing
- NYK @ UTA: readiness projected_both_teams missing
- NYK @ UTA: readiness model_layers missing
- NYK @ UTA: readiness prior_results missing
- No new forecast for HOU @ GSW
- HOU @ GSW: readiness forecast missing
- HOU @ GSW: readiness moneyline_probability missing
- HOU @ GSW: readiness market_total_spread missing
- HOU @ GSW: readiness prop_quotes missing
- HOU @ GSW: readiness historical_dvp missing
- HOU @ GSW: readiness official_both_teams missing
- HOU @ GSW: readiness projected_both_teams missing
- HOU @ GSW: readiness model_layers missing
- HOU @ GSW: readiness prior_results missing
- Player quote coverage 0/6
- Official injury source coverage 0/6

# Model review — 2026-12-31 PHT

New project: 0 independently graded prior-week games. No eligible new-project forecasts settled; Brier and MAE unavailable.

Legacy weekly grading (separate evidence, not new-model performance):

## Prospective champion/challenger comparison

All games are paired by stable NBA game ID; earliest eligible forecast per game; incomplete final rows excluded.

No paired settled shadow games yet; no prospective accuracy claim.

Challenger coverage: 0/6

Historical holdout metrics (not prospective): {"calibrated_ensemble": {"accuracy": 0.6723577235772358, "brier": 0.20633569108034827, "games": 1230, "log_loss": 0.5990719674003894, "margin_mae": 11.409248072872138, "total_bias": 0.9554748759430108, "total_mae": 15.23633505916991}, "confidence_coverage": [{"accuracy": 0.7233065442020666, "coverage": 0.708130081300813, "n": 871, "threshold": 0.6}, {"accuracy": 0.7808471454880295, "coverage": 0.44146341463414634, "n": 543, "threshold": 0.7}, {"accuracy": 0.8589743589743589, "coverage": 0.1902439024390244, "n": 234, "threshold": 0.8}, {"accuracy": 0.8666666666666667, "coverage": 0.0975609756097561, "n": 120, "threshold": 0.85}, {"accuracy": 0.9090909090909091, "coverage": 0.026829268292682926, "n": 33, "threshold": 0.9}], "elo": {"accuracy": 0.6878048780487804, "brier": 0.20645575400335667, "games": 1230, "log_loss": 0.6015285066220818}}

# NBA Engine — Rolling weekly forecast postmortem — 2026-12-06 to 2026-12-12 ET

**Generated (UTC):** 2026-12-13T13:46:30Z
**Method:** original immutable first-issue forecasts only, joined by NBA game ID to independently sourced verified finals.
**Missing results remain UNGRADED**, not losses or wins.
**Status:** research / not statistically validated.

## Weekly metrics

- **Graded games:** 32.
- **Correct winners:** 16/32 (50.0%).
- **Total MAE:** 14.087 points; **signed total bias (pred minus actual):** 5.382 points.
- **Margin MAE:** 14.056 points.
- **Brier:** 0.2527; **log loss:** 0.6995.
- **Actual minutes matched to earlier projected minutes:** 593; **minutes MAE:** 4.831.

## Biggest forecast misses

| Eastern date | Game ID | Favored winner confidence | Actual winner | Winner correct? | Pred total | Final total | Total error | Home margin error |
|---|---|---:|---|---|---:|---:|---:|---:|
| 2026-12-08 | game:nba:0022601230 | 57.4% | away | NO | 236.4 | 200 | +36.4 | +21.0 |
| 2026-12-12 | game:nba:0022600345 | 53.9% | home | YES | 236.8 | 202 | +34.8 | -4.4 |
| 2026-12-12 | game:nba:0022600342 | 50.2% | away | NO | 220.2 | 186 | +34.2 | +6.3 |
| 2026-12-10 | game:nba:0022601223 | 51.3% | home | NO | 231.3 | 259 | -27.7 | -25.4 |
| 2026-12-07 | game:nba:0022601214 | 60.7% | away | NO | 235.6 | 209 | +26.6 | +31.6 |
| 2026-12-10 | game:nba:0022601227 | 57.8% | away | NO | 227.8 | 203 | +24.8 | +20.3 |
| 2026-12-12 | game:nba:0022600346 | 53.3% | away | YES | 227.9 | 250 | -22.1 | +10.4 |
| 2026-12-10 | game:nba:0022601217 | 50.1% | away | YES | 226.4 | 207 | +19.4 | +5.1 |
| 2026-12-08 | game:nba:0022601229 | 58.0% | away | YES | 227.2 | 208 | +19.2 | +11.0 |
| 2026-12-06 | game:nba:0022601206 | 52.1% | home | YES | 225.9 | 245 | -19.1 | -25.7 |

## Evidence-driven error diagnosis

- Consistent positive total bias suggests inspecting the possession generator's pace, estimated shooting efficiency, free-throw trip rate, three-point mix and offensive-rebound chains. Which component caused each loss is NOT proven by final score alone.
- Large player-minute MAE and unconfirmed-lineup flags indicate uncertain rotations; compare to a separate pretip late forecast before claiming an injury effect.
- A one-point loss from a 70% favorite is a real error but does not by itself prove overconfidence. Use probability calibration.

## Guarded online scoring-bias experiment

- **Walk-forward games meeting the 12-prior-final gate:** 58.
- **Raw → shadow total MAE:** 15.426 → 14.41.
- **Improvement in MAE:** 1.016.
- **Positive dates:** 7/10.
- **Evidence gate:** PASSED (research only).
- No automatic release of corrections, odds, player props or winner probabilities. Candidate evaluated strictly against games after each of its actual training-time cutoffs.

## Data limitations

- Archive can contain corrected historical game data, which does not establish the original retrieval time for every feature.
- Game timestamps for original forecasts and first verified final retrievals are preserved; no hindsight revisions.
- Missing injury/lineup source is not proof that everyone played.
- No wagering or guaranteed accuracy.


Experimental work: isolate pace and efficiency bias, test minutes/rotation shifts and compare against both baselines on matching game IDs with point-in-time cutoffs. No automatic promotion without forward validation.
Sources: official schedule via https://basketball-data.billmill.org/nba/stats/schedule ; existing NBA archive / sportsdataverse ingestion; https://www.espn.com/nba/scoreboard ; https://github.com/christianvittorio/nba-engine/tree/main/gpt_engine/v2 ; https://hashtagbasketball.com/nba-defense-vs-position (reference only, not ingested).
