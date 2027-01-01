# GPT challenger forecasts — 2027-01-01

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 6 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 6.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| SAS @ WAS | 116-106 | 18.6% home | 222.0 | 116-104 | 18.3% home |
| ORL @ DET | 107-112 | 66.1% home | 219.2 | 104-108 | 59.8% home |
| LAC @ TOR | 109-114 | 69.0% home | 223.3 | 107-111 | 62.8% home |
| PHI @ MIL | 115-110 | 32.4% home | 225.6 | 115-109 | 35.3% home |
| DAL @ HOU | 111-115 | 65.9% home | 225.5 | 109-116 | 67.5% home |
| BOS @ UTA | 117-109 | 22.6% home | 225.2 | 118-105 | 19.7% home |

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
