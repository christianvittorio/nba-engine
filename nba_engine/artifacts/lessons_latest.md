- **Us versus the book (all 213 games with a line):** margin miss 11.2 vs 10.7; total miss 15.5 vs 14.5. The book is closer on totals, so our totals should be pulled toward the line. The book is closer on margins.
- **Live scoreboard (log-loss, lower is better, 116 finished games with every version):** elo_v2 0.655, blend_v2 0.657, sim_mc 0.666, final_v2 0.675, sim_mc_all 0.679. Small sample, so treat gaps under about 0.03 as noise.
- **Margin bias:** -0.3 ± 1.0 over 215 games, so there is no bias to correct.
- **Total bias:** +2.6 ± 1.3 over 215 games, so there is no bias to correct.
- **How much of today was luck:** 60% of today's games missed by 15+ points (season 28%); pure noise at our error size predicts about 29%. Today was noisier than normal, so do not over-read it.
- **Teams that surprised us:** HOU beat our projection by 32; PHI fell short of our projection by 32; WAS fell short of our projection by 21. Elo and the team profiles absorb these results automatically tomorrow; a single result moves a rating only a few points.
- **Player projections (projection minus actual, per player-game):** pts -0.40 today, +0.68 season; reb -0.20 today, +0.10 season; ast -0.38 today, +0.11 season; tpm -0.13 today, +0.04 season; stl +0.20 today, +0.05 season; blk +0.08 today, +0.01 season; tov +0.15 today, +0.05 season.
- **Availability:** 0 expected players sat and 17 unexpected players played today. Each miss feeds the play-probability calibration automatically.

**What changes next:**

- Use the market-centred total (`sim_mc_mkt`) for total bets; our own total has been less accurate than the line.
- Our pts projections are too high by 0.68 per player-game (7 standard errors over 3591 player-games): shift the pts ladders by that amount before pricing over/unders. (Ladder calibration covers part of this automatically; the rest is a pending change.)
- Already automatic: Elo ratings, team style profiles, player rates, the scoring-level correction, and the ladder and play-probability calibration all update from today's results.
- Pending (see `miss_analysis_2026-11-11.md`): refit Elo's home advantage (80 to about 45), stretch win probabilities, blend with Elo, correct the points projection bias.
