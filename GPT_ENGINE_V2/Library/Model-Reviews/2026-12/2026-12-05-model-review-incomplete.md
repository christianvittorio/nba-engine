# GPT_ENGINE_V2 — 2026-12-05 PHT
Issued 2026-12-05T07:53:00.916924+08:00; first tip 2026-12-05T08:00:00+08:00; INCOMPLETE_RESEARCH.
Source commit: 710cda26b79977aefcb20b60451caf717e2fa1f8. All simulations uncalibrated.
- Player quote coverage 0/2
- Official injury/confirmed lineup and granular five-position DvP source coverage not established

# Model review — 2026-12-05 PHT

New project: 0 independently graded prior-week games. No eligible new-project forecasts settled; Brier and MAE unavailable.

Legacy weekly grading (separate evidence, not new-model performance):

# NBA Engine — Rolling weekly forecast postmortem — 2026-11-27 to 2026-12-03 ET

**Generated (UTC):** 2026-12-04T19:20:01Z
**Method:** original immutable first-issue forecasts only, joined by NBA game ID to independently sourced verified finals.
**Missing results remain UNGRADED**, not losses or wins.
**Status:** research / not statistically validated.

## Weekly metrics

- **Graded games:** 52.
- **Correct winners:** 24/52 (46.2%).
- **Total MAE:** 17.249 points; **signed total bias (pred minus actual):** 13.099 points.
- **Margin MAE:** 10.878 points.
- **Brier:** 0.2581; **log loss:** 0.7088.
- **Actual minutes matched to earlier projected minutes:** 908; **minutes MAE:** 5.05.

## Biggest forecast misses

| Eastern date | Game ID | Favored winner confidence | Actual winner | Winner correct? | Pred total | Final total | Total error | Home margin error |
|---|---|---:|---|---|---:|---:|---:|---:|
| 2026-11-27 | game:nba:0022600068 | 68.7% | away | NO | 234.8 | 173 | +61.8 | +10.1 |
| 2026-12-02 | game:nba:0022600327 | 59.1% | home | NO | 232.5 | 186 | +46.5 | -11.8 |
| 2026-11-29 | game:nba:0022600302 | 57.9% | away | NO | 241.5 | 198 | +43.5 | +10.9 |
| 2026-11-27 | game:nba:0022600071 | 55.0% | home | YES | 236.6 | 195 | +41.6 | -1.5 |
| 2026-12-01 | game:nba:0022600320 | 59.8% | home | NO | 240.0 | 200 | +40.0 | -10.0 |
| 2026-11-27 | game:nba:0022600066 | 60.3% | away | YES | 234.8 | 198 | +36.8 | +19.6 |
| 2026-12-01 | game:nba:0022600321 | 60.4% | home | YES | 238.5 | 205 | +33.5 | -0.1 |
| 2026-12-01 | game:nba:0022600324 | 66.2% | away | NO | 227.2 | 198 | +29.2 | +17.1 |
| 2026-11-30 | game:nba:0022600317 | 70.6% | home | NO | 229.4 | 257 | -27.6 | -16.7 |
| 2026-11-27 | game:nba:0022600073 | 53.6% | away | NO | 234.2 | 209 | +25.2 | +2.9 |

## Evidence-driven error diagnosis

- Consistent positive total bias suggests inspecting the possession generator's pace, estimated shooting efficiency, free-throw trip rate, three-point mix and offensive-rebound chains. Which component caused each loss is NOT proven by final score alone.
- Large player-minute MAE and unconfirmed-lineup flags indicate uncertain rotations; compare to a separate pretip late forecast before claiming an injury effect.
- A one-point loss from a 70% favorite is a real error but does not by itself prove overconfidence. Use probability calibration.

## Guarded online scoring-bias experiment

- **Walk-forward games meeting the 12-prior-final gate:** 19.
- **Raw → shadow total MAE:** 16.253 → 14.296.
- **Improvement in MAE:** 1.957.
- **Positive dates:** 2/2.
- **Evidence gate:** PASSED (research only).
- No automatic release of corrections, odds, player props or winner probabilities. Candidate evaluated strictly against games after each of its actual training-time cutoffs.

## Data limitations

- Archive can contain corrected historical game data, which does not establish the original retrieval time for every feature.
- Game timestamps for original forecasts and first verified final retrievals are preserved; no hindsight revisions.
- Missing injury/lineup source is not proof that everyone played.
- No wagering or guaranteed accuracy.


Experimental work: isolate pace and efficiency bias, test minutes/rotation shifts and compare against both baselines on matching game IDs with point-in-time cutoffs. No automatic promotion without forward validation.
Sources: official schedule via https://basketball-data.billmill.org/nba/stats/schedule ; existing NBA archive / sportsdataverse ingestion; https://www.espn.com/nba/scoreboard ; https://github.com/christianvittorio/nba-engine/tree/main/gpt_engine/v2 ; https://hashtagbasketball.com/nba-defense-vs-position (reference only, not ingested).
