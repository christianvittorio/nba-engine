# NBA forecasts for 2026-12-25
Data refresh: last successful run 2026-12-25T16:18:10Z UTC. Model nbaengine-0.1.0.

- SAS at NYK (game 401909097): P(home) sim 0.451 / Elo 0.371; mean score 105.7-107.6 (total 213.3); margin 50% [-12.1, 8.1], 80% [-20.2, 17.2]; total 80% [189.7, 237.4]; P(OT) 0.046; projected final SAS 108 - NYK 106 (the average outcome, not a single exact score).
  - betting line: NYK margin -4.5, total 211.5; our simulator -1.9 (differs by +2.6); line-centred P(home) 0.394.
  - injury-adjusted: P(home) sim 0.451, margin shift +0.7 pts; rotation players listed out: Mohamed Diawara (home), Miles McBride (home), Landry Shamet (home), De'Aaron Fox (away).
  - with rest and injuries: P(home) sim 0.451, margin shift +0.7 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.451, margin shift +0.7 pts; coming off a 10+ point win: neither team.
- MIA at BOS (game 401909098): P(home) sim 0.711 / Elo 0.807; mean score 115.9-107.7 (total 223.6); margin 50% [-2.1, 18.1], 80% [-11.2, 28.3]; total 80% [199.6, 248.4]; P(OT) 0.041; projected final BOS 116 - MIA 108 (the average outcome, not a single exact score).
  - betting line: BOS margin +6.5, total 226.5; our simulator +8.3 (differs by +1.8); line-centred P(home) 0.682.
  - injury-adjusted: P(home) sim 0.711, margin shift -0.0 pts; rotation players listed out: Amari Williams (home).
  - with rest and injuries: P(home) sim 0.711, margin shift -0.0 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.711, margin shift -0.0 pts; coming off a 10+ point win: neither team.
- PHI at LAL (game 401909099): P(home) sim 0.663 / Elo 0.771; mean score 114.7-108.4 (total 223.1); margin 50% [-4.1, 16.1], 80% [-13.2, 25.2]; total 80% [198.6, 247.4]; P(OT) 0.052; projected final LAL 115 - PHI 108 (the average outcome, not a single exact score).
  - betting line: LAL margin +1.5, total 219.5; our simulator +6.3 (differs by +4.8); line-centred P(home) 0.554.
  - injury-adjusted: P(home) sim 0.639, margin shift -1.6 pts; rotation players listed out: Luka Doncic (home), Joel Embiid (away).
  - with rest and injuries: P(home) sim 0.639, margin shift -1.6 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.639, margin shift -1.6 pts; coming off a 10+ point win: neither team.
- OKC at MIN (game 401909100): P(home) sim 0.548 / Elo 0.646; mean score 111.9-109.9 (total 221.8); margin 50% [-8.1, 12.1], 80% [-17.2, 21.2]; total 80% [197.7, 246.4]; P(OT) 0.048; projected final MIN 112 - OKC 110 (the average outcome, not a single exact score).
  - betting line: MIN margin +4.5, total 222.5; our simulator +2.0 (differs by -2.5); line-centred P(home) 0.600.
  - injury-adjusted: P(home) sim 0.520, margin shift -1.8 pts; rotation players listed out: Joan Beringer (home), Bones Hyland (home), Terrence Shannon Jr. (home), Ajay Mitchell (away), Jaylin Williams (away).
  - with rest and injuries: P(home) sim 0.520, margin shift -1.8 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.473, margin shift -3.5 pts; coming off a 10+ point win: away.
- DEN at GSW (game 401909101): P(home) sim 0.441 / Elo 0.438; mean score 113.1-115.6 (total 228.7); margin 50% [-12.0, 7.1], 80% [-22.2, 16.2]; total 80% [203.6, 253.4]; P(OT) 0.049; projected final DEN 116 - GSW 113 (the average outcome, not a single exact score).
  - betting line: GSW margin -4.5, total 236.5; our simulator -2.5 (differs by +2.0); line-centred P(home) 0.397.
  - injury-adjusted: P(home) sim 0.441, margin shift +0.3 pts; rotation players listed out: Draymond Green (home), De'Anthony Melton (home), Trevon Brazile (away), DeMar DeRozan (away), Spencer Jones (away).
  - with rest and injuries: P(home) sim 0.441, margin shift +0.3 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.408, margin shift -1.3 pts; coming off a 10+ point win: away.

monitor: last 200 completed forecasted games - log loss blend_v2=0.6534, elo=0.6585, elo_all=0.6646, elo_full=0.6684, elo_inj=0.6630, elo_rest=0.6636, elo_sit=0.6599, elo_v2=0.6544, final_v2=0.6587, home_const=0.7005, sim_mc=0.6486, sim_mc_all=0.6498, sim_mc_av=0.6532, sim_mc_avsit=0.6529, sim_mc_full=0.6526, sim_mc_inj=0.6496, sim_mc_mkt=0.6263, sim_mc_raw=0.6455, sim_mc_rest=0.6510, sim_mc_sit=0.6477

Known gaps: injuries come only from ESPN's unofficial list; no confirmed lineups, no travel distance; rest/injury-adjusted lines are separate and experimental (rest effect fitted on 2023-2026 projections, see artifacts/rest_fit.json).