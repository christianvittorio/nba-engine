# GPT challenger forecasts — 2026-12-02

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 11 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 11.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| MEM @ DET | 110-115 | 67.9% home | 225.3 | 106-115 | 73.7% home |
| DEN @ PHI | 114-115 | 52.5% home | 229.2 | 114-113 | 49.1% home |
| CHA @ BOS | 106-113 | 74.6% home | 219.2 | 99-108 | 73.6% home |
| ORL @ DAL | 111-112 | 54.3% home | 223.7 | 110-110 | 48.4% home |
| NYK @ MIL | 116-109 | 26.1% home | 224.3 | 112-104 | 28.3% home |
| LAL @ NOP | 117-112 | 29.2% home | 229.1 | 116-110 | 34.6% home |
| BKN @ OKC | 110-119 | 79.4% home | 228.1 | 101-116 | 86.2% home |
| IND @ ATL | 109-118 | 79.0% home | 226.7 | 109-118 | 71.2% home |
| TOR @ SAS | 108-116 | 77.2% home | 224.3 | 106-113 | 68.8% home |
| SAC @ PHX | 109-117 | 77.5% home | 226.6 | 105-115 | 77.2% home |
| MIN @ LAC | 115-110 | 31.4% home | 224.7 | 111-106 | 37.9% home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 75
- Win Brier score: 0.2492
- Win log-loss: 0.6924
- Winner accuracy: 56.0%
- Margin MAE: 10.12 points
- Total MAE: 15.76 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 67

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6705 | 0.6915 |
| Winner accuracy | 58.2% | 56.7% |
| Margin MAE (lower better) | 10.16 | 10.33 |
| Total MAE (lower better) | 15.96 | 15.22 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
