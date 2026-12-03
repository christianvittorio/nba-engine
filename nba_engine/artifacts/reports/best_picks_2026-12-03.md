# Best over/under picks and parlays with sportsbook lines (injury-adjusted projections, run 2026-12-03T16:16:57Z UTC)

Lines and prices are the DraftKings prop lines on the board before tip-off (from ESPN's feed, no key). **Backtest verdict: the model has earned no weight against the book on any stat** (see props_backtest.md): its disagreements with DraftKings have not beaten the book on finished games, so picks are shrunk to the book and no leg shows value. Treat the lists below as the book's own most likely outcomes, which still lose to the vig.  For each prop the model's probability for each side is compared with the book: EV is the expected profit per 1 staked at the book's price, using the model's probability (corrected by the calibration bias measured so far). Only legs with EV above 0, a model probability between 52% and 75%, and a model projection within 35% of the line are kept. **The model has not been proven to beat the market** (the market's closing line beat it on team margins), so a positive EV here is the model disagreeing with the book, not a guaranteed edge. Every pick is logged and graded against results in `picks_grade.md`. Parlay probability multiplies the legs (players treated as independent; legs in one game are usually positively linked), and parlay odds multiply the legs' decimal prices.

## Best parlay across the whole slate (4 legs, one per game)

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Peyton Watson (CLE) UNDER 1.5 Blocks | -235 (DraftKings via ESPN) | 1.4 | 66% | 66% | -0.06 |
| Anthony Davis (WAS) OVER 0.5 Steals | -234 (DraftKings via ESPN) | 0.9 | 66% | 66% | -0.06 |
| Darryn Peterson (UTA) UNDER 1.5 Steals | -230 (DraftKings via ESPN) | 1.4 | 65% | 65% | -0.06 |

**Combined probability 28.2%; parlay pays 2.9x; expected profit per 1 staked -0.18.**

Safest 3-leg slate parlay: Peyton Watson (CLE) UNDER 1.5 Blocks (66%); Anthony Davis (WAS) OVER 0.5 Steals (66%); Darryn Peterson (UTA) UNDER 1.5 Steals (65%). Combined probability 28.2%; parlay pays 2.9x; expected profit per 1 staked -0.18.

## Our model's own picks (unshrunk model probabilities)

These use the simulator's probabilities as they are, not pulled toward the book, and rank legs by the model's expected profit at DraftKings' price. **The backtest says the model has not beaten the book, so treat this as the model's opinion, not a proven edge.** Every pick is logged and graded in `picks_grade.md`, so the track record builds up.

**Best 2-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Jrue Holiday (POR) OVER 4.5 Assists | +107 (DraftKings via ESPN) | 5.6 | 64% | 45% | +0.32 |
| Donovan Mitchell (CLE) UNDER 28.5 Points | -117 (DraftKings via ESPN) | 24.6 | 69% | 51% | +0.27 |

Combined probability 44.0%; parlay pays 3.8x; expected profit per 1 staked +0.69.

**Best 3-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Jrue Holiday (POR) OVER 4.5 Assists | +107 (DraftKings via ESPN) | 5.6 | 64% | 45% | +0.32 |
| Donovan Mitchell (CLE) UNDER 28.5 Points | -117 (DraftKings via ESPN) | 24.6 | 69% | 51% | +0.27 |
| Bilal Coulibaly (WAS) OVER 3.5 Rebounds | +110 (DraftKings via ESPN) | 4.0 | 58% | 45% | +0.22 |

Combined probability 25.5%; parlay pays 8.1x; expected profit per 1 staked +1.06.

Top single picks by model edge:

- Jrue Holiday (POR) OVER 4.5 Assists: model 64% vs book 45%, EV +0.32 at +107 (projection 5.6)
- Scoot Henderson (POR) OVER 2.5 Assists: model 61% vs book 44%, EV +0.32 at +115 (projection 3.2)
- Donovan Mitchell (CLE) UNDER 28.5 Points: model 69% vs book 51%, EV +0.27 at -117 (projection 24.6)
- Bilal Coulibaly (WAS) OVER 3.5 Rebounds: model 58% vs book 45%, EV +0.22 at +110 (projection 4.0)
- Toumani Camara (POR) OVER 11.5 Points: model 63% vs book 50%, EV +0.21 at -111 (projection 14.4)
- Donovan Clingan (POR) OVER 2.5 Assists: model 52% vs book 41%, EV +0.18 at +126 (projection 2.8)
- Deni Avdija (POR) OVER 5.5 Assists: model 60% vs book 48%, EV +0.18 at -104 (projection 6.3)
- Jalen Smith (CHI) UNDER 15.5 Points: model 60% vs book 48%, EV +0.17 at -103 (projection 12.4)
- Buddy Hield (CHI) UNDER 13.5 Points: model 65% vs book 52%, EV +0.16 at -126 (projection 11.7)
- Donovan Clingan (POR) OVER 11.5 Points: model 63% vs book 52%, EV +0.16 at -121 (projection 14.2)
- Keyonte George (UTA) OVER 5.5 Assists: model 55% vs book 45%, EV +0.14 at +107 (projection 6.0)
- Buddy Hield (CHI) UNDER 2.5 3-pointers made: model 54% vs book 44%, EV +0.14 at +112 (projection 2.5)

## WAS at MIA (game 401910086)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Anthony Davis (WAS) OVER 0.5 Steals | -234 (DraftKings via ESPN) | 0.9 | 66% | 66% | -0.06 |
| Bam Adebayo (MIA) UNDER 1.5 3-pointers made | -230 (DraftKings via ESPN) | 1.4 | 65% | 65% | -0.06 |
| Tre Johnson (WAS) UNDER 1.5 3-pointers made | -227 (DraftKings via ESPN) | 1.0 | 65% | 65% | -0.06 |

Combined probability 28.1%; parlay pays 3.0x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Anthony Davis (WAS) OVER 0.5 Steals: 66%, EV -0.06 at -234
- Bam Adebayo (MIA) UNDER 1.5 3-pointers made: 65%, EV -0.06 at -230
- Tre Johnson (WAS) UNDER 1.5 3-pointers made: 65%, EV -0.06 at -227
- Anthony Davis (WAS) UNDER 1.5 Blocks: 65%, EV -0.06 at -221
- Andrew Wiggins (MIA) UNDER 1.5 3-pointers made: 63%, EV -0.06 at -208
- Pelle Larsson (MIA) UNDER 1.5 3-pointers made: 63%, EV -0.06 at -201
- Trae Young (WAS) UNDER 2.5 Rebounds: 61%, EV -0.06 at -184
- Klay Thompson (MIA) UNDER 2.5 Rebounds: 60%, EV -0.06 at -182

## CLE at CHI (game 401910087)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Peyton Watson (CLE) UNDER 1.5 Blocks | -235 (DraftKings via ESPN) | 1.4 | 66% | 66% | -0.06 |
| Patrick Williams (CHI) OVER 0.5 3-pointers made | -228 (DraftKings via ESPN) | 1.1 | 65% | 65% | -0.06 |
| Isaac Okoro (CHI) UNDER 1.5 3-pointers made | -199 (DraftKings via ESPN) | 1.3 | 62% | 62% | -0.06 |

Combined probability 26.8%; parlay pays 3.1x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Peyton Watson (CLE) UNDER 1.5 Blocks: 66%, EV -0.06 at -235
- Patrick Williams (CHI) OVER 0.5 3-pointers made: 65%, EV -0.06 at -228
- Isaac Okoro (CHI) UNDER 1.5 3-pointers made: 62%, EV -0.06 at -199
- Jarrett Allen (CLE) UNDER 2.5 Assists: 62%, EV -0.06 at -193
- Jalen Smith (CHI) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -188
- Jalen Smith (CHI) UNDER 2.5 Assists: 61%, EV -0.06 at -184
- Jarrett Allen (CLE) UNDER 1.5 Blocks: 60%, EV -0.06 at -182
- Peyton Watson (CLE) UNDER 2.5 Assists: 60%, EV -0.06 at -180

## UTA at POR (game 401910089)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Darryn Peterson (UTA) UNDER 1.5 Steals | -230 (DraftKings via ESPN) | 1.4 | 65% | 65% | -0.06 |
| Jrue Holiday (POR) UNDER 1.5 Steals | -209 (DraftKings via ESPN) | 1.3 | 63% | 63% | -0.06 |
| Donovan Clingan (POR) OVER 1.5 Blocks | -189 (DraftKings via ESPN) | 2.4 | 61% | 61% | -0.06 |

Combined probability 25.3%; parlay pays 3.2x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Darryn Peterson (UTA) UNDER 1.5 Steals: 65%, EV -0.06 at -230
- Jrue Holiday (POR) UNDER 1.5 Steals: 63%, EV -0.06 at -209
- Donovan Clingan (POR) OVER 1.5 Blocks: 61%, EV -0.06 at -189
- Darryn Peterson (UTA) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -186
- Sidy Cissoko (POR) UNDER 1.5 3-pointers made: 61%, EV -0.06 at -182
- Donovan Clingan (POR) UNDER 2.5 Assists: 59%, EV -0.06 at -166
- Brice Sensabaugh (UTA) UNDER 2.5 3-pointers made: 58%, EV -0.06 at -164
- Jrue Holiday (POR) UNDER 2.5 3-pointers made: 58%, EV -0.06 at -163
