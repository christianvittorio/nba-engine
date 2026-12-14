# NBA forecasts for 2026-12-13
Data refresh: last successful run 2026-12-14T00:36:12Z UTC. Model nbaengine-0.1.0.

- NOP at SAC (game 401910103): P(home) sim 0.432 / Elo 0.513; mean score 112.5-115.2 (total 227.7); margin 50% [-13.1, 7.1], 80% [-22.2, 16.2]; total 80% [203.7, 252.4]; P(OT) 0.051; projected final NOP 115 - SAC 112 (the average outcome, not a single exact score).
  - betting line: SAC margin -5.5, total 230.5; our simulator -2.8 (differs by +2.7); line-centred P(home) 0.368.
  - injury-adjusted: P(home) sim 0.432, margin shift +0.4 pts; rotation players listed out: Keegan Murray (home), Bennedict Mathurin (away), Karlo Matkovic (away).
  - with rest and injuries: P(home) sim 0.432, margin shift +0.4 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.432, margin shift +0.4 pts; coming off a 10+ point win: neither team.

monitor: last 200 completed forecasted games - log loss blend_v2=0.6746, elo=0.6425, elo_all=0.6473, elo_full=0.6573, elo_inj=0.6515, elo_rest=0.6501, elo_sit=0.6474, elo_v2=0.6766, final_v2=0.6810, home_const=0.6976, sim_mc=0.6362, sim_mc_all=0.6365, sim_mc_av=0.6417, sim_mc_avsit=0.6418, sim_mc_full=0.6419, sim_mc_inj=0.6386, sim_mc_mkt=0.6172, sim_mc_raw=0.6348, sim_mc_rest=0.6382, sim_mc_sit=0.6371

Known gaps: injuries come only from ESPN's unofficial list; no confirmed lineups, no travel distance; rest/injury-adjusted lines are separate and experimental (rest effect fitted on 2023-2026 projections, see artifacts/rest_fit.json).