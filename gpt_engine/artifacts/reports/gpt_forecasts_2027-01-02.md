# GPT challenger forecasts — 2027-01-02

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 10 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 10.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| CLE @ CHA | 111-113 | 59.1% home | 224.4 | — | — home |
| NYK @ DEN | 111-114 | 61.5% home | 224.6 | — | — home |
| MIN @ IND | 114-112 | 41.9% home | 225.3 | — | — home |
| MIA @ NOP | 116-112 | 34.6% home | 228.1 | — | — home |
| DAL @ ATL | 111-114 | 58.8% home | 225.2 | — | — home |
| LAL @ CHI | 116-112 | 34.9% home | 228.2 | — | — home |
| UTA @ OKC | 109-118 | 77.5% home | 226.9 | — | — home |
| BKN @ GSW | 111-114 | 63.5% home | 225.1 | — | — home |
| SAC @ PHX | 108-117 | 80.4% home | 224.9 | — | — home |
| BOS @ POR | 114-109 | 33.9% home | 222.7 | — | — home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 270
- Win Brier score: 0.2268
- Win log-loss: 0.6451
- Winner accuracy: 64.8%
- Margin MAE: 10.89 points
- Total MAE: 14.19 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 215

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6266 | 0.6391 |
| Winner accuracy | 66.0% | 63.3% |
| Margin MAE (lower better) | 10.62 | 10.73 |
| Total MAE (lower better) | 14.38 | 14.17 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
