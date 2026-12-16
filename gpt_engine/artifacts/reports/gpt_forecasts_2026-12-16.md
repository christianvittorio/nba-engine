# GPT challenger forecasts — 2026-12-16

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 13 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 13.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| WAS @ BOS | 105-117 | 85.2% home | 221.5 | 99-115 | 87.4% home |
| LAC @ CHA | 109-112 | 61.5% home | 221.7 | 105-106 | 54.5% home |
| PHX @ DET | 109-114 | 69.7% home | 223.6 | 104-111 | 69.3% home |
| GSW @ IND | 113-113 | 49.6% home | 227.0 | 113-113 | 50.8% home |
| CLE @ ORL | 111-115 | 65.3% home | 225.3 | 110-113 | 59.2% home |
| DAL @ BKN | 114-112 | 43.2% home | 226.0 | 112-108 | 40.0% home |
| SAS @ TOR | 115-110 | 32.0% home | 224.6 | 112-107 | 38.7% home |
| UTA @ CHI | 113-116 | 59.7% home | 228.8 | 116-119 | 57.5% home |
| MIA @ MEM | 114-114 | 50.9% home | 228.3 | 116-116 | 50.5% home |
| NYK @ NOP | 115-110 | 33.7% home | 225.3 | 113-107 | 35.7% home |
| SAC @ OKC | 107-118 | 81.9% home | 224.9 | 103-119 | 88.3% home |
| MIL @ HOU | 109-120 | 84.4% home | 228.6 | 104-119 | 85.7% home |
| LAL @ MIN | 112-114 | 57.9% home | 225.8 | 110-113 | 57.8% home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 146
- Win Brier score: 0.2455
- Win log-loss: 0.6865
- Winner accuracy: 60.3%
- Margin MAE: 10.75 points
- Total MAE: 14.81 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 91

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6679 | 0.6828 |
| Winner accuracy | 60.4% | 59.3% |
| Margin MAE (lower better) | 10.02 | 10.15 |
| Total MAE (lower better) | 15.65 | 15.12 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
