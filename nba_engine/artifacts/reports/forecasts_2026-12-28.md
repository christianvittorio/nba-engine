# NBA forecasts for 2026-12-28
Data refresh: last successful run 2026-12-28T19:49:56Z UTC. Model nbaengine-0.1.0.

- NOP at TOR (game 401910207): P(home) sim 0.636 / Elo 0.765; mean score 113.5-108.3 (total 221.8); margin 50% [-5.1, 15.1], 80% [-13.0, 24.2]; total 80% [198.8, 246.4]; P(OT) 0.051; projected final TOR 114 - NOP 108 (the average outcome, not a single exact score).
  - betting line: TOR margin +4.5, total 222.5; our simulator +5.2 (differs by +0.7); line-centred P(home) 0.627.
  - injury-adjusted: P(home) sim 0.578, margin shift -2.9 pts; rotation players listed out: Scottie Barnes (home).
  - with rest and injuries: P(home) sim 0.578, margin shift -2.9 pts; second night of a back-to-back: neither team.
  - with back-to-back, form and injuries: P(home) sim 0.578, margin shift -2.9 pts; coming off a 10+ point win: neither team.
- CLE at BOS (game 401910208): P(home) sim 0.733 / Elo 0.833; mean score 114.6-105.6 (total 220.1); margin 50% [-2.3, 19.1], 80% [-10.2, 28.2]; total 80% [195.6, 244.4]; P(OT) 0.044; projected final BOS 115 - CLE 106 (the average outcome, not a single exact score).
  - betting line: BOS margin +10.5, total 221.5; our simulator +9.0 (differs by -1.5); line-centred P(home) 0.766.
  - injury-adjusted: P(home) sim 0.733, margin shift -0.0 pts; rotation players listed out: Jaylon Tyson (away).
  - with rest and injuries: P(home) sim 0.796, margin shift +2.8 pts; second night of a back-to-back: away.
  - with back-to-back, form and injuries: P(home) sim 0.797, margin shift +2.8 pts; coming off a 10+ point win: home, away.
- GSW at PHX (game 401910209): P(home) sim 0.550 / Elo 0.662; mean score 111.5-109.3 (total 220.8); margin 50% [-8.1, 12.1], 80% [-17.2, 21.2]; total 80% [196.7, 245.4]; P(OT) 0.048; projected final PHX 111 - GSW 109 (the average outcome, not a single exact score).
  - betting line: PHX margin +9.5, total 219.5; our simulator +2.2 (differs by -7.3); line-centred P(home) 0.729.
  - injury-adjusted: P(home) sim 0.636, margin shift +3.2 pts; rotation players listed out: Dillon Brooks (home), Koa Peat (home), Stephen Curry (away), Draymond Green (away), Al Horford (away), De'Anthony Melton (away).
  - with rest and injuries: P(home) sim 0.714, margin shift +5.9 pts; second night of a back-to-back: away.
  - with back-to-back, form and injuries: P(home) sim 0.715, margin shift +6.0 pts; coming off a 10+ point win: neither team.
- MIN at DEN (game 401910210): P(home) sim 0.527 / Elo 0.651; mean score 114.1-113.1 (total 227.1); margin 50% [-9.1, 11.1], 80% [-18.2, 20.2]; total 80% [202.6, 251.4]; P(OT) 0.053; projected final DEN 114 - MIN 113 (the average outcome, not a single exact score).
  - betting line: DEN margin +5.5, total 231.5; our simulator +1.0 (differs by -4.5); line-centred P(home) 0.631.
  - injury-adjusted: P(home) sim 0.551, margin shift +1.2 pts; rotation players listed out: Trevon Brazile (home), Spencer Jones (home), Joan Beringer (away), Terrence Shannon Jr. (away).
  - with rest and injuries: P(home) sim 0.555, margin shift +1.5 pts; second night of a back-to-back: home, away.
  - with back-to-back, form and injuries: P(home) sim 0.605, margin shift +3.2 pts; coming off a 10+ point win: home.

monitor: last 200 completed forecasted games - log loss blend_v2=0.6514, elo=0.6645, elo_all=0.6793, elo_full=0.6821, elo_inj=0.6751, elo_rest=0.6710, elo_sit=0.6682, elo_v2=0.6522, final_v2=0.6624, home_const=0.6974, sim_mc=0.6552, sim_mc_all=0.6611, sim_mc_av=0.6638, sim_mc_avsit=0.6642, sim_mc_full=0.6635, sim_mc_inj=0.6604, sim_mc_mkt=0.6418, sim_mc_raw=0.6514, sim_mc_rest=0.6573, sim_mc_sit=0.6543

Known gaps: injuries come only from ESPN's unofficial list; no confirmed lineups, no travel distance; rest/injury-adjusted lines are separate and experimental (rest effect fitted on 2023-2026 projections, see artifacts/rest_fit.json).