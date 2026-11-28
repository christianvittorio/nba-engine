# NBA forecasts for 2026-11-28
Data refresh: last successful run 2026-11-28T21:31:28Z UTC. Model nbaengine-0.1.0.

- ORL at WAS (game 401910046): P(home) sim 0.396 / Elo 0.449; mean score 109.0-113.3 (total 222.3); margin 50% [-14.0, 6.3], 80% [-23.0, 15.3]; total 80% [198.7, 246.4]; P(OT) 0.047; projected final ORL 113 - WAS 109 (the average outcome, not a single exact score).
  - betting line: WAS margin -3.5, total 218.5; our simulator -4.3 (differs by -0.8); line-centred P(home) 0.400.
  - injury-adjusted: P(home) sim 0.398, margin shift +0.1 pts; rotation players listed out: Colin Castleton (away).
  - with rest and injuries: P(home) sim 0.398, margin shift +0.1 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.398, margin shift +0.1 pts; coming off a 10+ point win: neither team.
- BKN at CHA (game 401910047): P(home) sim 0.709 / Elo 0.768; mean score 109.7-101.7 (total 211.3); margin 50% [-2.1, 18.1], 80% [-11.2, 27.2]; total 80% [187.7, 236.4]; P(OT) 0.041; projected final CHA 110 - BKN 102 (the average outcome, not a single exact score).
  - betting line: CHA margin +6.5, total 212.5; our simulator +8.0 (differs by +1.5); line-centred P(home) 0.683.
  - injury-adjusted: P(home) sim 0.692, margin shift -0.5 pts; rotation players listed out: Grayson Allen (home), Nolan Traore (away).
  - with rest and injuries: P(home) sim 0.768, margin shift +2.2 pts; second night of a back-to-back: away.
  - with back-to-back, form and injuries: P(home) sim 0.768, margin shift +2.3 pts; coming off a 10+ point win: neither team.
- IND at CHI (game 401910048): P(home) sim 0.552 / Elo 0.707; mean score 117.8-115.5 (total 233.4); margin 50% [-8.3, 12.0], 80% [-17.3, 21.0]; total 80% [208.6, 257.4]; P(OT) 0.048; projected final CHI 118 - IND 116 (the average outcome, not a single exact score).
  - betting line: CHI margin +2.5, total 233.5; our simulator +2.3 (differs by -0.2); line-centred P(home) 0.552.
  - injury-adjusted: P(home) sim 0.552, margin shift -0.6 pts; rotation players listed out: Norman Powell (home), T.J. McConnell (away).
  - with rest and injuries: P(home) sim 0.608, margin shift +2.2 pts; second night of a back-to-back: away.
  - with back-to-back, form and injuries: P(home) sim 0.610, margin shift +2.2 pts; coming off a 10+ point win: neither team.
- OKC at MIL (game 401910049): P(home) sim 0.240 / Elo 0.237; mean score 105.1-115.5 (total 220.7); margin 50% [-20.1, 0.1], 80% [-30.3, 9.2]; total 80% [196.7, 245.4]; P(OT) 0.044; projected final OKC 116 - MIL 105 (the average outcome, not a single exact score).
  - betting line: MIL margin -12.5, total 228.5; our simulator -10.4 (differs by +2.1); line-centred P(home) 0.196.
  - injury-adjusted: P(home) sim 0.269, margin shift +1.1 pts; rotation players listed out: Aday Mara (away), Nikola Topic (away), Jaylin Williams (away).
  - with rest and injuries: P(home) sim 0.208, margin shift -1.3 pts; second night of a back-to-back: home.
  - with back-to-back, form and injuries: P(home) sim 0.207, margin shift -1.4 pts; coming off a 10+ point win: neither team.
- PHI at HOU (game 401910050): P(home) sim 0.667 / Elo 0.689; mean score 113.9-107.7 (total 221.7); margin 50% [-3.0, 16.1], 80% [-12.0, 25.2]; total 80% [197.7, 245.4]; P(OT) 0.040; projected final HOU 114 - PHI 108 (the average outcome, not a single exact score).
  - betting line: HOU margin +13.5, total 219.5; our simulator +6.2 (differs by -7.3); line-centred P(home) 0.831.
  - injury-adjusted: P(home) sim 0.838, margin shift +7.0 pts; rotation players listed out: Jaylen Brown (away), Joel Embiid (away), LeBron James (away).
  - with rest and injuries: P(home) sim 0.887, margin shift +9.8 pts; second night of a back-to-back: away.
  - with back-to-back, form and injuries: P(home) sim 0.888, margin shift +9.8 pts; coming off a 10+ point win: home, away.

monitor: last 200 completed forecasted games - log loss blend_v2=0.6489, elo=0.6117, elo_all=0.6203, elo_full=0.6319, elo_inj=0.6290, elo_rest=0.6154, elo_sit=0.6102, elo_v2=0.6464, final_v2=0.6668, home_const=0.6966, sim_mc=0.6145, sim_mc_all=0.6166, sim_mc_av=0.6369, sim_mc_avsit=0.6369, sim_mc_full=0.6234, sim_mc_inj=0.6216, sim_mc_mkt=0.6059, sim_mc_raw=0.6170, sim_mc_rest=0.6144, sim_mc_sit=0.6127

Known gaps: injuries come only from ESPN's unofficial list; no confirmed lineups, no travel distance; rest/injury-adjusted lines are separate and experimental (rest effect fitted on 2023-2026 projections, see artifacts/rest_fit.json).