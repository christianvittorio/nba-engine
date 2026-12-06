# NBA Engine — Rolling weekly forecast postmortem — 2026-11-29 to 2026-12-05 ET

**Generated (UTC):** 2026-12-06T23:30:40Z
**Method:** original immutable first-issue forecasts only, joined by NBA game ID to independently sourced verified finals.
**Missing results remain UNGRADED**, not losses or wins.
**Status:** research / not statistically validated.

## Weekly metrics

- **Graded games:** 43.
- **Correct winners:** 22/43 (51.2%).
- **Total MAE:** 16.265 points; **signed total bias (pred minus actual):** 10.495 points.
- **Margin MAE:** 10.568 points.
- **Brier:** 0.2558; **log loss:** 0.7036.
- **Actual minutes matched to earlier projected minutes:** 752; **minutes MAE:** 5.254.

## Biggest forecast misses

| Eastern date | Game ID | Favored winner confidence | Actual winner | Winner correct? | Pred total | Final total | Total error | Home margin error |
|---|---|---:|---|---|---:|---:|---:|---:|
| 2026-12-05 | game:nba:0022601204 | 51.3% | away | NO | 238.1 | 190 | +48.1 | +14.6 |
| 2026-12-02 | game:nba:0022600327 | 59.1% | home | NO | 232.5 | 186 | +46.5 | -11.8 |
| 2026-11-29 | game:nba:0022600302 | 57.9% | away | NO | 241.5 | 198 | +43.5 | +10.9 |
| 2026-12-01 | game:nba:0022600320 | 59.8% | home | NO | 240.0 | 200 | +40.0 | -10.0 |
| 2026-12-01 | game:nba:0022600321 | 60.4% | home | YES | 238.5 | 205 | +33.5 | -0.1 |
| 2026-12-04 | game:nba:0022601202 | 53.7% | home | YES | 234.7 | 205 | +29.7 | -6.9 |
| 2026-12-01 | game:nba:0022600324 | 66.2% | away | NO | 227.2 | 198 | +29.2 | +17.1 |
| 2026-11-30 | game:nba:0022600317 | 70.6% | home | NO | 229.4 | 257 | -27.6 | -16.7 |
| 2026-11-30 | game:nba:0022600315 | 62.6% | home | YES | 239.6 | 215 | +24.6 | +0.0 |
| 2026-12-02 | game:nba:0022600330 | 63.6% | away | NO | 223.8 | 200 | +23.8 | +14.4 |

## Evidence-driven error diagnosis

- Consistent positive total bias suggests inspecting the possession generator's pace, estimated shooting efficiency, free-throw trip rate, three-point mix and offensive-rebound chains. Which component caused each loss is NOT proven by final score alone.
- Large player-minute MAE and unconfirmed-lineup flags indicate uncertain rotations; compare to a separate pretip late forecast before claiming an injury effect.
- A one-point loss from a 70% favorite is a real error but does not by itself prove overconfidence. Use probability calibration.

## Guarded online scoring-bias experiment

- **Walk-forward games meeting the 12-prior-final gate:** 26.
- **Raw → shadow total MAE:** 17.076 → 15.639.
- **Improvement in MAE:** 1.436.
- **Positive dates:** 3/5.
- **Evidence gate:** PASSED (research only).
- No automatic release of corrections, odds, player props or winner probabilities. Candidate evaluated strictly against games after each of its actual training-time cutoffs.

## Data limitations

- Archive can contain corrected historical game data, which does not establish the original retrieval time for every feature.
- Game timestamps for original forecasts and first verified final retrievals are preserved; no hindsight revisions.
- Missing injury/lineup source is not proof that everyone played.
- No wagering or guaranteed accuracy.
