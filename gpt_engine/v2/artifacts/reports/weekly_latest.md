# NBA Engine — Rolling weekly forecast postmortem — 2026-12-06 to 2026-12-12 ET

**Generated (UTC):** 2026-12-13T09:45:52Z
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
