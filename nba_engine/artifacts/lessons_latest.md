- **Us versus the book (all 248 games with a line):** margin miss 11.0 vs 10.6; total miss 15.3 vs 14.4. The book is closer on totals, so our totals should be pulled toward the line. The book is closer on margins.
- **Live scoreboard (log-loss, lower is better, 151 finished games with every version):** blend_v2 0.659, elo_v2 0.659, sim_mc 0.664, final_v2 0.666, sim_mc_all 0.669. Small sample, so treat gaps under about 0.03 as noise.
- **Margin bias:** +0.0 ± 0.9 over 250 games, so there is no bias to correct.
- **Total bias:** +2.2 ± 1.2 over 250 games, so there is no bias to correct.
- **How much of today was luck:** 100% of today's games missed by 15+ points (season 28%); pure noise at our error size predicts about 29%. Today was noisier than normal, so do not over-read it.
- **Teams that surprised us:** POR fell short of our projection by 19; MEM beat our projection by 19; DET fell short of our projection by 16. Elo and the team profiles absorb these results automatically tomorrow; a single result moves a rating only a few points.
- **Player projections (projection minus actual, per player-game):** pts +1.56 today, +0.65 season; reb +0.29 today, +0.09 season; ast +0.36 today, +0.10 season; tpm +0.20 today, +0.04 season; stl +0.20 today, +0.04 season; blk +0.13 today, +0.01 season; tov +0.39 today, +0.04 season.
- **Availability:** 0 expected players sat and 9 unexpected players played today. Each miss feeds the play-probability calibration automatically.

**What changes next:**

- Use the market-centred total (`sim_mc_mkt`) for total bets; our own total has been less accurate than the line.
- Our pts projections are too high by 0.65 per player-game (7 standard errors over 4279 player-games): shift the pts ladders by that amount before pricing over/unders. (Ladder calibration covers part of this automatically; the rest is a pending change.)
- Already automatic: Elo ratings, team style profiles, player rates, the scoring-level correction, and the ladder and play-probability calibration all update from today's results.
- Pending (see `miss_analysis_2026-11-11.md`): refit Elo's home advantage (80 to about 45), stretch win probabilities, blend with Elo, correct the points projection bias.
