- **Us versus the book (all 378 games with a line):** margin miss 11.1 vs 10.8; total miss 14.6 vs 14.0. The book is closer on totals, so our totals should be pulled toward the line. We are level with the line on margins.
- **Live scoreboard (log-loss, lower is better, 281 finished games with every version):** elo_v2 0.628, blend_v2 0.629, final_v2 0.636, sim_mc 0.639, sim_mc_all 0.641. Small sample, so treat gaps under about 0.03 as noise.
- **Margin bias:** +0.5 ± 0.7 over 380 games, so there is no bias to correct.
- **Total bias:** +0.9 ± 0.9 over 380 games, so there is no bias to correct.
- **How much of today was luck:** 44% of today's games missed by 15+ points (season 28%); pure noise at our error size predicts about 29%. Today was noisier than normal, so do not over-read it.
- **Teams that surprised us:** IND fell short of our projection by 25; ORL beat our projection by 25; SAC fell short of our projection by 23. Elo and the team profiles absorb these results automatically tomorrow; a single result moves a rating only a few points.

**What changes next:**

- Use the market-centred total (`sim_mc_mkt`) for total bets; our own total has been less accurate than the line.
- Already automatic: Elo ratings, team style profiles, player rates, the scoring-level correction, and the ladder and play-probability calibration all update from today's results.
- Pending (see `miss_analysis_2026-11-11.md`): refit Elo's home advantage (80 to about 45), stretch win probabilities, blend with Elo, correct the points projection bias.
