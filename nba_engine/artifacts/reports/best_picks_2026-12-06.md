# Best over/under picks and parlays with sportsbook lines (injury-adjusted projections, run 2026-12-05T22:31:44Z UTC)

Lines and prices are the DraftKings prop lines on the board before tip-off (from ESPN's feed, no key). **Backtest verdict: the model has earned no weight against the book on any stat** (see props_backtest.md): its disagreements with DraftKings have not beaten the book on finished games, so picks are shrunk to the book and no leg shows value. Treat the lists below as the book's own most likely outcomes, which still lose to the vig.  For each prop the model's probability for each side is compared with the book: EV is the expected profit per 1 staked at the book's price, using the model's probability (corrected by the calibration bias measured so far). Only legs with EV above 0, a model probability between 52% and 75%, and a model projection within 35% of the line are kept. **The model has not been proven to beat the market** (the market's closing line beat it on team margins), so a positive EV here is the model disagreeing with the book, not a guaranteed edge. Every pick is logged and graded against results in `picks_grade.md`. Parlay probability multiplies the legs (players treated as independent; legs in one game are usually positively linked), and parlay odds multiply the legs' decimal prices.

## Best parlay across the whole slate (4 legs, one per game)

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Paul George (BOS) UNDER 0.5 Blocks | -227 (DraftKings via ESPN) | 0.4 | 65% | 65% | -0.06 |
| Donovan Clingan (POR) OVER 0.5 3-pointers made | -200 (DraftKings via ESPN) | 1.3 | 62% | 62% | -0.06 |

**Combined probability 40.7%; parlay pays 2.2x; expected profit per 1 staked -0.12.**

Safest 3-leg slate parlay: Paul George (BOS) UNDER 0.5 Blocks (65%); Donovan Clingan (POR) OVER 0.5 3-pointers made (62%). Combined probability 40.7%; parlay pays 2.2x; expected profit per 1 staked -0.12.

## Our model's own picks (unshrunk model probabilities)

These use the simulator's probabilities as they are, not pulled toward the book, and rank legs by the model's expected profit at DraftKings' price. **The backtest says the model has not beaten the book, so treat this as the model's opinion, not a proven edge.** Every pick is logged and graded in `picks_grade.md`, so the track record builds up.

**Best 2-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Jayson Tatum (BOS) UNDER 6.5 Assists | -104 (DraftKings via ESPN) | 5.5 | 65% | 48% | +0.28 |
| Toumani Camara (POR) OVER 12.5 Points | -121 (DraftKings via ESPN) | 15.8 | 64% | 52% | +0.17 |

Combined probability 41.9%; parlay pays 3.6x; expected profit per 1 staked +0.50.

Top single picks by model edge:

- Jayson Tatum (BOS) UNDER 6.5 Assists: model 65% vs book 48%, EV +0.28 at -104 (projection 5.5)
- Isaiah Joe (DET) UNDER 2.5 Assists: model 62% vs book 47%, EV +0.23 at -101 (projection 2.2)
- Toumani Camara (POR) OVER 12.5 Points: model 64% vs book 52%, EV +0.17 at -121 (projection 15.8)
- Kris Murray (MEM) UNDER 4.5 Rebounds: model 67% vs book 54%, EV +0.16 at -136 (projection 3.5)
- Cedric Coward (MEM) UNDER 3.5 Assists: model 62% vs book 50%, EV +0.15 at -115 (projection 3.1)
- Sidy Cissoko (POR) OVER 8.5 Points: model 56% vs book 46%, EV +0.15 at +104 (projection 9.9)
- Jayson Tatum (BOS) UNDER 25.5 Points: model 61% vs book 50%, EV +0.14 at -115 (projection 23.3)
- Donovan Clingan (POR) OVER 13.5 Points: model 57% vs book 47%, EV +0.14 at +100 (projection 15.3)
- Deni Avdija (POR) OVER 6.5 Assists: model 56% vs book 46%, EV +0.14 at +102 (projection 7.0)
- Sam Hauser (BOS) UNDER 1.5 3-pointers made: model 52% vs book 43%, EV +0.13 at +116 (projection 1.6)
- Paul George (BOS) UNDER 17.5 Points: model 58% vs book 49%, EV +0.12 at -107 (projection 14.6)
- Ausar Thompson (DET) OVER 9.5 Points: model 64% vs book 54%, EV +0.12 at -134 (projection 12.0)

## BOS at DET (game 401909452)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Paul George (BOS) UNDER 0.5 Blocks | -227 (DraftKings via ESPN) | 0.4 | 65% | 65% | -0.06 |
| Jayson Tatum (BOS) OVER 0.5 Steals | -222 (DraftKings via ESPN) | 1.0 | 65% | 65% | -0.06 |
| Neemias Queta (BOS) UNDER 1.5 Blocks | -215 (DraftKings via ESPN) | 1.2 | 64% | 64% | -0.06 |

Combined probability 26.9%; parlay pays 3.1x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Paul George (BOS) UNDER 0.5 Blocks: 65%, EV -0.06 at -227
- Jayson Tatum (BOS) OVER 0.5 Steals: 65%, EV -0.06 at -222
- Neemias Queta (BOS) UNDER 1.5 Blocks: 64%, EV -0.06 at -215
- Ausar Thompson (DET) OVER 0.5 Blocks: 63%, EV -0.06 at -210
- Isaiah Joe (DET) OVER 0.5 Steals: 62%, EV -0.06 at -200
- John Collins (DET) UNDER 1.5 3-pointers made: 62%, EV -0.06 at -192
- Derrick White (BOS) OVER 0.5 Steals: 61%, EV -0.06 at -189
- Derrick White (BOS) OVER 2.5 Rebounds: 60%, EV -0.06 at -175

## MEM at POR (game 401909453)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Donovan Clingan (POR) OVER 0.5 3-pointers made | -200 (DraftKings via ESPN) | 1.3 | 62% | 62% | -0.06 |
| Cedric Coward (MEM) UNDER 2.5 3-pointers made | -196 (DraftKings via ESPN) | 2.0 | 62% | 62% | -0.06 |
| Scoot Henderson (POR) UNDER 3.5 Assists | -175 (DraftKings via ESPN) | 3.6 | 60% | 60% | -0.06 |

Combined probability 23.2%; parlay pays 3.6x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Donovan Clingan (POR) OVER 0.5 3-pointers made: 62%, EV -0.06 at -200
- Cedric Coward (MEM) UNDER 2.5 3-pointers made: 62%, EV -0.06 at -196
- Donovan Clingan (POR) OVER 1.5 Blocks: 61%, EV -0.06 at -186
- Scoot Henderson (POR) UNDER 3.5 Assists: 60%, EV -0.06 at -175
- Sidy Cissoko (POR) OVER 1.5 Assists: 59%, EV -0.06 at -170
- Sidy Cissoko (POR) UNDER 1.5 3-pointers made: 59%, EV -0.06 at -170
- Cam Spencer (MEM) UNDER 3.5 Rebounds: 59%, EV -0.06 at -167
- Jaylen Wells (MEM) UNDER 3.5 Rebounds: 58%, EV -0.06 at -163
