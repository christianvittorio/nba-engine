# NBA forecasts for 2026-12-22
Data refresh: last successful run 2026-12-22T20:11:27Z UTC. Model nbaengine-0.1.0.

- TOR at WAS (game 401910169): P(home) sim 0.365 / Elo 0.406; mean score 107.8-113.3 (total 221.1); margin 50% [-15.0, 5.3], 80% [-24.0, 13.2]; total 80% [197.7, 245.4]; P(OT) 0.048; projected final TOR 113 - WAS 108 (the average outcome, not a single exact score).
  - betting line: WAS margin +1.5, total 221.5; our simulator -5.4 (differs by -6.9); line-centred P(home) 0.524.
  - injury-adjusted: P(home) sim 0.440, margin shift +3.2 pts; rotation players listed out: Scottie Barnes (away), Trayce Jackson-Davis (away).
  - with rest and injuries: P(home) sim 0.440, margin shift +3.2 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.440, margin shift +3.2 pts; coming off a 10+ point win: neither team.
- DET at OKC (game 401910170): P(home) sim 0.568 / Elo 0.580; mean score 109.7-106.9 (total 216.6); margin 50% [-7.1, 13.1], 80% [-16.2, 21.0]; total 80% [192.7, 240.4]; P(OT) 0.054; projected final OKC 110 - DET 107 (the average outcome, not a single exact score).
  - betting line: OKC margin +1.5, total 219.5; our simulator +2.8 (differs by +1.3); line-centred P(home) 0.547.
  - injury-adjusted: P(home) sim 0.581, margin shift +0.7 pts; rotation players listed out: Alex Caruso (home), Ajay Mitchell (home), Jalen Duren (away).
  - with rest and injuries: P(home) sim 0.581, margin shift +0.7 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.632, margin shift +2.4 pts; coming off a 10+ point win: home.
- DAL at GSW (game 401910171): P(home) sim 0.534 / Elo 0.574; mean score 113.1-111.8 (total 224.9); margin 50% [-9.3, 11.0], 80% [-18.3, 20.0]; total 80% [200.6, 249.4]; P(OT) 0.047; projected final GSW 113 - DAL 112 (the average outcome, not a single exact score).
  - betting line: GSW margin +3.5, total 227.5; our simulator +1.3 (differs by -2.2); line-centred P(home) 0.577.
  - injury-adjusted: P(home) sim 0.570, margin shift +1.7 pts; rotation players listed out: De'Anthony Melton (home), Jett Howard (away), Kyrie Irving (away), P.J. Washington (away).
  - with rest and injuries: P(home) sim 0.570, margin shift +1.7 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.570, margin shift +1.7 pts; coming off a 10+ point win: home, away.

monitor: last 200 completed forecasted games - log loss blend_v2=0.6472, elo=0.6365, elo_all=0.6409, elo_full=0.6454, elo_inj=0.6369, elo_rest=0.6451, elo_sit=0.6404, elo_v2=0.6471, final_v2=0.6557, home_const=0.6955, sim_mc=0.6345, sim_mc_all=0.6335, sim_mc_av=0.6360, sim_mc_avsit=0.6366, sim_mc_full=0.6381, sim_mc_inj=0.6334, sim_mc_mkt=0.6165, sim_mc_raw=0.6325, sim_mc_rest=0.6388, sim_mc_sit=0.6346

Known gaps: injuries come only from ESPN's unofficial list; no confirmed lineups, no travel distance; rest/injury-adjusted lines are separate and experimental (rest effect fitted on 2023-2026 projections, see artifacts/rest_fit.json).