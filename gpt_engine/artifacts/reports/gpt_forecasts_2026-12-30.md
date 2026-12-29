# GPT challenger forecasts — 2026-12-30

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 6 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 6.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| NOP @ DET | 107-117 | 81.0% home | 223.4 | — | — home |
| WAS @ TOR | 109-114 | 68.3% home | 222.8 | — | — home |
| BOS @ CHI | 116-110 | 28.9% home | 225.6 | — | — home |
| PHI @ PHX | 111-113 | 56.1% home | 224.1 | — | — home |
| NYK @ UTA | 114-111 | 37.6% home | 224.5 | — | — home |
| HOU @ GSW | 115-111 | 36.0% home | 225.8 | — | — home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 246
- Win Brier score: 0.2341
- Win log-loss: 0.6609
- Winner accuracy: 62.6%
- Margin MAE: 10.85 points
- Total MAE: 14.31 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 191

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6446 | 0.6542 |
| Winner accuracy | 63.3% | 61.3% |
| Margin MAE (lower better) | 10.53 | 10.66 |
| Total MAE (lower better) | 14.57 | 14.26 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
