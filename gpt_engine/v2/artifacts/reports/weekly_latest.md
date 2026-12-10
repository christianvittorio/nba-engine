# NBA Engine — Rolling weekly forecast postmortem — 2026-12-03 to 2026-12-09 ET

**Generated (UTC):** 2026-12-10T07:02:27Z
**Method:** original immutable first-issue forecasts only, joined by NBA game ID to independently sourced verified finals.
**Missing results remain UNGRADED**, not losses or wins.
**Status:** research / not statistically validated.

## Weekly metrics

- **Graded games:** 20.
- **Correct winners:** 13/20 (65.0%).
- **Total MAE:** 15.339 points; **signed total bias (pred minus actual):** 7.877 points.
- **Margin MAE:** 11.477 points.
- **Brier:** 0.2158; **log loss:** 0.6188.
- **Actual minutes matched to earlier projected minutes:** 370; **minutes MAE:** 5.348.

## Biggest forecast misses

| Eastern date | Game ID | Favored winner confidence | Actual winner | Winner correct? | Pred total | Final total | Total error | Home margin error |
|---|---|---:|---|---|---:|---:|---:|---:|
| 2026-12-05 | game:nba:0022601204 | 51.3% | away | NO | 238.1 | 190 | +48.1 | +14.6 |
| 2026-12-08 | game:nba:0022601230 | 57.4% | away | NO | 236.4 | 200 | +36.4 | +21.0 |
| 2026-12-04 | game:nba:0022601202 | 53.7% | home | YES | 234.7 | 205 | +29.7 | -6.9 |
| 2026-12-07 | game:nba:0022601214 | 60.7% | away | NO | 235.6 | 209 | +26.6 | +31.6 |
| 2026-12-03 | game:nba:0022600338 | 51.4% | away | YES | 242.6 | 220 | +22.6 | +11.5 |
| 2026-12-08 | game:nba:0022601229 | 58.0% | away | YES | 227.2 | 208 | +19.2 | +11.0 |
| 2026-12-06 | game:nba:0022601206 | 52.1% | home | YES | 225.9 | 245 | -19.1 | -25.7 |
| 2026-12-04 | game:nba:0022601203 | 61.8% | away | YES | 232.1 | 251 | -18.9 | +1.0 |
| 2026-12-06 | game:nba:0022601209 | 75.3% | home | YES | 226.5 | 209 | +17.5 | +10.4 |
| 2026-12-03 | game:nba:0022600337 | 70.6% | home | YES | 234.2 | 246 | -11.8 | +5.6 |

## Evidence-driven error diagnosis

- Consistent positive total bias suggests inspecting the possession generator's pace, estimated shooting efficiency, free-throw trip rate, three-point mix and offensive-rebound chains. Which component caused each loss is NOT proven by final score alone.
- Large player-minute MAE and unconfirmed-lineup flags indicate uncertain rotations; compare to a separate pretip late forecast before claiming an injury effect.
- A one-point loss from a 70% favorite is a real error but does not by itself prove overconfidence. Use probability calibration.

## Guarded online scoring-bias experiment

- **Walk-forward games meeting the 12-prior-final gate:** 39.
- **Raw → shadow total MAE:** 15.784 → 14.601.
- **Improvement in MAE:** 1.183.
- **Positive dates:** 5/8.
- **Evidence gate:** PASSED (research only).
- No automatic release of corrections, odds, player props or winner probabilities. Candidate evaluated strictly against games after each of its actual training-time cutoffs.

## Data limitations

- Archive can contain corrected historical game data, which does not establish the original retrieval time for every feature.
- Game timestamps for original forecasts and first verified final retrievals are preserved; no hindsight revisions.
- Missing injury/lineup source is not proof that everyone played.
- No wagering or guaranteed accuracy.
