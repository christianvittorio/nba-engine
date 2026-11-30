- **Us versus the book (all 223 games with a line):** margin miss 11.2 vs 10.7; total miss 15.4 vs 14.4. The book is closer on totals, so our totals should be pulled toward the line. The book is closer on margins.
- **Live scoreboard (log-loss, lower is better, 126 finished games with every version):** elo_v2 0.659, blend_v2 0.661, sim_mc 0.669, final_v2 0.676, sim_mc_all 0.680. Small sample, so treat gaps under about 0.03 as noise.
- **Margin bias:** -0.1 ± 1.0 over 225 games, so there is no bias to correct.
- **Total bias:** we have been too high by 2.6 on average over 225 games (2.0 standard errors).
- **How much of today was luck:** 30% of today's games missed by 15+ points (season 28%); pure noise at our error size predicts about 29%. Today was no worse than normal variance.
- **Teams that surprised us:** NYK fell short of our projection by 29; ATL beat our projection by 29; SAS beat our projection by 19. Elo and the team profiles absorb these results automatically tomorrow; a single result moves a rating only a few points.
- **Player projections (projection minus actual, per player-game):** pts +0.69 today, +0.68 season; reb +0.07 today, +0.10 season; ast +0.13 today, +0.11 season; tpm +0.10 today, +0.05 season; stl -0.01 today, +0.05 season; blk +0.04 today, +0.02 season; tov +0.03 today, +0.04 season.
- **Availability:** 0 expected players sat and 19 unexpected players played today. Each miss feeds the play-probability calibration automatically.

**What changes next:**

- Use the market-centred total (`sim_mc_mkt`) for total bets; our own total has been less accurate than the line.
- Our pts projections are too high by 0.68 per player-game (7 standard errors over 3788 player-games): shift the pts ladders by that amount before pricing over/unders. (Ladder calibration covers part of this automatically; the rest is a pending change.)
- Already automatic: Elo ratings, team style profiles, player rates, the scoring-level correction, and the ladder and play-probability calibration all update from today's results.
- Pending (see `miss_analysis_2026-11-11.md`): refit Elo's home advantage (80 to about 45), stretch win probabilities, blend with Elo, correct the points projection bias.
