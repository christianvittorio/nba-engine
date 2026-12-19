# NBA forecasts for 2026-12-19
Data refresh: last successful run 2026-12-19T18:03:47Z UTC. Model nbaengine-0.1.0.

- POR at CHA (game 401910145): P(home) sim 0.525 / Elo 0.530; mean score 107.7-106.6 (total 214.3); margin 50% [-9.1, 11.1], 80% [-18.2, 20.2]; total 80% [189.6, 239.4]; P(OT) 0.047; projected final CHA 108 - POR 107 (the average outcome, not a single exact score).
  - betting line: CHA margin -4.5, total 211.5; our simulator +1.1 (differs by +5.6); line-centred P(home) 0.398.
  - injury-adjusted: P(home) sim 0.534, margin shift +1.0 pts; rotation players listed out: Jrue Holiday (away).
  - with rest and injuries: P(home) sim 0.502, margin shift -1.5 pts; second night of a back-to-back: home.
  - with back-to-back, form and injuries: P(home) sim 0.525, margin shift +0.1 pts; coming off a 10+ point win: home.
- ORL at ATL (game 401910146): P(home) sim 0.561 / Elo 0.674; mean score 112.1-109.3 (total 221.3); margin 50% [-7.1, 13.1], 80% [-16.2, 22.2]; total 80% [197.7, 245.4]; P(OT) 0.050; projected final ATL 112 - ORL 109 (the average outcome, not a single exact score).
  - betting line: ATL margin +4.5, total 216.5; our simulator +2.8 (differs by -1.7); line-centred P(home) 0.600.
  - injury-adjusted: P(home) sim 0.561, margin shift +0.1 pts; rotation players listed out: Jalen Johnson (home), Aaron Wiggins (home), Franz Wagner (away).
  - with rest and injuries: P(home) sim 0.641, margin shift +2.9 pts; second night of a back-to-back: away.
  - with back-to-back, form and injuries: P(home) sim 0.642, margin shift +2.9 pts; coming off a 10+ point win: neither team.
- CHI at DAL (game 401910147): P(home) sim 0.574 / Elo 0.686; mean score 117.6-114.3 (total 231.9); margin 50% [-7.1, 14.3], 80% [-16.2, 23.3]; total 80% [207.6, 256.4]; P(OT) 0.046; projected final DAL 118 - CHI 114 (the average outcome, not a single exact score).
  - betting line: DAL margin +6.5, total 227.5; our simulator +3.3 (differs by -3.2); line-centred P(home) 0.655.
  - injury-adjusted: P(home) sim 0.524, margin shift -2.3 pts; rotation players listed out: Jett Howard (home), Kyrie Irving (home), P.J. Washington (home).
  - with rest and injuries: P(home) sim 0.587, margin shift +0.5 pts; second night of a back-to-back: away.
  - with back-to-back, form and injuries: P(home) sim 0.587, margin shift +0.6 pts; coming off a 10+ point win: neither team.
- LAL at DEN (game 401910148): P(home) sim 0.487 / Elo 0.482; mean score 115.0-115.5 (total 230.5); margin 50% [-10.0, 9.1], 80% [-19.0, 18.2]; total 80% [205.6, 255.4]; P(OT) 0.049; projected final LAL 116 - DEN 115 (the average outcome, not a single exact score).
  - betting line: DEN margin +5.5, total 233.5; our simulator -0.5 (differs by -6.0); line-centred P(home) 0.631.
  - injury-adjusted: P(home) sim 0.487, margin shift -0.3 pts; rotation players listed out: Trevon Brazile (home).
  - with rest and injuries: P(home) sim 0.540, margin shift +2.4 pts; second night of a back-to-back: away.
  - with back-to-back, form and injuries: P(home) sim 0.487, margin shift +0.8 pts; coming off a 10+ point win: away.

monitor: last 200 completed forecasted games - log loss blend_v2=0.6636, elo=0.6423, elo_all=0.6455, elo_full=0.6555, elo_inj=0.6464, elo_rest=0.6508, elo_sit=0.6447, elo_v2=0.6651, final_v2=0.6687, home_const=0.6965, sim_mc=0.6338, sim_mc_all=0.6325, sim_mc_av=0.6381, sim_mc_avsit=0.6377, sim_mc_full=0.6398, sim_mc_inj=0.6340, sim_mc_mkt=0.6222, sim_mc_raw=0.6320, sim_mc_rest=0.6385, sim_mc_sit=0.6336

Known gaps: injuries come only from ESPN's unofficial list; no confirmed lineups, no travel distance; rest/injury-adjusted lines are separate and experimental (rest effect fitted on 2023-2026 projections, see artifacts/rest_fit.json).