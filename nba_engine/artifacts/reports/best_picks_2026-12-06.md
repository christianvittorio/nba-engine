# Best over/under picks and parlays with sportsbook lines (injury-adjusted projections, run 2026-12-05T17:48:55Z UTC)

Lines and prices are the DraftKings prop lines on the board before tip-off (from ESPN's feed, no key). **Backtest verdict: the model has earned no weight against the book on any stat** (see props_backtest.md): its disagreements with DraftKings have not beaten the book on finished games, so picks are shrunk to the book and no leg shows value. Treat the lists below as the book's own most likely outcomes, which still lose to the vig.  For each prop the model's probability for each side is compared with the book: EV is the expected profit per 1 staked at the book's price, using the model's probability (corrected by the calibration bias measured so far). Only legs with EV above 0, a model probability between 52% and 75%, and a model projection within 35% of the line are kept. **The model has not been proven to beat the market** (the market's closing line beat it on team margins), so a positive EV here is the model disagreeing with the book, not a guaranteed edge. Every pick is logged and graded against results in `picks_grade.md`. Parlay probability multiplies the legs (players treated as independent; legs in one game are usually positively linked), and parlay odds multiply the legs' decimal prices.

## Best parlay across the whole slate (4 legs, one per game)

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Neemias Queta (BOS) UNDER 1.5 Blocks | -234 (DraftKings via ESPN) | 1.2 | 66% | 66% | -0.06 |
| Donovan Clingan (POR) OVER 0.5 3-pointers made | -220 (DraftKings via ESPN) | 1.2 | 65% | 65% | -0.06 |

**Combined probability 42.4%; parlay pays 2.1x; expected profit per 1 staked -0.12.**

Safest 3-leg slate parlay: Neemias Queta (BOS) UNDER 1.5 Blocks (66%); Donovan Clingan (POR) OVER 0.5 3-pointers made (65%). Combined probability 42.4%; parlay pays 2.1x; expected profit per 1 staked -0.12.

## Our model's own picks (unshrunk model probabilities)

These use the simulator's probabilities as they are, not pulled toward the book, and rank legs by the model's expected profit at DraftKings' price. **The backtest says the model has not beaten the book, so treat this as the model's opinion, not a proven edge.** Every pick is logged and graded in `picks_grade.md`, so the track record builds up.

**Best 2-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Scoot Henderson (POR) OVER 2.5 Assists | +134 (DraftKings via ESPN) | 3.3 | 63% | 40% | +0.48 |
| Isaiah Joe (DET) UNDER 2.5 Assists | +102 (DraftKings via ESPN) | 2.2 | 61% | 46% | +0.24 |

Combined probability 38.7%; parlay pays 4.7x; expected profit per 1 staked +0.83.

Top single picks by model edge:

- Scoot Henderson (POR) OVER 2.5 Assists: model 63% vs book 40%, EV +0.48 at +134 (projection 3.3)
- Isaiah Joe (DET) UNDER 2.5 Assists: model 61% vs book 46%, EV +0.24 at +102 (projection 2.2)
- Jayson Tatum (BOS) UNDER 25.5 Points: model 61% vs book 48%, EV +0.20 at -104 (projection 23.3)
- Jayson Tatum (BOS) UNDER 6.5 Assists: model 65% vs book 52%, EV +0.19 at -123 (projection 5.5)
- Jayson Tatum (BOS) UNDER 2.5 3-pointers made: model 54% vs book 44%, EV +0.16 at +115 (projection 2.5)
- Kris Murray (MEM) UNDER 4.5 Rebounds: model 67% vs book 54%, EV +0.15 at -139 (projection 3.5)
- Cedric Coward (MEM) UNDER 3.5 Assists: model 62% vs book 50%, EV +0.15 at -115 (projection 3.1)
- Sidy Cissoko (POR) OVER 7.5 Points: model 58% vs book 48%, EV +0.15 at -104 (projection 9.2)
- Paul George (BOS) UNDER 2.5 3-pointers made: model 55% vs book 45%, EV +0.13 at +107 (projection 2.1)
- Sam Hauser (BOS) UNDER 1.5 3-pointers made: model 52% vs book 44%, EV +0.12 at +115 (projection 1.6)
- Paul George (BOS) UNDER 17.5 Points: model 58% vs book 49%, EV +0.12 at -108 (projection 14.6)
- Cam Spencer (MEM) OVER 4.5 Assists: model 67% vs book 56%, EV +0.11 at -149 (projection 5.9)

## BOS at DET (game 401909452)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Neemias Queta (BOS) UNDER 1.5 Blocks | -234 (DraftKings via ESPN) | 1.2 | 66% | 66% | -0.06 |
| Ausar Thompson (DET) OVER 0.5 Blocks | -228 (DraftKings via ESPN) | 1.1 | 65% | 65% | -0.06 |
| Isaiah Joe (DET) OVER 0.5 Steals | -223 (DraftKings via ESPN) | 1.1 | 65% | 65% | -0.06 |

Combined probability 27.7%; parlay pays 3.0x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Neemias Queta (BOS) UNDER 1.5 Blocks: 66%, EV -0.06 at -234
- Ausar Thompson (DET) OVER 0.5 Blocks: 65%, EV -0.06 at -228
- Isaiah Joe (DET) OVER 0.5 Steals: 65%, EV -0.06 at -223
- John Collins (DET) UNDER 1.5 3-pointers made: 64%, EV -0.06 at -211
- Jayson Tatum (BOS) OVER 0.5 Steals: 63%, EV -0.06 at -204
- Derrick White (BOS) OVER 1.5 3-pointers made: 59%, EV -0.06 at -171
- Derrick White (BOS) OVER 2.5 Rebounds: 59%, EV -0.06 at -166
- Payton Pritchard (BOS) UNDER 2.5 3-pointers made: 58%, EV -0.06 at -164

## MEM at POR (game 401909453)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Donovan Clingan (POR) OVER 0.5 3-pointers made | -220 (DraftKings via ESPN) | 1.2 | 65% | 65% | -0.06 |
| Cedric Coward (MEM) UNDER 2.5 3-pointers made | -195 (DraftKings via ESPN) | 2.0 | 62% | 62% | -0.06 |
| Scoot Henderson (POR) UNDER 2.5 Assists | -177 (DraftKings via ESPN) | 3.3 | 60% | 60% | -0.06 |

Combined probability 24.0%; parlay pays 3.4x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Donovan Clingan (POR) OVER 0.5 3-pointers made: 65%, EV -0.06 at -220
- Cedric Coward (MEM) UNDER 2.5 3-pointers made: 62%, EV -0.06 at -195
- Donovan Clingan (POR) UNDER 2.5 Blocks: 60%, EV -0.07 at -181
- Scoot Henderson (POR) UNDER 2.5 Assists: 60%, EV -0.06 at -177
- Jrue Holiday (POR) UNDER 2.5 3-pointers made: 59%, EV -0.06 at -171
- Jaylen Wells (MEM) UNDER 3.5 Rebounds: 59%, EV -0.06 at -171
- Sidy Cissoko (POR) UNDER 1.5 3-pointers made: 59%, EV -0.06 at -169
- Deni Avdija (POR) OVER 1.5 3-pointers made: 58%, EV -0.06 at -162
