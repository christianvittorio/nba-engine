# NBA forecasts for 2026-12-17
Data refresh: last successful run 2026-12-17T18:49:55Z UTC. Model nbaengine-0.1.0.

- POR at IND (game 401910130): P(home) sim 0.503 / Elo 0.525; mean score 112.7-112.7 (total 225.4); margin 50% [-10.3, 10.0], 80% [-19.3, 19.0]; total 80% [201.7, 250.4]; P(OT) 0.049; projected final IND 113 - POR 113 (the average outcome, not a single exact score).
  - betting line: IND margin -2.5, total 227.5; our simulator +0.1 (differs by +2.6); line-centred P(home) 0.450.
  - injury-adjusted: P(home) sim 0.503, margin shift +0.3 pts; rotation players listed out: Quenton Jackson (home), Jrue Holiday (away).
  - with rest and injuries: P(home) sim 0.450, margin shift -2.1 pts; second night of a back-to-back: home.
  - with back-to-back, form and injuries: P(home) sim 0.503, margin shift -0.5 pts; coming off a 10+ point win: home.
- DAL at PHI (game 401910131): P(home) sim 0.528 / Elo 0.619; mean score 112.8-111.7 (total 224.5); margin 50% [-9.1, 11.1], 80% [-18.2, 20.2]; total 80% [200.7, 248.4]; P(OT) 0.052; projected final PHI 113 - DAL 112 (the average outcome, not a single exact score).
  - betting line: PHI margin +7.5, total 225.5; our simulator +1.1 (differs by -6.4); line-centred P(home) 0.686.
  - injury-adjusted: P(home) sim 0.529, margin shift +0.6 pts; rotation players listed out: P.J. Washington (away).
  - with rest and injuries: P(home) sim 0.616, margin shift +3.4 pts; second night of a back-to-back: away.
  - with back-to-back, form and injuries: P(home) sim 0.617, margin shift +3.4 pts; coming off a 10+ point win: neither team.
- ATL at DEN (game 401910132): P(home) sim 0.575 / Elo 0.592; mean score 116.8-113.6 (total 230.4); margin 50% [-7.1, 13.1], 80% [-16.2, 22.2]; total 80% [205.6, 255.4]; P(OT) 0.051; projected final DEN 117 - ATL 114 (the average outcome, not a single exact score).
  - betting line: DEN margin +4.5, total 233.5; our simulator +3.1 (differs by -1.4); line-centred P(home) 0.604.
  - injury-adjusted: P(home) sim 0.623, margin shift +1.9 pts; rotation players listed out: Spencer Jones (home), Jalen Johnson (away).
  - with rest and injuries: P(home) sim 0.623, margin shift +1.9 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.623, margin shift +1.9 pts; coming off a 10+ point win: neither team.

monitor: last 200 completed forecasted games - log loss blend_v2=0.6571, elo=0.6354, elo_all=0.6372, elo_full=0.6487, elo_inj=0.6404, elo_rest=0.6425, elo_sit=0.6378, elo_v2=0.6590, final_v2=0.6632, home_const=0.6965, sim_mc=0.6277, sim_mc_all=0.6252, sim_mc_av=0.6290, sim_mc_avsit=0.6300, sim_mc_full=0.6317, sim_mc_inj=0.6270, sim_mc_mkt=0.6126, sim_mc_raw=0.6268, sim_mc_rest=0.6297, sim_mc_sit=0.6271

Known gaps: injuries come only from ESPN's unofficial list; no confirmed lineups, no travel distance; rest/injury-adjusted lines are separate and experimental (rest effect fitted on 2023-2026 projections, see artifacts/rest_fit.json).