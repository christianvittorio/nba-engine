# Best over/under picks and parlays with sportsbook lines (injury-adjusted projections, run 2026-12-03T11:02:19Z UTC)

Lines and prices are the DraftKings prop lines on the board before tip-off (from ESPN's feed, no key). **Backtest verdict: the model has earned no weight against the book on any stat** (see props_backtest.md): its disagreements with DraftKings have not beaten the book on finished games, so picks are shrunk to the book and no leg shows value. Treat the lists below as the book's own most likely outcomes, which still lose to the vig.  For each prop the model's probability for each side is compared with the book: EV is the expected profit per 1 staked at the book's price, using the model's probability (corrected by the calibration bias measured so far). Only legs with EV above 0, a model probability between 52% and 75%, and a model projection within 35% of the line are kept. **The model has not been proven to beat the market** (the market's closing line beat it on team margins), so a positive EV here is the model disagreeing with the book, not a guaranteed edge. Every pick is logged and graded against results in `picks_grade.md`. Parlay probability multiplies the legs (players treated as independent; legs in one game are usually positively linked), and parlay odds multiply the legs' decimal prices.

## Best parlay across the whole slate (4 legs, one per game)

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Peyton Watson (CLE) UNDER 1.5 Blocks | -235 (DraftKings via ESPN) | 1.4 | 66% | 66% | -0.06 |
| Anthony Davis (WAS) OVER 0.5 Steals | -234 (DraftKings via ESPN) | 0.9 | 66% | 66% | -0.06 |
| Darryn Peterson (UTA) UNDER 1.5 Steals | -231 (DraftKings via ESPN) | 1.4 | 65% | 65% | -0.06 |

**Combined probability 28.3%; parlay pays 2.9x; expected profit per 1 staked -0.18.**

Safest 3-leg slate parlay: Peyton Watson (CLE) UNDER 1.5 Blocks (66%); Anthony Davis (WAS) OVER 0.5 Steals (66%); Darryn Peterson (UTA) UNDER 1.5 Steals (65%). Combined probability 28.3%; parlay pays 2.9x; expected profit per 1 staked -0.18.

## Our model's own picks (unshrunk model probabilities)

These use the simulator's probabilities as they are, not pulled toward the book, and rank legs by the model's expected profit at DraftKings' price. **The backtest says the model has not beaten the book, so treat this as the model's opinion, not a proven edge.** Every pick is logged and graded in `picks_grade.md`, so the track record builds up.

**Best 2-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Scoot Henderson (POR) OVER 2.5 Assists | +132 (DraftKings via ESPN) | 3.2 | 61% | 40% | +0.42 |
| Donovan Mitchell (CLE) UNDER 28.5 Points | -117 (DraftKings via ESPN) | 24.6 | 69% | 51% | +0.27 |

Combined probability 42.0%; parlay pays 4.3x; expected profit per 1 staked +0.81.

**Best 3-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Scoot Henderson (POR) OVER 2.5 Assists | +132 (DraftKings via ESPN) | 3.2 | 61% | 40% | +0.42 |
| Donovan Mitchell (CLE) UNDER 28.5 Points | -117 (DraftKings via ESPN) | 24.6 | 69% | 51% | +0.27 |
| Bilal Coulibaly (WAS) OVER 3.5 Rebounds | +115 (DraftKings via ESPN) | 4.0 | 58% | 44% | +0.25 |

Combined probability 24.4%; parlay pays 9.3x; expected profit per 1 staked +1.26.

Top single picks by model edge:

- Scoot Henderson (POR) OVER 2.5 Assists: model 61% vs book 40%, EV +0.42 at +132 (projection 3.2)
- Josh Okogie (UTA) UNDER 5.5 Points: model 69% vs book 48%, EV +0.35 at -103 (projection 4.5)
- Jrue Holiday (POR) OVER 4.5 Assists: model 64% vs book 45%, EV +0.34 at +109 (projection 5.6)
- Donovan Mitchell (CLE) UNDER 28.5 Points: model 69% vs book 51%, EV +0.27 at -117 (projection 24.6)
- Deni Avdija (POR) OVER 5.5 Assists: model 60% vs book 44%, EV +0.27 at +111 (projection 6.3)
- Bilal Coulibaly (WAS) OVER 3.5 Rebounds: model 58% vs book 44%, EV +0.25 at +115 (projection 4.0)
- Donovan Clingan (POR) OVER 2.5 Assists: model 52% vs book 40%, EV +0.23 at +135 (projection 2.8)
- Toumani Camara (POR) OVER 11.5 Points: model 63% vs book 49%, EV +0.23 at -107 (projection 14.4)
- Jalen Smith (CHI) UNDER 15.5 Points: model 60% vs book 48%, EV +0.17 at -103 (projection 12.4)
- Buddy Hield (CHI) UNDER 13.5 Points: model 65% vs book 52%, EV +0.17 at -124 (projection 11.7)
- Anthony Davis (WAS) OVER 9.5 Rebounds: model 62% vs book 51%, EV +0.15 at -120 (projection 9.2)
- Donovan Clingan (POR) OVER 12.5 Points: model 57% vs book 47%, EV +0.15 at +101 (projection 14.2)

## WAS at MIA (game 401910086)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Anthony Davis (WAS) OVER 0.5 Steals | -234 (DraftKings via ESPN) | 0.9 | 66% | 66% | -0.06 |
| Tre Johnson (WAS) UNDER 1.5 3-pointers made | -232 (DraftKings via ESPN) | 1.0 | 66% | 66% | -0.06 |
| Bam Adebayo (MIA) UNDER 1.5 3-pointers made | -231 (DraftKings via ESPN) | 1.4 | 65% | 65% | -0.06 |

Combined probability 28.3%; parlay pays 2.9x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Anthony Davis (WAS) OVER 0.5 Steals: 66%, EV -0.06 at -234
- Tre Johnson (WAS) UNDER 1.5 3-pointers made: 66%, EV -0.06 at -232
- Bam Adebayo (MIA) UNDER 1.5 3-pointers made: 65%, EV -0.06 at -231
- Anthony Davis (WAS) UNDER 1.5 Blocks: 65%, EV -0.06 at -221
- Andrew Wiggins (MIA) UNDER 1.5 3-pointers made: 64%, EV -0.06 at -217
- Pelle Larsson (MIA) UNDER 1.5 3-pointers made: 63%, EV -0.06 at -208
- Trae Young (WAS) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -184
- Klay Thompson (MIA) UNDER 2.5 Rebounds: 60%, EV -0.06 at -180

## CLE at CHI (game 401910087)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Peyton Watson (CLE) UNDER 1.5 Blocks | -235 (DraftKings via ESPN) | 1.4 | 66% | 66% | -0.06 |
| Patrick Williams (CHI) OVER 0.5 3-pointers made | -231 (DraftKings via ESPN) | 1.1 | 66% | 66% | -0.06 |
| Isaac Okoro (CHI) UNDER 1.5 3-pointers made | -192 (DraftKings via ESPN) | 1.3 | 62% | 62% | -0.06 |

Combined probability 26.6%; parlay pays 3.1x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Peyton Watson (CLE) UNDER 1.5 Blocks: 66%, EV -0.06 at -235
- Patrick Williams (CHI) OVER 0.5 3-pointers made: 66%, EV -0.06 at -231
- Isaac Okoro (CHI) UNDER 1.5 3-pointers made: 62%, EV -0.06 at -192
- Jalen Smith (CHI) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -188
- Peyton Watson (CLE) UNDER 2.5 Assists: 61%, EV -0.06 at -188
- Jalen Smith (CHI) UNDER 2.5 Assists: 61%, EV -0.06 at -184
- Jarrett Allen (CLE) UNDER 1.5 Blocks: 60%, EV -0.06 at -182
- Jarrett Allen (CLE) UNDER 2.5 Assists: 60%, EV -0.06 at -180

## UTA at POR (game 401910089)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Darryn Peterson (UTA) UNDER 1.5 Steals | -231 (DraftKings via ESPN) | 1.4 | 65% | 65% | -0.06 |
| Jrue Holiday (POR) UNDER 1.5 Steals | -217 (DraftKings via ESPN) | 1.3 | 64% | 64% | -0.06 |
| Sidy Cissoko (POR) UNDER 1.5 3-pointers made | -196 (DraftKings via ESPN) | 1.4 | 62% | 62% | -0.06 |

Combined probability 26.1%; parlay pays 3.2x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Darryn Peterson (UTA) UNDER 1.5 Steals: 65%, EV -0.06 at -231
- Jrue Holiday (POR) UNDER 1.5 Steals: 64%, EV -0.06 at -217
- Sidy Cissoko (POR) UNDER 1.5 3-pointers made: 62%, EV -0.06 at -196
- Darryn Peterson (UTA) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -190
- Donovan Clingan (POR) OVER 1.5 Blocks: 61%, EV -0.06 at -188
- Donovan Clingan (POR) UNDER 2.5 Assists: 60%, EV -0.06 at -179
- Jrue Holiday (POR) UNDER 2.5 3-pointers made: 60%, EV -0.06 at -178
- Scoot Henderson (POR) UNDER 2.5 Assists: 60%, EV -0.06 at -175
