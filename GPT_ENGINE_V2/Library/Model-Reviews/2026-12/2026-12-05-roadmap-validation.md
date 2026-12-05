# GPT_ENGINE_V2 — Roadmap validation, December 5, 2026 (PHT)
 
**Status:** research candidates trained and evaluated; no new live model promoted. Historical reconstruction is not prospective performance. Original legacy and new-engine forecasts are unchanged.
 
## Audited data and baseline
 
Ten completed regular seasons (2016–17 through 2025–26) plus 325 current-season games: 12,304 regular-season games. Eleven source partitions passed schedule, team-pair, player identity and scoring checks. Historical team/player logs, player-game statuses and rotations were loaded; official injury reports are available from season ending 2019 onward. The DuckDB training warehouse is built in CI; raw data is not committed.
 
Latest reproduced legacy weekly result: 27/55 (49.1%), November 27–December 3 ET; Brier 0.2507, total MAE 17.00, total bias +12.65. Earlier 24/52 used fewer settled results. All archived legacy games graded: 52/90 (57.78%). Different sample from the historical holdouts.
 
## Historical comparisons
 
| Model / feature set | Holdout games | Accuracy | Brier | Total MAE | Total bias |
|---|---:|---:|---:|---:|---:|
| Elo | 1,230 | 68.78% | 0.20646 | — | — |
| Calibrated team ensemble | 1,230 | 67.24% | 0.20634 | 15.24 | +0.96 |
| Fitted event-rate Monte Carlo | 1,230 | 64.72% | 0.21928 | 15.19 | +0.40 |
 
All holdout metrics use 2025–26 regular season; event-rate simulation uses estimated possessions and paired empirical residuals, not a calibrated player-level possession simulator. Current-season reconstructed ensemble: 210/325 (64.62%), Brier 0.21851. Historical confidence >=90%: 30/33 (90.91%) at only 2.68% coverage; not 90% full-slate accuracy.
 
### Walk-forward season results
 
| Holdout season | Games | Accuracy | Brier |
|---|---:|---:|---:|
| 2022–23 | 1,230 | 63.01% | 0.22638 |
| 2023–24 | 1,230 | 64.31% | 0.21243 |
| 2024–25 | 1,230 | 66.91% | 0.21069 |
| 2025–26 | 1,230 | 67.24% | 0.20634 |
 
Each fold used chronologically earlier training, selection and calibration. Monthly and weekly metrics are in the original JSON artifact.
 
## Availability and travel research
 
Official injury research loaded 80,646 report rows; 61,130 lacked a matched prior/actual outcome. Status-conditioned minutes MAE improved from 10.90 to 6.55 in the eligible holdout sample. Injury-impact model margin MAE improved from 12.77 to 11.99 on 949 matched games. These observational effects are not causal player values or a verified starting-five source.
 
Travel/matchup ablation had 91.31% paired travel coverage; accuracy core 67.64%, augmented 67.56%; Brier 0.20926 vs 0.20961. Not promoted. City-level distance/elevation proxies are not actual team itineraries.
 
## Automation and remaining gates
 
- Hourly PHT pregame run retains original possession baseline, team-ensemble shadow, fitted event-rate shadow, official injury-minutes shadow, projected lineup priors, cross-model disagreement.
- Weekly training registers new candidates without overwriting the active shadow. Daily 16:30 PHT prospective monitoring; winner-only promotion requires >=200 eligible paired games, >=20 dates, bootstrap evidence for better Brier/log loss and no lower accuracy. Future candidates still require prospective evaluation.
- Exact-position DvP source and expanded stat-screen adapter added; source-health and live evidence coverage need verification. Live prop quotes require an explicitly configured provider or original source quote input; no paid request enabled by default. Actual confirmed starters remain unavailable unless sourced.
- Raw historical warehouse is rebuilt by CI rather than publishing provider data; no claim of point-in-time historical snapshots for every input.
- GitHub Actions publication initially conflicted with concurrent commits; artifacts survived. Recovery downloads the actual original artifact; shared bounded push retry is now configured.
 
## Evidence
 
- [Training run](https://github.com/christianvittorio/nba-engine/actions/runs/47456872204)
- [Historical roadmap run / original evidence artifact](https://github.com/christianvittorio/nba-engine/actions/runs/47457473601)
- [Travel ablation](https://github.com/christianvittorio/nba-engine/actions/runs/47458118185)
- [Monitoring first run](https://github.com/christianvittorio/nba-engine/actions/runs/47457943348)
- [Source documentation](https://github.com/llimllib/nba_data/blob/main/docs/DATA_DICTIONARY.md)
