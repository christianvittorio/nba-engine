# GPT_ENGINE_V2 — 2026-12-05 PHT — archived recovery

This is a recovery from already committed original forecasts, **not** a new run, not the two-hour refresh, and not a completed 70/70/70 package. Earliest tip: 08:00 PHT; SAS @ DAL 10:30 PHT. Source Eastern date: 2026-12-04. Original simulator cutoff: 2026-12-03T12:47:38Z. Sources: [legacy simulation](https://github.com/christianvittorio/nba-engine/blob/main/gpt_engine/v2/artifacts/reports/daily_2026-12-04.md), [legacy market evidence](https://github.com/christianvittorio/nba-engine/blob/main/gpt_engine/v2/artifacts/reports/research_2026-12-04.md), [Claude archived forecast](https://github.com/christianvittorio/nba-engine/blob/main/nba_engine/artifacts/reports/forecasts_2026-12-04.md). Source timestamps are preserved below. No new live quote or outcome used.

## Independent comparison and weekly grading

## Moneyline and market research

| Game | Original GPT-v2 away/home probability | GPT-v2 total | Claude archived away/home model probability | Claude total |
|---|---|---:|---|---:|
| PHI @ ATL | 46.3% / 53.7% | 234.7 | 42.8% / 57.2% | 225.4 |
| SAS @ DAL | 61.8% / 38.2% | 232.1 | 70.9% / 29.1% | 224.1 |

Claude source refresh 2026-12-04T21:49:46Z, later than GPT cutoff. These are independent model estimates for matching team/date pairs, not a stable-ID validated cross-model join or a bookmaker price. Original GPT report had 8 quotes excluded after its frozen cutoff and 0 eligible original quotes; the two-way bookmaker prices and no-vig market probabilities cannot be recovered from that report. Claude's archived game-line context reports totals 227.5 and 223.5, but no direct timestamped named-book price available here. Do not infer executable odds, +EV, or a source-verified parlay. [GPT research](https://github.com/christianvittorio/nba-engine/blob/main/gpt_engine/v2/artifacts/reports/research_2026-12-04.md); [Claude forecast](https://github.com/christianvittorio/nba-engine/blob/main/nba_engine/artifacts/reports/forecasts_2026-12-04.md).


The archived legacy model remains uncalibrated. The new folder has not yet produced a scored live forecast; its own Brier/MAE are not available. These are separately labeled legacy metrics, not newly measured performance.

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


## Legacy scoring shadow (unpromoted)

# NBA Engine — Continuously learned scoring shadow — 2026-12-04 ET

**Issued at:** 2026-12-04T19:20:01Z
**RESEARCH SHADOW ONLY:** original forecasts and win probabilities are unchanged. No betting or staking recommendation.
**Inputs:** original first-issue NBA model forecasts, source-verified final observations retrieved before issuance, and optional independent late pretip forecasts.

**Eligible prior verified games:** 87; raw historical residual (actual minus predicted): -12.30 total points.
**Shrunk, capped research correction:** -8.00 combined points, split evenly between teams and NEVER used to change win probabilities.
**Prequential accuracy evidence:** 19 validation games, 16.253 raw total MAE versus 14.296 shadow total MAE.
**Auto-release gate:** research test passed but still NOT PRODUCTION.

| Matchup IDs (away @ home) | Prediction version | Tip UTC | Source cutoff UTC | Raw away–home | Shadow away–home | Raw / shadow combined total | Model home win P |
|---|---|---|---|---|---|---|---:|
| team:nba:1610612755 @ team:nba:1610612737 | gpt-v2-research-0.1 | 2026-12-05T00:00:00Z | 2026-12-03T12:47:38Z | 116.3–118.4 | 112.3–114.4 | 234.7 / 226.7 | 53.7% (UNCHANGED) |
| team:nba:1610612759 @ team:nba:1610612742 | gpt-v2-research-0.1 | 2026-12-05T02:30:00Z | 2026-12-03T12:47:38Z | 119.0–113.1 | 115.0–109.1 | 232.1 / 224.1 | 38.2% (UNCHANGED) |

**Still-untipped original game forecasts:** 2.
**Already tipped at this run:** 0, not re-forecast.
**Important:** Learned totals are NOT source-priced betting lines. Player projections, margin and win odds are not modified.
The scoring adjustment must undergo larger prospective validation before any automatic promotion.



## Next experiments

Evaluate possession pace, efficiency and rotation error using identical cutoff-aligned games; compare Claude and GPT on the same stable game IDs and holdout outcomes, not whichever forecast appears more favorable. Preserve the original model and require prospective improvement before promoting a patch. [Weekly source](https://github.com/christianvittorio/nba-engine/blob/main/gpt_engine/v2/artifacts/reports/weekly_latest.md); [Shadow source](https://github.com/christianvittorio/nba-engine/blob/main/gpt_engine/v2/artifacts/reports/shadow_2026-12-04.md).
