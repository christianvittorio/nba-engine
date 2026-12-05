# NBA forecasts for 2026-12-05
Data refresh: last successful run 2026-12-05T21:42:51Z UTC. Model nbaengine-0.1.0.

- BOS at DET (game 401909452): P(home) sim 0.555 / Elo 0.621; mean score 105.1-102.7 (total 207.9); margin 50% [-8.3, 12.0], 80% [-16.2, 21.0]; total 80% [184.8, 232.4]; P(OT) 0.048; projected final DET 105 - BOS 103 (the average outcome, not a single exact score).
  - betting line: DET margin -5.5, total 207.5; our simulator +2.4 (differs by +7.9); line-centred P(home) 0.373.
  - injury-adjusted: P(home) sim 0.503, margin shift -2.9 pts; rotation players listed out: Cade Cunningham (home).
  - with rest and injuries: P(home) sim 0.503, margin shift -2.9 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.503, margin shift -2.9 pts; coming off a 10+ point win: neither team.
- MEM at POR (game 401909453): P(home) sim 0.630 / Elo 0.719; mean score 114.8-109.8 (total 224.6); margin 50% [-5.1, 15.1], 80% [-14.2, 24.2]; total 80% [200.7, 249.4]; P(OT) 0.046; projected final POR 115 - MEM 110 (the average outcome, not a single exact score).
  - betting line: POR margin +4.5, total 224.5; our simulator +5.1 (differs by +0.6); line-centred P(home) 0.622.
  - injury-adjusted: P(home) sim 0.622, margin shift -1.0 pts; rotation players listed out: Yang Hansen (home), Damian Lillard (home), Robert Williams III (home), Cameron Boozer (away), Jerami Grant (away).
  - with rest and injuries: P(home) sim 0.622, margin shift -1.0 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.622, margin shift -1.0 pts; coming off a 10+ point win: neither team.

monitor: last 200 completed forecasted games - log loss blend_v2=0.6642, elo=0.6349, elo_all=0.6410, elo_full=0.6506, elo_inj=0.6448, elo_rest=0.6421, elo_sit=0.6397, elo_v2=0.6643, final_v2=0.6731, home_const=0.6966, sim_mc=0.6324, sim_mc_all=0.6334, sim_mc_av=0.6382, sim_mc_avsit=0.6390, sim_mc_full=0.6387, sim_mc_inj=0.6355, sim_mc_mkt=0.6185, sim_mc_raw=0.6312, sim_mc_rest=0.6341, sim_mc_sit=0.6335

Known gaps: injuries come only from ESPN's unofficial list; no confirmed lineups, no travel distance; rest/injury-adjusted lines are separate and experimental (rest effect fitted on 2023-2026 projections, see artifacts/rest_fit.json).