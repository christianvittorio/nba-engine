- **Us versus the book (all 268 games with a line):** margin miss 11.1 vs 10.6; total miss 15.1 vs 14.2. The book is closer on totals, so our totals should be pulled toward the line. The book is closer on margins.
- **Live scoreboard (log-loss, lower is better, 171 finished games with every version):** blend_v2 0.653, elo_v2 0.654, sim_mc 0.657, final_v2 0.660, sim_mc_all 0.661. Small sample, so treat gaps under about 0.03 as noise.
- **Margin bias:** +0.1 ± 0.9 over 270 games, so there is no bias to correct.
- **Total bias:** +1.7 ± 1.2 over 270 games, so there is no bias to correct.
- **How much of today was luck:** 38% of today's games missed by 15+ points (season 29%); pure noise at our error size predicts about 29%. Today was no worse than normal variance.
- **Teams that surprised us:** CHI beat our projection by 32; UTA fell short of our projection by 32; IND beat our projection by 23. Elo and the team profiles absorb these results automatically tomorrow; a single result moves a rating only a few points.

**What changes next:**

- Use the market-centred total (`sim_mc_mkt`) for total bets; our own total has been less accurate than the line.
- Already automatic: Elo ratings, team style profiles, player rates, the scoring-level correction, and the ladder and play-probability calibration all update from today's results.
- Pending (see `miss_analysis_2026-11-11.md`): refit Elo's home advantage (80 to about 45), stretch win probabilities, blend with Elo, correct the points projection bias.
