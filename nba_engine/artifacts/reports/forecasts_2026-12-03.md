# NBA forecasts for 2026-12-03
Data refresh: last successful run 2026-12-03T11:02:06Z UTC. Model nbaengine-0.1.0.

- WAS at MIA (game 401910086): P(home) sim 0.788 / Elo 0.858; mean score 122.0-110.9 (total 232.9); margin 50% [2.0, 21.1], 80% [-8.2, 30.2]; total 80% [208.6, 257.4]; P(OT) 0.041; projected final MIA 122 - WAS 111 (the average outcome, not a single exact score).
  - betting line: MIA margin +10.5, total 231.5; our simulator +11.2 (differs by +0.7); line-centred P(home) 0.775.
  - injury-adjusted: P(home) sim 0.788, margin shift -0.0 pts; rotation players listed out: none.
  - with rest and injuries: P(home) sim 0.788, margin shift +0.0 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.788, margin shift +0.0 pts; coming off a 10+ point win: neither team.
- CLE at CHI (game 401910087): P(home) sim 0.404 / Elo 0.529; mean score 116.2-120.1 (total 236.3); margin 50% [-14.1, 6.1], 80% [-23.2, 15.2]; total 80% [210.6, 261.4]; P(OT) 0.049; projected final CLE 120 - CHI 116 (the average outcome, not a single exact score).
  - betting line: CHI margin -3.5, total 237.5; our simulator -3.9 (differs by -0.4); line-centred P(home) 0.406.
  - injury-adjusted: P(home) sim 0.371, margin shift -1.1 pts; rotation players listed out: Norman Powell (home), Norchad Omier (away).
  - with rest and injuries: P(home) sim 0.371, margin shift -1.1 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.371, margin shift -1.1 pts; coming off a 10+ point win: neither team.
- UTA at POR (game 401910089): P(home) sim 0.746 / Elo 0.854; mean score 118.0-108.2 (total 226.2); margin 50% [-2.4, 20.1], 80% [-9.2, 29.2]; total 80% [201.6, 250.4]; P(OT) 0.039; projected final POR 118 - UTA 108 (the average outcome, not a single exact score).
  - betting line: POR margin +10.5, total 224.5; our simulator +9.7 (differs by -0.8); line-centred P(home) 0.763.
  - injury-adjusted: P(home) sim 0.713, margin shift -2.0 pts; rotation players listed out: Yang Hansen (home), Damian Lillard (home), Josh Green (away), Svi Mykhailiuk (away).
  - with rest and injuries: P(home) sim 0.713, margin shift -2.0 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.713, margin shift -2.0 pts; coming off a 10+ point win: neither team.

monitor: last 200 completed forecasted games - log loss blend_v2=0.6720, elo=0.6392, elo_all=0.6463, elo_full=0.6568, elo_inj=0.6510, elo_rest=0.6467, elo_sit=0.6433, elo_v2=0.6719, final_v2=0.6818, home_const=0.6966, sim_mc=0.6374, sim_mc_all=0.6398, sim_mc_av=0.6463, sim_mc_avsit=0.6464, sim_mc_full=0.6453, sim_mc_inj=0.6420, sim_mc_mkt=0.6222, sim_mc_raw=0.6359, sim_mc_rest=0.6394, sim_mc_sit=0.6386

Known gaps: injuries come only from ESPN's unofficial list; no confirmed lineups, no travel distance; rest/injury-adjusted lines are separate and experimental (rest effect fitted on 2023-2026 projections, see artifacts/rest_fit.json).