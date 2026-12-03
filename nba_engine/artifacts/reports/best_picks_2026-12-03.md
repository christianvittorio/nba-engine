# Best over/under picks and parlays with sportsbook lines (injury-adjusted projections, run 2026-12-03T21:23:30Z UTC)

Lines and prices are the DraftKings prop lines on the board before tip-off (from ESPN's feed, no key). **Backtest verdict: the model has earned no weight against the book on any stat** (see props_backtest.md): its disagreements with DraftKings have not beaten the book on finished games, so picks are shrunk to the book and no leg shows value. Treat the lists below as the book's own most likely outcomes, which still lose to the vig.  For each prop the model's probability for each side is compared with the book: EV is the expected profit per 1 staked at the book's price, using the model's probability (corrected by the calibration bias measured so far). Only legs with EV above 0, a model probability between 52% and 75%, and a model projection within 35% of the line are kept. **The model has not been proven to beat the market** (the market's closing line beat it on team margins), so a positive EV here is the model disagreeing with the book, not a guaranteed edge. Every pick is logged and graded against results in `picks_grade.md`. Parlay probability multiplies the legs (players treated as independent; legs in one game are usually positively linked), and parlay odds multiply the legs' decimal prices.

## Best parlay across the whole slate (4 legs, one per game)

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Anthony Davis (WAS) UNDER 1.5 Steals | -245 (DraftKings via ESPN) | 0.9 | 67% | 67% | -0.06 |
| Jarrett Allen (CLE) OVER 0.5 Blocks | -242 (DraftKings via ESPN) | 1.1 | 66% | 66% | -0.06 |
| Darryn Peterson (UTA) UNDER 1.5 Steals | -230 (DraftKings via ESPN) | 1.4 | 65% | 65% | -0.06 |

**Combined probability 28.9%; parlay pays 2.9x; expected profit per 1 staked -0.18.**

Safest 3-leg slate parlay: Anthony Davis (WAS) UNDER 1.5 Steals (67%); Jarrett Allen (CLE) OVER 0.5 Blocks (66%); Darryn Peterson (UTA) UNDER 1.5 Steals (65%). Combined probability 28.9%; parlay pays 2.9x; expected profit per 1 staked -0.18.

## Our model's own picks (unshrunk model probabilities)

These use the simulator's probabilities as they are, not pulled toward the book, and rank legs by the model's expected profit at DraftKings' price. **The backtest says the model has not beaten the book, so treat this as the model's opinion, not a proven edge.** Every pick is logged and graded in `picks_grade.md`, so the track record builds up.

**Best 2-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Jrue Holiday (POR) OVER 4.5 Assists | +110 (DraftKings via ESPN) | 5.6 | 65% | 45% | +0.36 |
| Donovan Mitchell (CLE) UNDER 28.5 Points | -122 (DraftKings via ESPN) | 24.6 | 69% | 52% | +0.25 |

Combined probability 44.5%; parlay pays 3.8x; expected profit per 1 staked +0.70.

**Best 3-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Jrue Holiday (POR) OVER 4.5 Assists | +110 (DraftKings via ESPN) | 5.6 | 65% | 45% | +0.36 |
| Donovan Mitchell (CLE) UNDER 28.5 Points | -122 (DraftKings via ESPN) | 24.6 | 69% | 52% | +0.25 |
| Bilal Coulibaly (WAS) OVER 3.5 Rebounds | +111 (DraftKings via ESPN) | 4.0 | 58% | 44% | +0.23 |

Combined probability 25.9%; parlay pays 8.1x; expected profit per 1 staked +1.09.

Top single picks by model edge:

- Jrue Holiday (POR) OVER 4.5 Assists: model 65% vs book 45%, EV +0.36 at +110 (projection 5.6)
- Scoot Henderson (POR) OVER 2.5 Assists: model 62% vs book 44%, EV +0.31 at +113 (projection 3.2)
- Josh Okogie (UTA) UNDER 2.5 Rebounds: model 59% vs book 43%, EV +0.28 at +116 (projection 2.2)
- Scoot Henderson (POR) OVER 2.5 Rebounds: model 60% vs book 44%, EV +0.28 at +112 (projection 3.1)
- Donovan Mitchell (CLE) UNDER 28.5 Points: model 69% vs book 52%, EV +0.25 at -122 (projection 24.6)
- Toumani Camara (POR) OVER 11.5 Points: model 64% vs book 49%, EV +0.23 at -110 (projection 14.5)
- Bilal Coulibaly (WAS) OVER 3.5 Rebounds: model 58% vs book 44%, EV +0.23 at +111 (projection 4.0)
- Buddy Hield (CHI) UNDER 13.5 Points: model 65% vs book 52%, EV +0.17 at -125 (projection 11.7)
- Davion Mitchell (MIA) OVER 2.5 Rebounds: model 59% vs book 47%, EV +0.16 at -103 (projection 3.0)
- Jrue Holiday (POR) OVER 13.5 Points: model 65% vs book 53%, EV +0.15 at -127 (projection 16.7)
- Jalen Smith (CHI) UNDER 15.5 Points: model 60% vs book 49%, EV +0.14 at -109 (projection 12.4)
- Keyonte George (UTA) OVER 5.5 Assists: model 55% vs book 45%, EV +0.14 at +108 (projection 6.0)

## WAS at MIA (game 401910086)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Anthony Davis (WAS) UNDER 1.5 Steals | -245 (DraftKings via ESPN) | 0.9 | 67% | 67% | -0.06 |
| Andrew Wiggins (MIA) UNDER 1.5 3-pointers made | -225 (DraftKings via ESPN) | 1.3 | 65% | 65% | -0.06 |
| Tre Johnson (WAS) UNDER 1.5 3-pointers made | -220 (DraftKings via ESPN) | 1.0 | 65% | 65% | -0.06 |

Combined probability 28.0%; parlay pays 3.0x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Anthony Davis (WAS) UNDER 1.5 Steals: 67%, EV -0.06 at -245
- Andrew Wiggins (MIA) UNDER 1.5 3-pointers made: 65%, EV -0.06 at -225
- Tre Johnson (WAS) UNDER 1.5 3-pointers made: 65%, EV -0.06 at -220
- Pelle Larsson (MIA) UNDER 1.5 3-pointers made: 64%, EV -0.06 at -210
- Anthony Davis (WAS) UNDER 1.5 Blocks: 63%, EV -0.06 at -209
- Klay Thompson (MIA) UNDER 2.5 Rebounds: 60%, EV -0.06 at -180
- Trae Young (WAS) UNDER 2.5 Rebounds: 60%, EV -0.06 at -178
- Trae Young (WAS) UNDER 2.5 3-pointers made: 60%, EV -0.06 at -178

## CLE at CHI (game 401910087)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Jarrett Allen (CLE) OVER 0.5 Blocks | -242 (DraftKings via ESPN) | 1.1 | 66% | 66% | -0.06 |
| Peyton Watson (CLE) OVER 0.5 Blocks | -240 (DraftKings via ESPN) | 1.4 | 66% | 66% | -0.06 |
| Patrick Williams (CHI) UNDER 1.5 3-pointers made | -227 (DraftKings via ESPN) | 1.1 | 65% | 65% | -0.06 |

Combined probability 28.6%; parlay pays 2.9x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Jarrett Allen (CLE) OVER 0.5 Blocks: 66%, EV -0.06 at -242
- Peyton Watson (CLE) OVER 0.5 Blocks: 66%, EV -0.06 at -240
- Patrick Williams (CHI) UNDER 1.5 3-pointers made: 65%, EV -0.06 at -227
- Isaac Okoro (CHI) UNDER 1.5 3-pointers made: 63%, EV -0.06 at -207
- Jarrett Allen (CLE) OVER 1.5 Assists: 62%, EV -0.06 at -194
- Sam Merrill (CLE) OVER 1.5 Assists: 61%, EV -0.06 at -183
- Meleek Thomas (CLE) OVER 1.5 Assists: 59%, EV -0.06 at -170
- Jalen Smith (CHI) UNDER 2.5 Assists: 59%, EV -0.06 at -169

## UTA at POR (game 401910089)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Darryn Peterson (UTA) UNDER 1.5 Steals | -230 (DraftKings via ESPN) | 1.4 | 65% | 65% | -0.06 |
| Jrue Holiday (POR) UNDER 1.5 Steals | -201 (DraftKings via ESPN) | 1.3 | 63% | 63% | -0.06 |
| Sidy Cissoko (POR) UNDER 1.5 3-pointers made | -188 (DraftKings via ESPN) | 1.4 | 61% | 61% | -0.06 |

Combined probability 25.0%; parlay pays 3.3x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Darryn Peterson (UTA) UNDER 1.5 Steals: 65%, EV -0.06 at -230
- Jrue Holiday (POR) UNDER 1.5 Steals: 63%, EV -0.06 at -201
- Sidy Cissoko (POR) UNDER 1.5 3-pointers made: 61%, EV -0.06 at -188
- Darryn Peterson (UTA) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -187
- Jrue Holiday (POR) UNDER 2.5 3-pointers made: 60%, EV -0.06 at -179
- Donovan Clingan (POR) UNDER 2.5 Blocks: 60%, EV -0.06 at -178
- Brice Sensabaugh (UTA) UNDER 2.5 3-pointers made: 58%, EV -0.06 at -166
- Jrue Holiday (POR) OVER 3.5 Rebounds: 57%, EV -0.06 at -155
