# NBA forecasts for 2026-12-07
Data refresh: last successful run 2026-12-07T22:33:42Z UTC. Model nbaengine-0.1.0.

- MIA at IND (game 401937103): P(home) sim 0.434 / Elo 0.373; mean score 115.2-118.0 (total 233.3); margin 50% [-13.1, 7.1], 80% [-22.2, 16.2]; total 80% [208.6, 258.4]; P(OT) 0.051; projected final MIA 118 - IND 115 (the average outcome, not a single exact score).
  - betting line: IND margin +2.5, total 235.5; our simulator -2.8 (differs by -5.3); line-centred P(home) 0.538.
  - injury-adjusted: P(home) sim 0.424, margin shift -0.6 pts; rotation players listed out: Quenton Jackson (home).
  - with rest and injuries: P(home) sim 0.424, margin shift -0.6 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.424, margin shift -0.6 pts; coming off a 10+ point win: neither team.
- CHA at TOR (game 401937104): P(home) sim 0.602 / Elo 0.671; mean score 107.9-103.8 (total 211.7); margin 50% [-6.1, 14.1], 80% [-14.0, 23.2]; total 80% [187.7, 236.4]; P(OT) 0.052; projected final TOR 108 - CHA 104 (the average outcome, not a single exact score).
  - betting line: TOR margin +6.5, total 207.5; our simulator +4.1 (differs by -2.4); line-centred P(home) 0.662.
  - injury-adjusted: P(home) sim 0.560, margin shift -2.0 pts; rotation players listed out: RJ Barrett (home), Trayce Jackson-Davis (home).
  - with rest and injuries: P(home) sim 0.560, margin shift -2.0 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.560, margin shift -2.0 pts; coming off a 10+ point win: neither team.
- BKN at CHI (game 401937105): P(home) sim 0.639 / Elo 0.710; mean score 116.2-110.5 (total 226.7); margin 50% [-4.1, 16.1], 80% [-13.2, 25.2]; total 80% [201.6, 251.4]; P(OT) 0.046; projected final CHI 116 - BKN 111 (the average outcome, not a single exact score).
  - betting line: CHI margin +2.5, total 229.5; our simulator +5.7 (differs by +3.2); line-centred P(home) 0.581.
  - injury-adjusted: P(home) sim 0.630, margin shift -0.4 pts; rotation players listed out: Norman Powell (home), Nolan Traore (away), Moritz Wagner (away).
  - with rest and injuries: P(home) sim 0.630, margin shift -0.4 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.630, margin shift -0.4 pts; coming off a 10+ point win: neither team.
- GSW at NOP (game 401937106): P(home) sim 0.475 / Elo 0.492; mean score 111.7-112.8 (total 224.6); margin 50% [-11.1, 9.1], 80% [-20.2, 18.2]; total 80% [199.6, 248.4]; P(OT) 0.051; projected final GSW 113 - NOP 112 (the average outcome, not a single exact score).
  - betting line: NOP margin -3.5, total 235.5; our simulator -1.1 (differs by +2.4); line-centred P(home) 0.425.
  - injury-adjusted: P(home) sim 0.475, margin shift +0.0 pts; rotation players listed out: Bennedict Mathurin (home), Karlo Matkovic (home), Gary Payton II (away).
  - with rest and injuries: P(home) sim 0.475, margin shift +0.0 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.475, margin shift +0.0 pts; coming off a 10+ point win: neither team.

monitor: last 200 completed forecasted games - log loss blend_v2=0.6638, elo=0.6356, elo_all=0.6403, elo_full=0.6510, elo_inj=0.6452, elo_rest=0.6428, elo_sit=0.6394, elo_v2=0.6645, final_v2=0.6712, home_const=0.6976, sim_mc=0.6315, sim_mc_all=0.6318, sim_mc_av=0.6371, sim_mc_avsit=0.6369, sim_mc_full=0.6377, sim_mc_inj=0.6345, sim_mc_mkt=0.6164, sim_mc_raw=0.6304, sim_mc_rest=0.6331, sim_mc_sit=0.6314

Known gaps: injuries come only from ESPN's unofficial list; no confirmed lineups, no travel distance; rest/injury-adjusted lines are separate and experimental (rest effect fitted on 2023-2026 projections, see artifacts/rest_fit.json).