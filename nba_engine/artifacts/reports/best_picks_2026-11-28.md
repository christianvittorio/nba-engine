# Best over/under picks and parlays with sportsbook lines (injury-adjusted projections, run 2026-11-28T21:31:40Z UTC)

Lines and prices are the DraftKings prop lines on the board before tip-off (from ESPN's feed, no key). **Backtest verdict: the model has earned no weight against the book on any stat** (see props_backtest.md): its disagreements with DraftKings have not beaten the book on finished games, so picks are shrunk to the book and no leg shows value. Treat the lists below as the book's own most likely outcomes, which still lose to the vig.  For each prop the model's probability for each side is compared with the book: EV is the expected profit per 1 staked at the book's price, using the model's probability (corrected by the calibration bias measured so far). Only legs with EV above 0, a model probability between 52% and 75%, and a model projection within 35% of the line are kept. **The model has not been proven to beat the market** (the market's closing line beat it on team margins), so a positive EV here is the model disagreeing with the book, not a guaranteed edge. Every pick is logged and graded against results in `picks_grade.md`. Parlay probability multiplies the legs (players treated as independent; legs in one game are usually positively linked), and parlay odds multiply the legs' decimal prices.

## Best parlay across the whole slate (4 legs, one per game)

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Amen Thompson (HOU) UNDER 0.5 3-pointers made | -336 (DraftKings via ESPN) | 0.5 | 73% | 73% | -0.06 |
| Ryan Rollins (MIL) UNDER 1.5 Steals | -242 (DraftKings via ESPN) | 1.0 | 66% | 66% | -0.06 |
| Danny Wolf (BKN) UNDER 1.5 3-pointers made | -226 (DraftKings via ESPN) | 1.5 | 65% | 65% | -0.06 |
| AJ Dybantsa (WAS) UNDER 1.5 Steals | -216 (DraftKings via ESPN) | 1.2 | 64% | 64% | -0.06 |

**Combined probability 20.1%; parlay pays 3.9x; expected profit per 1 staked -0.22.**

Safest 3-leg slate parlay: Amen Thompson (HOU) UNDER 0.5 3-pointers made (73%); Ryan Rollins (MIL) UNDER 1.5 Steals (66%); Danny Wolf (BKN) UNDER 1.5 3-pointers made (65%). Combined probability 31.4%; parlay pays 2.6x; expected profit per 1 staked -0.17.

## Our model's own picks (unshrunk model probabilities)

These use the simulator's probabilities as they are, not pulled toward the book, and rank legs by the model's expected profit at DraftKings' price. **The backtest says the model has not beaten the book, so treat this as the model's opinion, not a proven edge.** Every pick is logged and graded in `picks_grade.md`, so the track record builds up.

**Best 2-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Ryan Rollins (MIL) UNDER 5.5 Assists | +113 (DraftKings via ESPN) | 4.6 | 67% | 44% | +0.43 |
| Anfernee Simons (PHI) UNDER 16.5 Points | -122 (DraftKings via ESPN) | 13.0 | 74% | 52% | +0.34 |

Combined probability 49.6%; parlay pays 3.9x; expected profit per 1 staked +0.92.

**Best 3-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Ryan Rollins (MIL) UNDER 5.5 Assists | +113 (DraftKings via ESPN) | 4.6 | 67% | 44% | +0.43 |
| Anfernee Simons (PHI) UNDER 16.5 Points | -122 (DraftKings via ESPN) | 13.0 | 74% | 52% | +0.34 |
| Alex Sarr (WAS) UNDER 7.5 Rebounds | -118 (DraftKings via ESPN) | 5.9 | 70% | 51% | +0.28 |

Combined probability 34.5%; parlay pays 7.2x; expected profit per 1 staked +1.47.

**Best 4-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Ryan Rollins (MIL) UNDER 5.5 Assists | +113 (DraftKings via ESPN) | 4.6 | 67% | 44% | +0.43 |
| Anfernee Simons (PHI) UNDER 16.5 Points | -122 (DraftKings via ESPN) | 13.0 | 74% | 52% | +0.34 |
| Alex Sarr (WAS) UNDER 7.5 Rebounds | -118 (DraftKings via ESPN) | 5.9 | 70% | 51% | +0.28 |
| Mikel Brown Jr. (BKN) UNDER 12.5 Points | -114 (DraftKings via ESPN) | 10.5 | 68% | 50% | +0.27 |

Combined probability 23.3%; parlay pays 13.4x; expected profit per 1 staked +2.13.

Top single picks by model edge:

- Ryan Rollins (MIL) UNDER 5.5 Assists: model 67% vs book 44%, EV +0.43 at +113 (projection 4.6)
- Anfernee Simons (PHI) UNDER 16.5 Points: model 74% vs book 52%, EV +0.34 at -122 (projection 13.0)
- Kel'el Ware (MIL) UNDER 13.5 Points: model 71% vs book 50%, EV +0.33 at -114 (projection 10.9)
- Jabari Walker (PHI) UNDER 10.5 Points: model 70% vs book 50%, EV +0.32 at -111 (projection 8.4)
- Alex Sarr (WAS) UNDER 7.5 Rebounds: model 70% vs book 51%, EV +0.28 at -118 (projection 5.9)
- Wendell Carter Jr. (ORL) OVER 11.5 Points: model 65% vs book 48%, EV +0.28 at -103 (projection 14.5)
- Mikel Brown Jr. (BKN) UNDER 12.5 Points: model 68% vs book 50%, EV +0.27 at -114 (projection 10.5)
- Tre Jones (CHI) UNDER 13.5 Points: model 65% vs book 49%, EV +0.26 at -106 (projection 12.0)
- Anfernee Simons (PHI) UNDER 2.5 3-pointers made: model 57% vs book 43%, EV +0.24 at +117 (projection 2.4)
- Kel'el Ware (MIL) UNDER 8.5 Rebounds: model 64% vs book 49%, EV +0.24 at -108 (projection 7.1)
- Kentavious Caldwell-Pope (PHI) UNDER 1.5 3-pointers made: model 62% vs book 47%, EV +0.22 at -103 (projection 1.3)
- Trae Young (WAS) OVER 8.5 Assists: model 57% vs book 44%, EV +0.22 at +112 (projection 9.3)

## ORL at WAS (game 401910046)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| AJ Dybantsa (WAS) UNDER 1.5 Steals | -216 (DraftKings via ESPN) | 1.2 | 64% | 64% | -0.06 |
| Trae Young (WAS) UNDER 1.5 Steals | -216 (DraftKings via ESPN) | 1.3 | 64% | 64% | -0.06 |
| Bilal Coulibaly (WAS) UNDER 1.5 Steals | -210 (DraftKings via ESPN) | 1.0 | 63% | 63% | -0.06 |

Combined probability 26.0%; parlay pays 3.2x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- AJ Dybantsa (WAS) UNDER 1.5 Steals: 64%, EV -0.06 at -216
- Trae Young (WAS) UNDER 1.5 Steals: 64%, EV -0.06 at -216
- Bilal Coulibaly (WAS) UNDER 1.5 Steals: 63%, EV -0.06 at -210
- Franz Wagner (ORL) UNDER 1.5 Steals: 63%, EV -0.06 at -205
- Kyshawn George (WAS) OVER 0.5 Steals: 63%, EV -0.06 at -203
- AJ Dybantsa (WAS) UNDER 1.5 3-pointers made: 60%, EV -0.06 at -177
- Trae Young (WAS) UNDER 2.5 3-pointers made: 60%, EV -0.06 at -176
- Alex Sarr (WAS) UNDER 1.5 3-pointers made: 59%, EV -0.06 at -174

## BKN at CHA (game 401910047)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Danny Wolf (BKN) UNDER 1.5 3-pointers made | -226 (DraftKings via ESPN) | 1.5 | 65% | 65% | -0.06 |
| Michael Porter Jr. (BKN) UNDER 1.5 Steals | -225 (DraftKings via ESPN) | 1.1 | 65% | 65% | -0.06 |
| Mikel Brown Jr. (BKN) UNDER 2.5 3-pointers made | -186 (DraftKings via ESPN) | 1.4 | 61% | 61% | -0.06 |

Combined probability 25.7%; parlay pays 3.2x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Danny Wolf (BKN) UNDER 1.5 3-pointers made: 65%, EV -0.06 at -226
- Michael Porter Jr. (BKN) UNDER 1.5 Steals: 65%, EV -0.06 at -225
- Mikel Brown Jr. (BKN) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -186
- Coby White (CHA) OVER 2.5 Rebounds: 60%, EV -0.06 at -176
- Coby White (CHA) UNDER 2.5 3-pointers made: 57%, EV -0.06 at -153
- Julius Randle (BKN) UNDER 1.5 3-pointers made: 56%, EV -0.06 at -151
- Egor Demin (BKN) OVER 1.5 3-pointers made: 56%, EV -0.06 at -150
- Danny Wolf (BKN) UNDER 4.5 Rebounds: 55%, EV -0.06 at -143

## IND at CHI (game 401910048)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Ivica Zubac (IND) OVER 1.5 Assists | -189 (DraftKings via ESPN) | 2.1 | 61% | 61% | -0.06 |
| Isaac Okoro (CHI) OVER 1.5 Assists | -186 (DraftKings via ESPN) | 2.2 | 61% | 61% | -0.06 |
| Nic Claxton (CHI) OVER 1.5 Assists | -180 (DraftKings via ESPN) | 2.4 | 60% | 60% | -0.06 |

Combined probability 22.5%; parlay pays 3.7x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Ivica Zubac (IND) OVER 1.5 Assists: 61%, EV -0.06 at -189
- Isaac Okoro (CHI) OVER 1.5 Assists: 61%, EV -0.06 at -186
- Nic Claxton (CHI) OVER 1.5 Assists: 60%, EV -0.06 at -180
- Matas Buzelis (CHI) OVER 1.5 Assists: 60%, EV -0.06 at -178
- Obi Toppin (IND) UNDER 1.5 3-pointers made: 60%, EV -0.06 at -174
- Andrew Nembhard (IND) OVER 1.5 3-pointers made: 60%, EV -0.06 at -174
- Buddy Hield (CHI) OVER 2.5 3-pointers made: 59%, EV -0.06 at -173
- Isaac Okoro (CHI) UNDER 3.5 Rebounds: 59%, EV -0.06 at -167

## OKC at MIL (game 401910049)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Ryan Rollins (MIL) UNDER 1.5 Steals | -242 (DraftKings via ESPN) | 1.0 | 66% | 66% | -0.06 |
| Shai Gilgeous-Alexander (OKC) UNDER 1.5 Steals | -237 (DraftKings via ESPN) | 1.0 | 66% | 66% | -0.06 |
| Ajay Mitchell (OKC) UNDER 1.5 3-pointers made | -213 (DraftKings via ESPN) | 1.6 | 64% | 64% | -0.06 |

Combined probability 28.0%; parlay pays 3.0x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Ryan Rollins (MIL) UNDER 1.5 Steals: 66%, EV -0.06 at -242
- Shai Gilgeous-Alexander (OKC) UNDER 1.5 Steals: 66%, EV -0.06 at -237
- Ajay Mitchell (OKC) UNDER 1.5 3-pointers made: 64%, EV -0.06 at -213
- Kel'el Ware (MIL) UNDER 1.5 3-pointers made: 62%, EV -0.06 at -199
- Shai Gilgeous-Alexander (OKC) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -187
- Bennett Stirtz (OKC) OVER 1.5 3-pointers made: 60%, EV -0.06 at -178
- Jared McCain (OKC) OVER 2.5 Rebounds: 59%, EV -0.06 at -174
- Bennett Stirtz (OKC) UNDER 2.5 Assists: 59%, EV -0.06 at -167

## PHI at HOU (game 401910050)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Amen Thompson (HOU) UNDER 0.5 3-pointers made | -336 (DraftKings via ESPN) | 0.5 | 73% | 73% | -0.06 |
| Fred VanVleet (HOU) OVER 0.5 Steals | -223 (DraftKings via ESPN) | 1.0 | 65% | 65% | -0.06 |
| Tari Eason (HOU) OVER 0.5 3-pointers made | -217 (DraftKings via ESPN) | 1.1 | 64% | 64% | -0.06 |

Combined probability 30.2%; parlay pays 2.7x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Amen Thompson (HOU) UNDER 0.5 3-pointers made: 73%, EV -0.06 at -336
- Amen Thompson (HOU) OVER 0.5 Steals: 66%, EV -0.06 at -239
- Fred VanVleet (HOU) OVER 0.5 Steals: 65%, EV -0.06 at -223
- Tari Eason (HOU) OVER 0.5 3-pointers made: 64%, EV -0.06 at -217
- Tyrese Maxey (PHI) UNDER 3.5 Rebounds: 60%, EV -0.06 at -182
- Jabari Smith Jr. (HOU) OVER 1.5 3-pointers made: 59%, EV -0.06 at -174
- Kentavious Caldwell-Pope (PHI) UNDER 3.5 Rebounds: 58%, EV -0.06 at -165
- Tyrese Maxey (PHI) UNDER 1.5 Steals: 58%, EV -0.07 at -163
