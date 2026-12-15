# NBA forecasts for 2026-12-15
Data refresh: last successful run 2026-12-15T06:12:57Z UTC. Model nbaengine-0.1.0.

- SAS at CLE (game 401910115): P(home) sim 0.376 / Elo 0.287; mean score 110.6-115.5 (total 226.1); margin 50% [-15.1, 5.1], 80% [-24.2, 14.2]; total 80% [201.6, 251.4]; P(OT) 0.044; projected final SAS 116 - CLE 111 (the average outcome, not a single exact score).
  - betting line: CLE margin -4.5, total 225.5; our simulator -4.9 (differs by -0.4); line-centred P(home) 0.381.
  - injury-adjusted: P(home) sim 0.399, margin shift +1.6 pts; rotation players listed out: De'Aaron Fox (away), Keldon Johnson (away), Luke Kornet (away).
  - with rest and injuries: P(home) sim 0.399, margin shift +1.6 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.399, margin shift +1.6 pts; coming off a 10+ point win: neither team.
- DEN at POR (game 401910116): P(home) sim 0.500 / Elo 0.602; mean score 113.3-113.3 (total 226.6); margin 50% [-10.3, 10.0], 80% [-19.3, 19.0]; total 80% [202.7, 251.4]; P(OT) 0.050; projected final POR 113 - DEN 113 (the average outcome, not a single exact score).
  - betting line: POR margin -1.5, total 231.5; our simulator +0.0 (differs by +1.5); line-centred P(home) 0.476.
  - injury-adjusted: P(home) sim 0.439, margin shift -2.9 pts; rotation players listed out: Jrue Holiday (home), Damian Lillard (home), Spencer Jones (away).
  - with rest and injuries: P(home) sim 0.439, margin shift -2.9 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.386, margin shift -4.6 pts; coming off a 10+ point win: away.

monitor: last 200 completed forecasted games - log loss blend_v2=0.6698, elo=0.6394, elo_all=0.6435, elo_full=0.6526, elo_inj=0.6468, elo_rest=0.6468, elo_sit=0.6450, elo_v2=0.6718, final_v2=0.6756, home_const=0.6976, sim_mc=0.6333, sim_mc_all=0.6326, sim_mc_av=0.6364, sim_mc_avsit=0.6373, sim_mc_full=0.6374, sim_mc_inj=0.6342, sim_mc_mkt=0.6162, sim_mc_raw=0.6321, sim_mc_rest=0.6351, sim_mc_sit=0.6342

Known gaps: injuries come only from ESPN's unofficial list; no confirmed lineups, no travel distance; rest/injury-adjusted lines are separate and experimental (rest effect fitted on 2023-2026 projections, see artifacts/rest_fit.json).