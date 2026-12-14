# Best over/under picks and parlays with sportsbook lines (injury-adjusted projections, run 2026-12-14T04:49:26Z UTC)

Lines and prices are the DraftKings prop lines on the board before tip-off (from ESPN's feed, no key). **Backtest verdict: the model has earned no weight against the book on any stat** (see props_backtest.md): its disagreements with DraftKings have not beaten the book on finished games, so picks are shrunk to the book and no leg shows value. Treat the lists below as the book's own most likely outcomes, which still lose to the vig.  For each prop the model's probability for each side is compared with the book: EV is the expected profit per 1 staked at the book's price, using the model's probability (corrected by the calibration bias measured so far). Only legs with EV above 0, a model probability between 52% and 75%, and a model projection within 35% of the line are kept. **The model has not been proven to beat the market** (the market's closing line beat it on team margins), so a positive EV here is the model disagreeing with the book, not a guaranteed edge. Every pick is logged and graded against results in `picks_grade.md`. Parlay probability multiplies the legs (players treated as independent; legs in one game are usually positively linked), and parlay odds multiply the legs' decimal prices.

## Best parlay across the whole slate (4 legs, one per game)

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Zion Williamson (NOP) UNDER 0.5 3-pointers made | -212 (DraftKings via ESPN) | 0.5 | 64% | 64% | -0.06 |

**Combined probability 63.8%; parlay pays 1.5x; expected profit per 1 staked -0.06.**

Safest 3-leg slate parlay: Zion Williamson (NOP) UNDER 0.5 3-pointers made (64%). Combined probability 63.8%; parlay pays 1.5x; expected profit per 1 staked -0.06.

## Our model's own picks (unshrunk model probabilities)

These use the simulator's probabilities as they are, not pulled toward the book, and rank legs by the model's expected profit at DraftKings' price. **The backtest says the model has not beaten the book, so treat this as the model's opinion, not a proven edge.** Every pick is logged and graded in `picks_grade.md`, so the track record builds up.

Top single picks by model edge:

- Maxime Raynaud (SAC) OVER 5.5 Rebounds: model 62% vs book 44%, EV +0.34 at +115 (projection 5.4)
- Zion Williamson (NOP) UNDER 23.5 Points: model 63% vs book 49%, EV +0.22 at -106 (projection 21.3)
- Domantas Sabonis (SAC) UNDER 4.5 Assists: model 61% vs book 47%, EV +0.22 at +100 (projection 4.0)
- Domantas Sabonis (SAC) UNDER 14.5 Points: model 64% vs book 50%, EV +0.21 at -112 (projection 12.9)
- Zion Williamson (NOP) UNDER 3.5 Assists: model 59% vs book 46%, EV +0.21 at +105 (projection 3.2)
- Domantas Sabonis (SAC) UNDER 11.5 Rebounds: model 58% vs book 46%, EV +0.20 at +105 (projection 10.4)
- Jeremiah Fears (NOP) UNDER 5.5 Assists: model 70% vs book 58%, EV +0.13 at -161 (projection 4.3)
- Michael Porter Jr. (NOP) OVER 6.5 Rebounds: model 56% vs book 46%, EV +0.13 at +103 (projection 6.0)
- Derik Queen (NOP) OVER 5.5 Rebounds: model 67% vs book 55%, EV +0.13 at -144 (projection 6.8)
- Darius Acuff Jr. (SAC) OVER 3.5 Rebounds: model 58% vs book 49%, EV +0.12 at -108 (projection 4.0)
- Darius Acuff Jr. (SAC) OVER 25.5 Points: model 56% vs book 48%, EV +0.10 at -105 (projection 27.2)
- Jeremiah Fears (NOP) UNDER 14.5 Points: model 56% vs book 50%, EV +0.06 at -111 (projection 14.1)

## NOP at SAC (game 401910103)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Zion Williamson (NOP) UNDER 0.5 3-pointers made | -212 (DraftKings via ESPN) | 0.5 | 64% | 64% | -0.06 |
| Jeremiah Fears (NOP) UNDER 1.5 Steals | -209 (DraftKings via ESPN) | 1.2 | 63% | 63% | -0.06 |
| De'Andre Hunter (SAC) OVER 1.5 3-pointers made | -180 (DraftKings via ESPN) | 2.2 | 60% | 60% | -0.06 |

Combined probability 24.3%; parlay pays 3.4x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Zion Williamson (NOP) UNDER 0.5 3-pointers made: 64%, EV -0.06 at -212
- Jeremiah Fears (NOP) UNDER 1.5 Steals: 63%, EV -0.06 at -209
- Jeremiah Fears (NOP) UNDER 1.5 3-pointers made: 62%, EV -0.06 at -197
- De'Andre Hunter (SAC) OVER 1.5 3-pointers made: 60%, EV -0.06 at -180
- Michael Porter Jr. (NOP) UNDER 2.5 Assists: 60%, EV -0.06 at -176
- Michael Porter Jr. (NOP) UNDER 3.5 3-pointers made: 60%, EV -0.06 at -176
- De'Andre Hunter (SAC) OVER 1.5 Assists: 59%, EV -0.06 at -170
- Saddiq Bey (NOP) OVER 3.5 Rebounds: 58%, EV -0.06 at -162
