# NBA Engine — Rolling weekly forecast postmortem — 2026-12-14 to 2026-12-20 ET

**Generated (UTC):** 2026-12-22T01:45:10Z
**Method:** original immutable first-issue forecasts only, joined by NBA game ID to independently sourced verified finals.
**Missing results remain UNGRADED**, not losses or wins.
**Status:** research / not statistically validated.

## Weekly metrics

- **Graded games:** 0.
- **Correct winners:** no graded games.
- **Total MAE:** None points; **signed total bias (pred minus actual):** None points.
- **Margin MAE:** None points.
- **Brier:** None; **log loss:** None.
- **Actual minutes matched to earlier projected minutes:** 0; **minutes MAE:** None.

## Biggest forecast misses

| Eastern date | Game ID | Favored winner confidence | Actual winner | Winner correct? | Pred total | Final total | Total error | Home margin error |
|---|---|---:|---|---|---:|---:|---:|---:|
| No verified settled forecasts in this period | — | — | — | — | — | — | — | — |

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
