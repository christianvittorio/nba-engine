## December 1 source-freshness fix: niche streaks must match TODAY'S real rest

The original November 30 Eastern daily NBA report erroneously marked
several teams that **played November 29** (including Denver, Detroit,
Lakers, Boston, San Antonio, New Orleans and Sacramento) as having
one or more rest days. Historical box scores from those games had
not been materialized into the game-history archive. The old code
simply used the last archived game to compute today's rest condition,
misapplying valid conditional historical records to an INELIGIBLE date.
This is a source-freshness failure, not evidence a 1–10 rest pattern
predicts the upcoming game.

The daily original and niche reports now query the **official scheduled
games in the current NBA warehouse**. If an earlier regular-season game
is at least 4 hours past source tip-off, but its final state and full
two-team box score are absent, that participating team's historical
niche results are marked **UNAVAILABLE — MISSING PRIOR FINALS**.
The other unaffected team can still have its venue/rest record shown;
all *relative rest* and defensive assertions involving the stale
opponent are explicitly withheld. The original game prediction remains
immutable, but the daily text warns that its feature history may
be outdated. Even a genuine three-season winning streak must not be
described as 'today's qualifying condition' until this source gate passes.

Do not silently fill the historical feature set using today's online
knowledge of final scores. Backfill and validate their timestamped
source in the normal warehouse ingest path first. The sourced missing
final gate is independently tested using a last-game-yesterday fixture
and incomplete one-team box score.

---
# NBA Engine V2: Guarded continuous learning and genuine second pretip forecasts

## Purpose
Automatically study the **original immutable first-issue forecasts** against only verified actual NBA final scores; produce a chronological self-learning scoring-bias experiment, a rolling 7-day postmortem, and independent near-tip forecast artifacts. The candidate must not silently overwrite past forecasts or claim odds, betting certainty or calibration.

## Daily workflow (today / tomorrow in US Eastern)
1. Source four-season NBA warehouse; capture actual public ESPN sportsbook odds before any new forecasts. Capture source-provenance and source retrieval timestamps.
2. Generate original first-issue forecasts as before, preserving the original `forecast_log.jsonl` and `daily_YYYY-MM-DD.md`.
3. **New:** `late_publish.py` independently re-simulates only already-issued original games when the sourced scheduled tip is **15 minutes to 4 hours away**. It captures the latest accessible as-of player status, uses the existing simulator at the new cutoff, and records a separately versioned `gpt-v2-research-late-shadow-0.1` prediction. Store `late_forecast_log.jsonl`, `late_YYYY-MM-DD_game-....json`, and `late_YYYY-MM-DD.md`. A second forecast cannot overwrite the original or run after tip; zero qualifying near-tip games is a valid no-new forecast state.
4. For up to two observed questionable/doubtful players with projected >=5 minutes, run an existing explicit **if OUT** player/minutes scenario. No injury probabilities are invented. All lineups remain UNCONFIRMED unless verified by a source; this pipeline does not call them confirmed.
5. Cross-reference actual captured sportsbook odds and frozen first-issue predictions as before. **New:** also compare eligible actual source quotes with the independent late forecast ledger where one exists. New quote was retrieved before late cutoff or is ineligible; never backdate.
6. Source verified final scores plus minutes where available. **New persistent `final_observations.jsonl`** appends the very first source observation of a finished game's result or later verified correction, preserving the earliest available timestamp across rebuilt SQLite warehouses. It refuses to backdate score revisions. A separate private `/tmp/gpt-v2-first-observed-finals.json` uses those immutable observations as the only allowed audit-training result times. The original final scores and first-issue forecasts are not overwritten. Grade original forecasts against real results without replacing the original ledger.
7. **New:** `adaptive_review.py` creates `weekly_latest.md`, and `shadow_YYYY-MM-DD.md` for today and tomorrow. Weeks are seven completed US Eastern dates through yesterday, with all verified forecast-final pairs and minutes metrics. Missing result = ungraded.
8. A research-only **scoring-bias shadow candidate** updates automatically from finalized games whose **source retrieval time is before the current forecast timestamp**. It shrinks total-point residuals toward zero using a 40-game prior, requires at least 12 earlier verified games, caps any point adjustment at ±8, and splits adjusted points evenly between teams. Source win probability, original predicted scores, player stats, spread, and sportsbook decisions **remain untouched**. This is not an approved production calibration.
9. **Prequential test:** for each eligible historical forecast, only finalized results observable before its ORIGINAL cutoff may train the candidate. Require >=10 evaluated eligible forecasts, at least two evaluation dates, >=0.75-point MAE improvement and two improving dates to flag a preliminary research-evidence pass. **Never automatically promote** or retune on this small historical holdout. Better later forward holdout is required before production.
10. The scheduled workflow publishes `daily_*.md`, `research_*.md`, `late_*.md`, `shadow_*.md`, `weekly_latest.md` and the two immutable ledgers. PR smoke artifacts are temporary and not committed to main.

## Limitations and deeper work
- Scoring bias is real descriptive evidence but the attribution between pace, free throws, 3P/2P shot mix, opponent efficiency, and offensive rebounds is still **unproven**. The weekly audit recommends examining each component; never fit a fixed -13.6 correction post hoc. Player-level minutes comparison is possible only when the actual results source has actual minutes.
- First-issue and near-tip models have **different cutoff timestamps**, are separately tracked, and should be graded separately. Near-tip may be unavailable if no trusted source or games fall outside the window.
- Source historical files can be corrected retrospectively; a historical backfill is not proof the original data was available before a previous event. This module gates **final observed outcomes** by actual retrieval timestamp, but does not pretend old features were all as-of-sourced.
- Actual sportsbook quote prices may be missing and never inferred. Alternate player prop prices remain unverified unless sourced at exact line and named book.
- Any auto-learning adjustment is **an experimental research-only shadow**, not a validated prediction or betting advice.
- The weekday late pass is expected to run in existing scheduled GitHub Actions (UTC 17:30/22:30) if NBA tips are in the late window. No fake predictions for days outside this window.
