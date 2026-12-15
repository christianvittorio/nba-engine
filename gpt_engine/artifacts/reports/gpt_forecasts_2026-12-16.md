# GPT challenger forecasts — 2026-12-16

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 13 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 13.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| WAS @ BOS | 105-117 | 85.2% home | 221.5 | — | — home |
| LAC @ CHA | 109-112 | 61.5% home | 221.7 | — | — home |
| PHX @ DET | 109-114 | 69.7% home | 223.6 | — | — home |
| GSW @ IND | 113-113 | 49.6% home | 227.0 | — | — home |
| CLE @ ORL | 111-115 | 65.3% home | 225.3 | — | — home |
| DAL @ BKN | 114-112 | 43.2% home | 226.0 | — | — home |
| SAS @ TOR | 115-110 | 32.0% home | 224.6 | — | — home |
| UTA @ CHI | 113-116 | 59.7% home | 228.8 | — | — home |
| MIA @ MEM | 114-114 | 50.9% home | 228.3 | — | — home |
| NYK @ NOP | 115-110 | 33.7% home | 225.3 | — | — home |
| SAC @ OKC | 107-118 | 81.9% home | 224.9 | — | — home |
| MIL @ HOU | 109-120 | 84.4% home | 228.6 | — | — home |
| LAL @ MIN | 112-114 | 57.9% home | 225.8 | — | — home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 145
- Win Brier score: 0.2466
- Win log-loss: 0.6888
- Winner accuracy: 60.0%
- Margin MAE: 10.81 points
- Total MAE: 14.89 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 90

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6715 | 0.6851 |
| Winner accuracy | 60.0% | 58.9% |
| Margin MAE (lower better) | 10.11 | 10.26 |
| Total MAE (lower better) | 15.79 | 15.25 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
