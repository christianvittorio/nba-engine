# GPT challenger forecasts — 2026-12-18

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 12 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 12.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| OKC @ CHA | 112-110 | 43.5% home | 221.4 | 108-105 | 42.8% home |
| NYK @ WAS | 114-109 | 29.4% home | 222.9 | 113-104 | 26.5% home |
| GSW @ TOR | 112-114 | 56.4% home | 225.8 | 109-112 | 57.3% home |
| UTA @ BOS | 106-117 | 83.6% home | 223.0 | 102-117 | 84.9% home |
| ORL @ BKN | 114-111 | 38.8% home | 224.8 | 110-105 | 37.5% home |
| CLE @ DET | 110-115 | 69.4% home | 225.4 | 108-114 | 66.6% home |
| LAC @ MIA | 110-117 | 73.6% home | 227.5 | 110-116 | 64.4% home |
| HOU @ MEM | 114-112 | 42.8% home | 225.8 | 114-110 | 39.7% home |
| PHX @ MIL | 116-112 | 34.6% home | 228.7 | 114-109 | 37.8% home |
| LAL @ MIN | 112-114 | 56.5% home | 226.3 | 110-114 | 57.9% home |
| SAC @ NOP | 111-116 | 66.1% home | 227.1 | 110-117 | 67.9% home |
| CHI @ SAS | 108-118 | 82.1% home | 226.7 | 108-119 | 78.4% home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 163
- Win Brier score: 0.2415
- Win log-loss: 0.6771
- Winner accuracy: 60.7%
- Margin MAE: 10.72 points
- Total MAE: 14.41 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 108

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6566 | 0.6698 |
| Winner accuracy | 61.1% | 60.2% |
| Margin MAE (lower better) | 10.08 | 10.34 |
| Total MAE (lower better) | 14.91 | 14.73 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
