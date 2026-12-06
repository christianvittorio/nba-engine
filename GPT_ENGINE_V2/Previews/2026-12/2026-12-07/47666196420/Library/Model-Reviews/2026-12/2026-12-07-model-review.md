# GPT_ENGINE_V2 — 2026-12-07 PHT
Issued 2026-12-06T23:21:37.980084+08:00; first tip 2026-12-07T04:30:00+08:00; EARLY_PREVIEW — INCOMPLETE_RESEARCH.
Source commit: 2c42efccb4a9205e74d70f6f7740556f03c5f4ab. All simulations uncalibrated.
- PHX @ HOU: readiness market_total_spread missing
- PHX @ HOU: readiness prop_quotes missing
- PHX @ HOU: readiness historical_dvp missing
- PHX @ HOU: readiness official_both_teams missing
- PHX @ HOU: readiness prior_results missing
- MIL @ UTA: readiness market_total_spread missing
- MIL @ UTA: readiness prop_quotes missing
- MIL @ UTA: readiness historical_dvp missing
- MIL @ UTA: readiness official_both_teams missing
- MIL @ UTA: readiness prior_results missing
- ORL @ CLE: readiness market_total_spread missing
- ORL @ CLE: readiness prop_quotes missing
- ORL @ CLE: readiness historical_dvp missing
- ORL @ CLE: readiness official_both_teams missing
- ORL @ CLE: readiness prior_results missing
- WAS @ NYK: readiness market_total_spread missing
- WAS @ NYK: readiness prop_quotes missing
- WAS @ NYK: readiness historical_dvp missing
- WAS @ NYK: readiness official_both_teams missing
- WAS @ NYK: readiness prior_results missing
- LAC @ MIN: readiness market_total_spread missing
- LAC @ MIN: readiness prop_quotes missing
- LAC @ MIN: readiness historical_dvp missing
- LAC @ MIN: readiness official_both_teams missing
- LAC @ MIN: readiness prior_results missing
- LAL @ OKC: readiness market_total_spread missing
- LAL @ OKC: readiness prop_quotes missing
- LAL @ OKC: readiness historical_dvp missing
- LAL @ OKC: readiness official_both_teams missing
- LAL @ OKC: readiness prior_results missing
- SAC @ DEN: readiness market_total_spread missing
- SAC @ DEN: readiness prop_quotes missing
- SAC @ DEN: readiness historical_dvp missing
- SAC @ DEN: readiness official_both_teams missing
- SAC @ DEN: readiness prior_results missing
- Player quote coverage 0/7
- Official injury source coverage 0/7

# Model review — 2026-12-07 PHT

New project: 2 independently graded prior-week games. Winner accuracy 2/2; Brier 0.1716; total MAE 25.07.

Legacy weekly grading (separate evidence, not new-model performance):

## Prospective champion/challenger comparison

All games are paired by stable NBA game ID; earliest eligible forecast per game; incomplete final rows excluded.

No paired settled shadow games yet; no prospective accuracy claim.

Challenger coverage: 7/7

Historical holdout metrics (not prospective): {"calibrated_ensemble": {"accuracy": 0.6723577235772358, "brier": 0.20633569108034827, "games": 1230, "log_loss": 0.5990719674003894, "margin_mae": 11.409248072872138, "total_bias": 0.9554748759430108, "total_mae": 15.23633505916991}, "confidence_coverage": [{"accuracy": 0.7233065442020666, "coverage": 0.708130081300813, "n": 871, "threshold": 0.6}, {"accuracy": 0.7808471454880295, "coverage": 0.44146341463414634, "n": 543, "threshold": 0.7}, {"accuracy": 0.8589743589743589, "coverage": 0.1902439024390244, "n": 234, "threshold": 0.8}, {"accuracy": 0.8666666666666667, "coverage": 0.0975609756097561, "n": 120, "threshold": 0.85}, {"accuracy": 0.9090909090909091, "coverage": 0.026829268292682926, "n": 33, "threshold": 0.9}], "elo": {"accuracy": 0.6878048780487804, "brier": 0.20645575400335667, "games": 1230, "log_loss": 0.6015285066220818}}

# NBA Engine — Rolling weekly forecast postmortem — 2026-11-29 to 2026-12-05 ET

**Generated (UTC):** 2026-12-06T08:01:42Z
**Method:** original immutable first-issue forecasts only, joined by NBA game ID to independently sourced verified finals.
**Missing results remain UNGRADED**, not losses or wins.
**Status:** research / not statistically validated.

## Weekly metrics

- **Graded games:** 41.
- **Correct winners:** 21/41 (51.2%).
- **Total MAE:** 15.875 points; **signed total bias (pred minus actual):** 9.824 points.
- **Margin MAE:** 10.432 points.
- **Brier:** 0.2565; **log loss:** 0.705.
- **Actual minutes matched to earlier projected minutes:** 709; **minutes MAE:** 5.226.

## Biggest forecast misses

| Eastern date | Game ID | Favored winner confidence | Actual winner | Winner correct? | Pred total | Final total | Total error | Home margin error |
|---|---|---:|---|---|---:|---:|---:|---:|
| 2026-12-02 | game:nba:0022600327 | 59.1% | home | NO | 232.5 | 186 | +46.5 | -11.8 |
| 2026-11-29 | game:nba:0022600302 | 57.9% | away | NO | 241.5 | 198 | +43.5 | +10.9 |
| 2026-12-01 | game:nba:0022600320 | 59.8% | home | NO | 240.0 | 200 | +40.0 | -10.0 |
| 2026-12-01 | game:nba:0022600321 | 60.4% | home | YES | 238.5 | 205 | +33.5 | -0.1 |
| 2026-12-04 | game:nba:0022601202 | 53.7% | home | YES | 234.7 | 205 | +29.7 | -6.9 |
| 2026-12-01 | game:nba:0022600324 | 66.2% | away | NO | 227.2 | 198 | +29.2 | +17.1 |
| 2026-11-30 | game:nba:0022600317 | 70.6% | home | NO | 229.4 | 257 | -27.6 | -16.7 |
| 2026-11-30 | game:nba:0022600315 | 62.6% | home | YES | 239.6 | 215 | +24.6 | +0.0 |
| 2026-12-02 | game:nba:0022600330 | 63.6% | away | NO | 223.8 | 200 | +23.8 | +14.4 |
| 2026-11-29 | game:nba:0022600310 | 64.5% | home | YES | 230.7 | 208 | +22.7 | +4.4 |

## Evidence-driven error diagnosis

- Consistent positive total bias suggests inspecting the possession generator's pace, estimated shooting efficiency, free-throw trip rate, three-point mix and offensive-rebound chains. Which component caused each loss is NOT proven by final score alone.
- Large player-minute MAE and unconfirmed-lineup flags indicate uncertain rotations; compare to a separate pretip late forecast before claiming an injury effect.
- A one-point loss from a 70% favorite is a real error but does not by itself prove overconfidence. Use probability calibration.

## Guarded online scoring-bias experiment

- **Walk-forward games meeting the 12-prior-final gate:** 24.
- **Raw → shadow total MAE:** 16.477 → 14.952.
- **Improvement in MAE:** 1.525.
- **Positive dates:** 2/4.
- **Evidence gate:** PASSED (research only).
- No automatic release of corrections, odds, player props or winner probabilities. Candidate evaluated strictly against games after each of its actual training-time cutoffs.

## Data limitations

- Archive can contain corrected historical game data, which does not establish the original retrieval time for every feature.
- Game timestamps for original forecasts and first verified final retrievals are preserved; no hindsight revisions.
- Missing injury/lineup source is not proof that everyone played.
- No wagering or guaranteed accuracy.


Experimental work: isolate pace and efficiency bias, test minutes/rotation shifts and compare against both baselines on matching game IDs with point-in-time cutoffs. No automatic promotion without forward validation.
Sources: official schedule via https://basketball-data.billmill.org/nba/stats/schedule ; existing NBA archive / sportsdataverse ingestion; https://www.espn.com/nba/scoreboard ; https://github.com/christianvittorio/nba-engine/tree/main/gpt_engine/v2 ; https://hashtagbasketball.com/nba-defense-vs-position (reference only, not ingested).
