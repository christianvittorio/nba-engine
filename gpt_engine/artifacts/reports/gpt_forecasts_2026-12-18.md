# GPT challenger forecasts — 2026-12-18

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 12 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 12.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| OKC @ CHA | 112-110 | 43.5% home | 221.4 | — | — home |
| NYK @ WAS | 114-109 | 29.4% home | 222.9 | — | — home |
| GSW @ TOR | 112-114 | 56.4% home | 225.8 | — | — home |
| UTA @ BOS | 106-117 | 83.6% home | 223.0 | — | — home |
| ORL @ BKN | 114-111 | 38.8% home | 224.8 | — | — home |
| CLE @ DET | 110-115 | 69.4% home | 225.4 | — | — home |
| LAC @ MIA | 110-117 | 73.6% home | 227.5 | — | — home |
| HOU @ MEM | 114-112 | 42.8% home | 225.8 | — | — home |
| PHX @ MIL | 116-112 | 34.6% home | 228.7 | — | — home |
| LAL @ MIN | 112-114 | 56.5% home | 226.3 | — | — home |
| SAC @ NOP | 111-116 | 66.1% home | 227.1 | — | — home |
| CHI @ SAS | 108-118 | 82.1% home | 226.7 | — | — home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 160
- Win Brier score: 0.2418
- Win log-loss: 0.6777
- Winner accuracy: 60.6%
- Margin MAE: 10.82 points
- Total MAE: 14.47 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 105

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6570 | 0.6680 |
| Winner accuracy | 61.0% | 61.0% |
| Margin MAE (lower better) | 10.22 | 10.44 |
| Total MAE (lower better) | 15.02 | 14.87 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
