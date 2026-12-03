- **Us versus the book (all 241 games with a line):** margin miss 11.0 vs 10.6; total miss 15.2 vs 14.3. The book is closer on totals, so our totals should be pulled toward the line. The book is closer on margins.
- **Live scoreboard (log-loss, lower is better, 144 finished games with every version):** elo_v2 0.665, blend_v2 0.665, sim_mc 0.670, final_v2 0.674, sim_mc_all 0.677. Small sample, so treat gaps under about 0.03 as noise.
- **Margin bias:** -0.2 ± 0.9 over 243 games, so there is no bias to correct.
- **Total bias:** +2.2 ± 1.2 over 243 games, so there is no bias to correct.
- **How much of today was luck:** 36% of today's games missed by 15+ points (season 28%); pure noise at our error size predicts about 29%. Today was no worse than normal variance.
- **Teams that surprised us:** OKC fell short of our projection by 23; BKN beat our projection by 23; MIL beat our projection by 19. Elo and the team profiles absorb these results automatically tomorrow; a single result moves a rating only a few points.
- **Player projections (projection minus actual, per player-game):** pts +0.27 today, +0.63 season; reb -0.12 today, +0.08 season; ast +0.01 today, +0.10 season; tpm +0.07 today, +0.04 season; stl -0.01 today, +0.04 season; blk -0.02 today, +0.01 season; tov -0.01 today, +0.04 season.
- **Availability:** 0 expected players sat and 22 unexpected players played today. Each miss feeds the play-probability calibration automatically.

**What changes next:**

- Use the market-centred total (`sim_mc_mkt`) for total bets; our own total has been less accurate than the line.
- Our pts projections are too high by 0.63 per player-game (7 standard errors over 4136 player-games): shift the pts ladders by that amount before pricing over/unders. (Ladder calibration covers part of this automatically; the rest is a pending change.)
- Already automatic: Elo ratings, team style profiles, player rates, the scoring-level correction, and the ladder and play-probability calibration all update from today's results.
- Pending (see `miss_analysis_2026-11-11.md`): refit Elo's home advantage (80 to about 45), stretch win probabilities, blend with Elo, correct the points projection bias.
