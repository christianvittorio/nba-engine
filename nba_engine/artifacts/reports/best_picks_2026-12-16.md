# Best over/under leans and parlays (injury-adjusted projections, run 2026-12-15T06:13:03Z UTC)

**Read this first.** I do not have sportsbook prop lines, so the line used for each leg is a stand-in: the player's last-10-game average rounded to the nearest half. Books price off recent form too, so a lean means the model, with the injuries and the opponent, disagrees with recent form. It does not mean there is a +EV bet: the real line and price may differ, and the model is not proven to beat the market (the market's closing line beat it on team margins). Check real lines with `python scripts/prop_price.py "<player>" <stat> <line>`. Probabilities are shifted by the calibration bias measured so far (the ladders ran high on overs). A parlay's probability multiplies its legs, treating players as independent; real legs in one game are usually positively linked, so treat it as approximate. Legs are skipped when the model and recent form differ by more than 30% (more likely a model miss), when the model is more than 75% sure, and for 0.5 steal/block lines. Legs void if the player does not play; only players with P(play) of at least 0.85 and 18+ projected minutes are used.

No qualifying legs: no prop lines were available for these games yet (the lines are fetched before tip-off).

## Best parlay across the whole slate (4 legs, one per game)

| Leg | Model proj | Recent avg | Win prob |
|---|---|---|---|

**Combined probability 100.0% (fair odds about 1.0 to 1; a book's payout must beat that for it to be worth anything).**

Safest 3-leg slate parlay: . Combined probability 100.0% (fair odds about 1.0 to 1; a book's payout must beat that for it to be worth anything).
