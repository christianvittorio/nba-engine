- **Us versus the book (all 252 games with a line):** margin miss 11.1 vs 10.6; total miss 15.3 vs 14.4. The book is closer on totals, so our totals should be pulled toward the line. The book is closer on margins.
- **Live scoreboard (log-loss, lower is better, 155 finished games with every version):** blend_v2 0.663, elo_v2 0.664, sim_mc 0.666, final_v2 0.671, sim_mc_all 0.671. Small sample, so treat gaps under about 0.03 as noise.
- **Margin bias:** +0.0 ± 0.9 over 254 games, so there is no bias to correct.
- **Total bias:** +2.1 ± 1.2 over 254 games, so there is no bias to correct.
- **How much of today was luck:** 50% of today's games missed by 15+ points (season 29%); pure noise at our error size predicts about 29%. Today was noisier than normal, so do not over-read it.
- **Teams that surprised us:** CHI fell short of our projection by 33; BKN beat our projection by 33; IND beat our projection by 31. Elo and the team profiles absorb these results automatically tomorrow; a single result moves a rating only a few points.
- **Player projections (projection minus actual, per player-game):** pts +1.07 today, +0.66 season; reb +0.18 today, +0.09 season; ast +0.41 today, +0.11 season; tpm +0.16 today, +0.05 season; stl +0.04 today, +0.04 season; blk +0.09 today, +0.01 season; tov +0.07 today, +0.04 season.
- **Availability:** 0 expected players sat and 9 unexpected players played today. Each miss feeds the play-probability calibration automatically.

**What changes next:**

- Use the market-centred total (`sim_mc_mkt`) for total bets; our own total has been less accurate than the line.
- Our pts projections are too high by 0.66 per player-game (7 standard errors over 4362 player-games): shift the pts ladders by that amount before pricing over/unders. (Ladder calibration covers part of this automatically; the rest is a pending change.)
- Already automatic: Elo ratings, team style profiles, player rates, the scoring-level correction, and the ladder and play-probability calibration all update from today's results.
- Pending (see `miss_analysis_2026-11-11.md`): refit Elo's home advantage (80 to about 45), stretch win probabilities, blend with Elo, correct the points projection bias.
