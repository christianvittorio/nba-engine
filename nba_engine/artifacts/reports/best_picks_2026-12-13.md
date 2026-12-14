# Best over/under picks and parlays with sportsbook lines (injury-adjusted projections, run 2026-12-14T00:36:26Z UTC)

Lines and prices are the DraftKings prop lines on the board before tip-off (from ESPN's feed, no key). **Backtest verdict: the model has earned no weight against the book on any stat** (see props_backtest.md): its disagreements with DraftKings have not beaten the book on finished games, so picks are shrunk to the book and no leg shows value. Treat the lists below as the book's own most likely outcomes, which still lose to the vig.  For each prop the model's probability for each side is compared with the book: EV is the expected profit per 1 staked at the book's price, using the model's probability (corrected by the calibration bias measured so far). Only legs with EV above 0, a model probability between 52% and 75%, and a model projection within 35% of the line are kept. **The model has not been proven to beat the market** (the market's closing line beat it on team margins), so a positive EV here is the model disagreeing with the book, not a guaranteed edge. Every pick is logged and graded against results in `picks_grade.md`. Parlay probability multiplies the legs (players treated as independent; legs in one game are usually positively linked), and parlay odds multiply the legs' decimal prices.

## Best parlay across the whole slate (4 legs, one per game)

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Jeremiah Fears (NOP) UNDER 1.5 Steals | -217 (DraftKings via ESPN) | 1.3 | 64% | 64% | -0.06 |

**Combined probability 64.1%; parlay pays 1.5x; expected profit per 1 staked -0.06.**

Safest 3-leg slate parlay: Jeremiah Fears (NOP) UNDER 1.5 Steals (64%). Combined probability 64.1%; parlay pays 1.5x; expected profit per 1 staked -0.06.

## Our model's own picks (unshrunk model probabilities)

These use the simulator's probabilities as they are, not pulled toward the book, and rank legs by the model's expected profit at DraftKings' price. **The backtest says the model has not beaten the book, so treat this as the model's opinion, not a proven edge.** Every pick is logged and graded in `picks_grade.md`, so the track record builds up.

Top single picks by model edge:

- Precious Achiuwa (SAC) UNDER 6.5 Rebounds: model 64% vs book 48%, EV +0.24 at -107 (projection 5.4)
- Precious Achiuwa (SAC) UNDER 10.5 Points: model 61% vs book 48%, EV +0.19 at -104 (projection 9.7)
- Zion Williamson (NOP) UNDER 23.5 Points: model 63% vs book 50%, EV +0.18 at -113 (projection 18.7)
- Saddiq Bey (NOP) OVER 12.5 Points: model 62% vs book 50%, EV +0.17 at -111 (projection 15.1)
- Darius Acuff Jr. (SAC) OVER 3.5 Rebounds: model 59% vs book 47%, EV +0.16 at -102 (projection 4.0)
- Michael Porter Jr. (NOP) OVER 6.5 Rebounds: model 59% vs book 48%, EV +0.16 at -104 (projection 6.2)
- De'Andre Hunter (SAC) OVER 15.5 Points: model 60% vs book 49%, EV +0.15 at -107 (projection 17.9)
- Saddiq Bey (NOP) OVER 3.5 Rebounds: model 69% vs book 56%, EV +0.14 at -150 (projection 4.7)
- Derik Queen (NOP) UNDER 10.5 Points: model 59% vs book 50%, EV +0.11 at -112 (projection 9.9)
- Zion Williamson (NOP) UNDER 3.5 Assists: model 57% vs book 50%, EV +0.07 at -113 (projection 2.9)
- Jeremiah Fears (NOP) UNDER 5.5 Assists: model 66% vs book 58%, EV +0.07 at -160 (projection 4.6)
- Darius Acuff Jr. (SAC) OVER 25.5 Points: model 57% vs book 50%, EV +0.06 at -115 (projection 27.4)

## NOP at SAC (game 401910103)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Jeremiah Fears (NOP) UNDER 1.5 Steals | -217 (DraftKings via ESPN) | 1.3 | 64% | 64% | -0.06 |
| Michael Porter Jr. (NOP) UNDER 2.5 Assists | -182 (DraftKings via ESPN) | 2.1 | 60% | 60% | -0.06 |
| Darius Acuff Jr. (SAC) UNDER 3.5 3-pointers made | -168 (DraftKings via ESPN) | 3.2 | 59% | 59% | -0.06 |

Combined probability 22.8%; parlay pays 3.6x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Jeremiah Fears (NOP) UNDER 1.5 Steals: 64%, EV -0.06 at -217
- Jeremiah Fears (NOP) UNDER 1.5 3-pointers made: 62%, EV -0.06 at -193
- Michael Porter Jr. (NOP) UNDER 2.5 Assists: 60%, EV -0.06 at -182
- Michael Porter Jr. (NOP) UNDER 3.5 3-pointers made: 59%, EV -0.06 at -171
- Darius Acuff Jr. (SAC) UNDER 3.5 3-pointers made: 59%, EV -0.06 at -168
- De'Andre Hunter (SAC) OVER 1.5 3-pointers made: 58%, EV -0.06 at -166
- Jeremiah Fears (NOP) UNDER 5.5 Assists: 58%, EV -0.06 at -160
- Jeremiah Fears (NOP) OVER 3.5 Rebounds: 58%, EV -0.06 at -160
