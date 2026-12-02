# NBA Engine — Rolling weekly forecast postmortem — 2026-11-25 to 2026-12-01 ET

**Generated (UTC):** 2026-12-02T21:57:40Z
**Method:** original immutable first-issue forecasts only, joined by NBA game ID to independently sourced verified finals.
**Missing results remain UNGRADED**, not losses or wins.
**Status:** research / not statistically validated.

## Weekly metrics

- **Graded games:** 50.
- **Correct winners:** 26/50 (52.0%).
- **Total MAE:** 17.598 points; **signed total bias (pred minus actual):** 14.792 points.
- **Margin MAE:** 10.299 points.
- **Brier:** 0.2446; **log loss:** 0.6814.
- **Actual minutes matched to earlier projected minutes:** 871; **minutes MAE:** 4.918.

## Biggest forecast misses

| Eastern date | Game ID | Favored winner confidence | Actual winner | Winner correct? | Pred total | Final total | Total error | Home margin error |
|---|---|---:|---|---|---:|---:|---:|---:|
| 2026-11-27 | game:nba:0022600068 | 68.7% | away | NO | 234.8 | 173 | +61.8 | +10.1 |
| 2026-11-29 | game:nba:0022600302 | 57.9% | away | NO | 241.5 | 198 | +43.5 | +10.9 |
| 2026-11-27 | game:nba:0022600071 | 55.0% | home | YES | 236.6 | 195 | +41.6 | -1.5 |
| 2026-12-01 | game:nba:0022600320 | 59.8% | home | NO | 240.0 | 200 | +40.0 | -10.0 |
| 2026-11-27 | game:nba:0022600066 | 60.3% | away | YES | 234.8 | 198 | +36.8 | +19.6 |
| 2026-12-01 | game:nba:0022600321 | 60.4% | home | YES | 238.5 | 205 | +33.5 | -0.1 |
| 2026-11-25 | game:nba:0022600060 | 56.8% | away | NO | 231.8 | 201 | +30.8 | +9.6 |
| 2026-12-01 | game:nba:0022600324 | 66.2% | away | NO | 227.2 | 198 | +29.2 | +17.1 |
| 2026-11-30 | game:nba:0022600317 | 70.6% | home | NO | 229.4 | 257 | -27.6 | -16.7 |
| 2026-11-25 | game:nba:0022600055 | 55.8% | home | YES | 241.9 | 215 | +26.9 | -5.2 |

## Evidence-driven error diagnosis

- Consistent positive total bias suggests inspecting the possession generator's pace, estimated shooting efficiency, free-throw trip rate, three-point mix and offensive-rebound chains. Which component caused each loss is NOT proven by final score alone.
- Large player-minute MAE and unconfirmed-lineup flags indicate uncertain rotations; compare to a separate pretip late forecast before claiming an injury effect.
- A one-point loss from a 70% favorite is a real error but does not by itself prove overconfidence. Use probability calibration.

## Guarded online scoring-bias experiment

- **Walk-forward games meeting the 12-prior-final gate:** 8.
- **Raw → shadow total MAE:** 16.935 → 14.356.
- **Improvement in MAE:** 2.579.
- **Positive dates:** 1/1.
- **Evidence gate:** NOT PASSED.
- No automatic release of corrections, odds, player props or winner probabilities. Candidate evaluated strictly against games after each of its actual training-time cutoffs.

## Data limitations

- Archive can contain corrected historical game data, which does not establish the original retrieval time for every feature.
- Game timestamps for original forecasts and first verified final retrievals are preserved; no hindsight revisions.
- Missing injury/lineup source is not proof that everyone played.
- No wagering or guaranteed accuracy.
