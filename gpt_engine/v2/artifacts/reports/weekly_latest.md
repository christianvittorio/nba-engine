# NBA Engine — Rolling weekly forecast postmortem — 2026-12-04 to 2026-12-10 ET

**Generated (UTC):** 2026-12-12T03:34:06Z
**Method:** original immutable first-issue forecasts only, joined by NBA game ID to independently sourced verified finals.
**Missing results remain UNGRADED**, not losses or wins.
**Status:** research / not statistically validated.

## Weekly metrics

- **Graded games:** 30.
- **Correct winners:** 16/30 (53.3%).
- **Total MAE:** 14.517 points; **signed total bias (pred minus actual):** 5.903 points.
- **Margin MAE:** 13.554 points.
- **Brier:** 0.2491; **log loss:** 0.6931.
- **Actual minutes matched to earlier projected minutes:** 555; **minutes MAE:** 5.018.

## Biggest forecast misses

| Eastern date | Game ID | Favored winner confidence | Actual winner | Winner correct? | Pred total | Final total | Total error | Home margin error |
|---|---|---:|---|---|---:|---:|---:|---:|
| 2026-12-05 | game:nba:0022601204 | 51.3% | away | NO | 238.1 | 190 | +48.1 | +14.6 |
| 2026-12-08 | game:nba:0022601230 | 57.4% | away | NO | 236.4 | 200 | +36.4 | +21.0 |
| 2026-12-04 | game:nba:0022601202 | 53.7% | home | YES | 234.7 | 205 | +29.7 | -6.9 |
| 2026-12-10 | game:nba:0022601223 | 51.3% | home | NO | 231.3 | 259 | -27.7 | -25.4 |
| 2026-12-07 | game:nba:0022601214 | 60.7% | away | NO | 235.6 | 209 | +26.6 | +31.6 |
| 2026-12-10 | game:nba:0022601227 | 57.8% | away | NO | 227.8 | 203 | +24.8 | +20.3 |
| 2026-12-10 | game:nba:0022601217 | 50.1% | away | YES | 226.4 | 207 | +19.4 | +5.1 |
| 2026-12-08 | game:nba:0022601229 | 58.0% | away | YES | 227.2 | 208 | +19.2 | +11.0 |
| 2026-12-06 | game:nba:0022601206 | 52.1% | home | YES | 225.9 | 245 | -19.1 | -25.7 |
| 2026-12-10 | game:nba:0022601218 | 54.7% | home | NO | 229.9 | 211 | +18.9 | -2.6 |

## Evidence-driven error diagnosis

- Consistent positive total bias suggests inspecting the possession generator's pace, estimated shooting efficiency, free-throw trip rate, three-point mix and offensive-rebound chains. Which component caused each loss is NOT proven by final score alone.
- Large player-minute MAE and unconfirmed-lineup flags indicate uncertain rotations; compare to a separate pretip late forecast before claiming an injury effect.
- A one-point loss from a 70% favorite is a real error but does not by itself prove overconfidence. Use probability calibration.

## Guarded online scoring-bias experiment

- **Walk-forward games meeting the 12-prior-final gate:** 52.
- **Raw → shadow total MAE:** 15.046 → 14.043.
- **Improvement in MAE:** 1.003.
- **Positive dates:** 6/9.
- **Evidence gate:** PASSED (research only).
- No automatic release of corrections, odds, player props or winner probabilities. Candidate evaluated strictly against games after each of its actual training-time cutoffs.

## Data limitations

- Archive can contain corrected historical game data, which does not establish the original retrieval time for every feature.
- Game timestamps for original forecasts and first verified final retrievals are preserved; no hindsight revisions.
- Missing injury/lineup source is not proof that everyone played.
- No wagering or guaranteed accuracy.
