# GPT challenger forecasts — 2026-12-14

Model: gpt-stat-v1.0. **Independent baseline** using historic game results; it does not use Claude's ratings, simulation outputs or player predictions.
Source: completed games in the shared SQLite archives; upcoming schedule from ESPN's unofficial feed.
Each new forecast is saved only before its game starts and is never replaced.
No player predictions or betting edges are claimed by this first release.

Found 11 scheduled games; skipped 0 already tipped-off games; GPT pregame forecasts for this date: 11.

| Game | GPT predicted score | GPT win probability | GPT total | Claude predicted score | Claude win probability |
|---|---:|---:|---:|---:|---:|
| TOR @ CHA | 112-111 | 48.2% home | 222.6 | — | — home |
| BKN @ DET | 107-117 | 81.0% home | 223.9 | — | — home |
| PHI @ ORL | 111-112 | 51.9% home | 222.7 | — | — home |
| WAS @ BOS | 105-116 | 83.8% home | 221.6 | — | — home |
| MIA @ CHI | 117-114 | 37.7% home | 231.3 | — | — home |
| MIL @ DAL | 111-117 | 71.6% home | 227.3 | — | — home |
| GSW @ MEM | 111-113 | 58.0% home | 223.7 | — | — home |
| NYK @ HOU | 110-114 | 66.7% home | 223.7 | — | — home |
| ATL @ PHX | 113-112 | 46.1% home | 225.4 | — | — home |
| MIN @ UTA | 115-109 | 30.3% home | 223.9 | — | — home |
| NOP @ LAL | 110-119 | 79.0% home | 229.3 | — | — home |

## GPT performance on completed, timestamp-validated forecasts

- Graded games: 128
- Win Brier score: 0.2488
- Win log-loss: 0.6935
- Winner accuracy: 59.4%
- Margin MAE: 10.86 points
- Total MAE: 15.53 points

## Fair head-to-head on matched completed games

Matched games (both forecasts pre-tip): 89

| Metric | GPT challenger | Claude existing |
|---|---:|---:|
| Win log-loss (lower better) | 0.6718 | 0.6865 |
| Winner accuracy | 59.6% | 58.4% |
| Margin MAE (lower better) | 10.10 | 10.27 |
| Total MAE (lower better) | 15.91 | 15.37 |

For a fair head-to-head, compare the same completed games, forecast lead times, and consistent pregame injury/lineup information. This report is informational, not a betting recommendation.
