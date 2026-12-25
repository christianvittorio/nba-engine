# GPT challenger forecasts — 2026-12-25

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 3 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 5.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| SAS @ NYK | 112-108 | 36.5% home | 220.4 | 108-106 | 45.1% home |
| MIA @ BOS | 110-116 | 71.0% home | 226.1 | 108-116 | 71.1% home |
| PHI @ LAL | 110-116 | 70.6% home | 225.9 | 108-115 | 66.3% home |
| OKC @ MIN | 111-114 | 59.3% home | 224.7 | 110-112 | 54.8% home |
| DEN @ GSW | 115-113 | 44.6% home | 228.1 | 116-113 | 44.1% home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 217
- Win Brier score: 0.2382
- Win log-loss: 0.6696
- Winner accuracy: 61.3%
- Margin MAE: 10.90 points
- Total MAE: 14.64 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 162

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6534 | 0.6630 |
| Winner accuracy | 61.7% | 59.9% |
| Margin MAE (lower better) | 10.54 | 10.78 |
| Total MAE (lower better) | 15.05 | 14.80 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
