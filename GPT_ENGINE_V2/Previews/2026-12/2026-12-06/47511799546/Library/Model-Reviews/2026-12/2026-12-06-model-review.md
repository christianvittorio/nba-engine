# GPT_ENGINE_V2 — 2026-12-06 PHT
Issued 2026-12-05T18:56:37.814502+08:00; first tip 2026-12-06T08:30:00+08:00; EARLY_PREVIEW — INCOMPLETE_RESEARCH.
Source commit: f429d4168d9e233be832eb04fdab4a9785006c37. All simulations uncalibrated.
- BOS @ DET: readiness market_total_spread missing
- BOS @ DET: readiness prop_quotes missing
- BOS @ DET: readiness historical_dvp missing
- BOS @ DET: readiness official_both_teams missing
- BOS @ DET: readiness prior_results missing
- MEM @ POR: readiness market_total_spread missing
- MEM @ POR: readiness prop_quotes missing
- MEM @ POR: readiness historical_dvp missing
- MEM @ POR: readiness official_both_teams missing
- MEM @ POR: readiness prior_results missing
- Player quote coverage 0/2

# Model review — 2026-12-06 PHT

New project: 0 independently graded prior-week games. No eligible new-project forecasts settled; Brier and MAE unavailable.

Legacy weekly grading (separate evidence, not new-model performance):

## Prospective champion/challenger comparison

All games are paired by stable NBA game ID; earliest eligible forecast per game; incomplete final rows excluded.

No paired settled shadow games yet; no prospective accuracy claim.

Challenger coverage: 2/2

Historical holdout metrics (not prospective): {"calibrated_ensemble": {"accuracy": 0.6723577235772358, "brier": 0.20633569108034827, "games": 1230, "log_loss": 0.5990719674003894, "margin_mae": 11.409248072872138, "total_bias": 0.9554748759430108, "total_mae": 15.23633505916991}, "confidence_coverage": [{"accuracy": 0.7233065442020666, "coverage": 0.708130081300813, "n": 871, "threshold": 0.6}, {"accuracy": 0.7808471454880295, "coverage": 0.44146341463414634, "n": 543, "threshold": 0.7}, {"accuracy": 0.8589743589743589, "coverage": 0.1902439024390244, "n": 234, "threshold": 0.8}, {"accuracy": 0.8666666666666667, "coverage": 0.0975609756097561, "n": 120, "threshold": 0.85}, {"accuracy": 0.9090909090909091, "coverage": 0.026829268292682926, "n": 33, "threshold": 0.9}], "elo": {"accuracy": 0.6878048780487804, "brier": 0.20645575400335667, "games": 1230, "log_loss": 0.6015285066220818}}

# NBA Engine — Rolling weekly forecast postmortem — 2026-11-28 to 2026-12-04 ET

**Generated (UTC):** 2026-12-05T08:17:29Z
**Method:** original immutable first-issue forecasts only, joined by NBA game ID to independently sourced verified finals.
**Missing results remain UNGRADED**, not losses or wins.
**Status:** research / not statistically validated.

## Weekly metrics

- **Graded games:** 44.
- **Correct winners:** 21/44 (47.7%).
- **Total MAE:** 15.243 points; **signed total bias (pred minus actual):** 9.804 points.
- **Margin MAE:** 11.304 points.
- **Brier:** 0.2589; **log loss:** 0.7098.
- **Actual minutes matched to earlier projected minutes:** 764; **minutes MAE:** 5.196.

## Biggest forecast misses

| Eastern date | Game ID | Favored winner confidence | Actual winner | Winner correct? | Pred total | Final total | Total error | Home margin error |
|---|---|---:|---|---|---:|---:|---:|---:|
| 2026-12-02 | game:nba:0022600327 | 59.1% | home | NO | 232.5 | 186 | +46.5 | -11.8 |
| 2026-11-29 | game:nba:0022600302 | 57.9% | away | NO | 241.5 | 198 | +43.5 | +10.9 |
| 2026-12-01 | game:nba:0022600320 | 59.8% | home | NO | 240.0 | 200 | +40.0 | -10.0 |
| 2026-12-01 | game:nba:0022600321 | 60.4% | home | YES | 238.5 | 205 | +33.5 | -0.1 |
| 2026-12-01 | game:nba:0022600324 | 66.2% | away | NO | 227.2 | 198 | +29.2 | +17.1 |
| 2026-11-30 | game:nba:0022600317 | 70.6% | home | NO | 229.4 | 257 | -27.6 | -16.7 |
| 2026-11-30 | game:nba:0022600315 | 62.6% | home | YES | 239.6 | 215 | +24.6 | +0.0 |
| 2026-12-02 | game:nba:0022600330 | 63.6% | away | NO | 223.8 | 200 | +23.8 | +14.4 |
| 2026-11-29 | game:nba:0022600310 | 64.5% | home | YES | 230.7 | 208 | +22.7 | +4.4 |
| 2026-12-03 | game:nba:0022600338 | 51.4% | away | YES | 242.6 | 220 | +22.6 | +11.5 |

## Evidence-driven error diagnosis

- Consistent positive total bias suggests inspecting the possession generator's pace, estimated shooting efficiency, free-throw trip rate, three-point mix and offensive-rebound chains. Which component caused each loss is NOT proven by final score alone.
- Large player-minute MAE and unconfirmed-lineup flags indicate uncertain rotations; compare to a separate pretip late forecast before claiming an injury effect.
- A one-point loss from a 70% favorite is a real error but does not by itself prove overconfidence. Use probability calibration.

## Guarded online scoring-bias experiment

- **Walk-forward games meeting the 12-prior-final gate:** 22.
- **Raw → shadow total MAE:** 15.767 → 14.103.
- **Improvement in MAE:** 1.664.
- **Positive dates:** 2/3.
- **Evidence gate:** PASSED (research only).
- No automatic release of corrections, odds, player props or winner probabilities. Candidate evaluated strictly against games after each of its actual training-time cutoffs.

## Data limitations

- Archive can contain corrected historical game data, which does not establish the original retrieval time for every feature.
- Game timestamps for original forecasts and first verified final retrievals are preserved; no hindsight revisions.
- Missing injury/lineup source is not proof that everyone played.
- No wagering or guaranteed accuracy.


Experimental work: isolate pace and efficiency bias, test minutes/rotation shifts and compare against both baselines on matching game IDs with point-in-time cutoffs. No automatic promotion without forward validation.
Sources: official schedule via https://basketball-data.billmill.org/nba/stats/schedule ; existing NBA archive / sportsdataverse ingestion; https://www.espn.com/nba/scoreboard ; https://github.com/christianvittorio/nba-engine/tree/main/gpt_engine/v2 ; https://hashtagbasketball.com/nba-defense-vs-position (reference only, not ingested).
