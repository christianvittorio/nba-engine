# NBA forecasts for 2026-12-04
Data refresh: last successful run 2026-12-04T17:46:41Z UTC. Model nbaengine-0.1.0.

- PHI at ATL (game 401909450): P(home) sim 0.572 / Elo 0.638; mean score 114.1-111.3 (total 225.4); margin 50% [-7.1, 13.1], 80% [-16.2, 21.0]; total 80% [200.6, 249.4]; P(OT) 0.051; projected final ATL 114 - PHI 111 (the average outcome, not a single exact score).
  - betting line: ATL margin -1.5, total 227.5; our simulator +2.8 (differs by +4.3); line-centred P(home) 0.488.
  - injury-adjusted: P(home) sim 0.589, margin shift +0.8 pts; rotation players listed out: CJ McCollum (home), Jaylen Brown (away), Dean Wade (away).
  - with rest and injuries: P(home) sim 0.589, margin shift +0.8 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.572, margin shift -0.9 pts; coming off a 10+ point win: away.
- SAS at DAL (game 401909451): P(home) sim 0.291 / Elo 0.310; mean score 108.1-116.0 (total 224.1); margin 50% [-18.1, 2.1], 80% [-27.2, 11.2]; total 80% [199.6, 249.4]; P(OT) 0.044; projected final SAS 116 - DAL 108 (the average outcome, not a single exact score).
  - betting line: DAL margin -8.5, total 223.5; our simulator -8.0 (differs by +0.5); line-centred P(home) 0.279.
  - injury-adjusted: P(home) sim 0.288, margin shift -0.1 pts; rotation players listed out: Tobi Lawal (home).
  - with rest and injuries: P(home) sim 0.288, margin shift -0.1 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.246, margin shift -1.7 pts; coming off a 10+ point win: away.

monitor: last 200 completed forecasted games - log loss blend_v2=0.6627, elo=0.6336, elo_all=0.6400, elo_full=0.6502, elo_inj=0.6444, elo_rest=0.6407, elo_sit=0.6377, elo_v2=0.6628, final_v2=0.6724, home_const=0.6955, sim_mc=0.6314, sim_mc_all=0.6329, sim_mc_av=0.6383, sim_mc_avsit=0.6387, sim_mc_full=0.6385, sim_mc_inj=0.6353, sim_mc_mkt=0.6159, sim_mc_raw=0.6304, sim_mc_rest=0.6331, sim_mc_sit=0.6320

Known gaps: injuries come only from ESPN's unofficial list; no confirmed lineups, no travel distance; rest/injury-adjusted lines are separate and experimental (rest effect fitted on 2023-2026 projections, see artifacts/rest_fit.json).