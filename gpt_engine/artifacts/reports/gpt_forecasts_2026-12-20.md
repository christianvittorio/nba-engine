# GPT challenger forecasts — 2026-12-20

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 10 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 10.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| WAS @ BKN | 112-114 | 59.8% home | 225.8 | 110-112 | 55.3% home |
| HOU @ TOR | 115-111 | 36.4% home | 226.0 | 112-108 | 39.6% home |
| PHX @ MEM | 112-114 | 56.7% home | 226.1 | 111-112 | 52.6% home |
| UTA @ CLE | 112-117 | 68.0% home | 229.4 | 113-121 | 71.0% home |
| SAC @ MIA | 109-119 | 80.9% home | 227.6 | 109-121 | 81.2% home |
| OKC @ ATL | 112-114 | 56.5% home | 225.9 | 112-111 | 46.2% home |
| SAS @ NOP | 118-109 | 21.5% home | 226.7 | 117-108 | 27.5% home |
| DET @ BOS | 109-112 | 64.3% home | 221.1 | 103-107 | 60.8% home |
| GSW @ MIL | 116-113 | 37.0% home | 229.0 | 115-111 | 39.3% home |
| IND @ LAC | 113-112 | 48.4% home | 225.4 | 111-112 | 52.1% home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 179
- Win Brier score: 0.2413
- Win log-loss: 0.6771
- Winner accuracy: 61.5%
- Margin MAE: 10.60 points
- Total MAE: 14.29 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 124

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6592 | 0.6743 |
| Winner accuracy | 62.1% | 60.5% |
| Margin MAE (lower better) | 10.00 | 10.25 |
| Total MAE (lower better) | 14.67 | 14.65 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
