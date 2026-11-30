# NBA Engine — Rolling weekly forecast postmortem — 2026-11-23 to 2026-11-29 ET

**Generated (UTC):** 2026-11-30T23:32:39Z
**Method:** original immutable first-issue forecasts only, joined by NBA game ID to independently sourced verified finals.
**Missing results remain UNGRADED**, not losses or wins.
**Status:** research / not statistically validated.

## Weekly metrics

- **Graded games:** 38.
- **Correct winners:** 23/38 (60.5%).
- **Total MAE:** 17.941 points; **signed total bias (pred minus actual):** 12.882 points.
- **Margin MAE:** 9.712 points.
- **Brier:** 0.2155; **log loss:** 0.6201.
- **Actual minutes matched to earlier projected minutes:** 684; **minutes MAE:** 4.799.

## Biggest forecast misses

| Eastern date | Game ID | Favored winner confidence | Actual winner | Winner correct? | Pred total | Final total | Total error | Home margin error |
|---|---|---:|---|---|---:|---:|---:|---:|
| 2026-11-27 | game:nba:0022600068 | 68.7% | away | NO | 234.8 | 173 | +61.8 | +10.1 |
| 2026-11-27 | game:nba:0022600071 | 55.0% | home | YES | 236.6 | 195 | +41.6 | -1.5 |
| 2026-11-27 | game:nba:0022600066 | 60.3% | away | YES | 234.8 | 198 | +36.8 | +19.6 |
| 2026-11-24 | game:nba:0022600052 | 54.3% | away | YES | 225.8 | 190 | +35.8 | +16.6 |
| 2026-11-23 | game:nba:0022600295 | 78.5% | home | YES | 234.3 | 203 | +31.3 | -2.5 |
| 2026-11-25 | game:nba:0022600060 | 56.8% | away | NO | 231.8 | 201 | +30.8 | +9.6 |
| 2026-11-25 | game:nba:0022600055 | 55.8% | home | YES | 241.9 | 215 | +26.9 | -5.2 |
| 2026-11-25 | game:nba:0022600059 | 69.6% | home | YES | 238.6 | 212 | +26.6 | -9.0 |
| 2026-11-23 | game:nba:0022600291 | 74.7% | home | YES | 232.1 | 258 | -25.9 | -14.3 |
| 2026-11-27 | game:nba:0022600073 | 53.6% | away | NO | 234.2 | 209 | +25.2 | +2.9 |

## Evidence-driven error diagnosis

- Consistent positive total bias suggests inspecting the possession generator's pace, estimated shooting efficiency, free-throw trip rate, three-point mix and offensive-rebound chains. Which component caused each loss is NOT proven by final score alone.
- Large player-minute MAE and unconfirmed-lineup flags indicate uncertain rotations; compare to a separate pretip late forecast before claiming an injury effect.
- A one-point loss from a 70% favorite is a real error but does not by itself prove overconfidence. Use probability calibration.

## Guarded online scoring-bias experiment

- **Walk-forward games meeting the 12-prior-final gate:** 0.
- **Raw → shadow total MAE:** None → None.
- **Improvement in MAE:** None.
- **Positive dates:** 0/0.
- **Evidence gate:** NOT PASSED.
- No automatic release of corrections, odds, player props or winner probabilities. Candidate evaluated strictly against games after each of its actual training-time cutoffs.

## Data limitations

- Archive can contain corrected historical game data, which does not establish the original retrieval time for every feature.
- Game timestamps for original forecasts and first verified final retrievals are preserved; no hindsight revisions.
- Missing injury/lineup source is not proof that everyone played.
- No wagering or guaranteed accuracy.
