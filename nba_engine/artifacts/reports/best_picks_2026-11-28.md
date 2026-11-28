# Best over/under picks and parlays with sportsbook lines (injury-adjusted projections, run 2026-11-28T22:17:12Z UTC)

Lines and prices are the DraftKings prop lines on the board before tip-off (from ESPN's feed, no key). **Backtest verdict: the model has earned no weight against the book on any stat** (see props_backtest.md): its disagreements with DraftKings have not beaten the book on finished games, so picks are shrunk to the book and no leg shows value. Treat the lists below as the book's own most likely outcomes, which still lose to the vig.  For each prop the model's probability for each side is compared with the book: EV is the expected profit per 1 staked at the book's price, using the model's probability (corrected by the calibration bias measured so far). Only legs with EV above 0, a model probability between 52% and 75%, and a model projection within 35% of the line are kept. **The model has not been proven to beat the market** (the market's closing line beat it on team margins), so a positive EV here is the model disagreeing with the book, not a guaranteed edge. Every pick is logged and graded against results in `picks_grade.md`. Parlay probability multiplies the legs (players treated as independent; legs in one game are usually positively linked), and parlay odds multiply the legs' decimal prices.

## Best parlay across the whole slate (4 legs, one per game)

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Amen Thompson (HOU) UNDER 0.5 3-pointers made | -336 (DraftKings via ESPN) | 0.5 | 73% | 73% | -0.06 |
| Michael Porter Jr. (BKN) OVER 0.5 Steals | -242 (DraftKings via ESPN) | 1.0 | 66% | 66% | -0.06 |
| Ryan Rollins (MIL) UNDER 1.5 Steals | -242 (DraftKings via ESPN) | 1.0 | 66% | 66% | -0.06 |
| Bilal Coulibaly (WAS) UNDER 1.5 Steals | -219 (DraftKings via ESPN) | 1.0 | 64% | 64% | -0.06 |

**Combined probability 20.6%; parlay pays 3.8x; expected profit per 1 staked -0.22.**

Safest 3-leg slate parlay: Amen Thompson (HOU) UNDER 0.5 3-pointers made (73%); Michael Porter Jr. (BKN) OVER 0.5 Steals (66%); Ryan Rollins (MIL) UNDER 1.5 Steals (66%). Combined probability 32.0%; parlay pays 2.6x; expected profit per 1 staked -0.17.

## Our model's own picks (unshrunk model probabilities)

These use the simulator's probabilities as they are, not pulled toward the book, and rank legs by the model's expected profit at DraftKings' price. **The backtest says the model has not beaten the book, so treat this as the model's opinion, not a proven edge.** Every pick is logged and graded in `picks_grade.md`, so the track record builds up.

**Best 2-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Kel'el Ware (MIL) UNDER 13.5 Points | -110 (DraftKings via ESPN) | 10.9 | 71% | 49% | +0.35 |
| Anfernee Simons (PHI) UNDER 16.5 Points | -122 (DraftKings via ESPN) | 13.0 | 74% | 52% | +0.34 |

Combined probability 52.3%; parlay pays 3.5x; expected profit per 1 staked +0.82.

**Best 3-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Kel'el Ware (MIL) UNDER 13.5 Points | -110 (DraftKings via ESPN) | 10.9 | 71% | 49% | +0.35 |
| Anfernee Simons (PHI) UNDER 16.5 Points | -122 (DraftKings via ESPN) | 13.0 | 74% | 52% | +0.34 |
| Mikel Brown Jr. (BKN) UNDER 12.5 Points | -114 (DraftKings via ESPN) | 10.4 | 69% | 50% | +0.30 |

Combined probability 36.2%; parlay pays 6.5x; expected profit per 1 staked +1.36.

**Best 4-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Kel'el Ware (MIL) UNDER 13.5 Points | -110 (DraftKings via ESPN) | 10.9 | 71% | 49% | +0.35 |
| Anfernee Simons (PHI) UNDER 16.5 Points | -122 (DraftKings via ESPN) | 13.0 | 74% | 52% | +0.34 |
| Mikel Brown Jr. (BKN) UNDER 12.5 Points | -114 (DraftKings via ESPN) | 10.4 | 69% | 50% | +0.30 |
| Tre Jones (CHI) UNDER 13.5 Points | -106 (DraftKings via ESPN) | 12.0 | 65% | 49% | +0.26 |

Combined probability 23.5%; parlay pays 12.7x; expected profit per 1 staked +1.98.

Top single picks by model edge:

- Kel'el Ware (MIL) UNDER 13.5 Points: model 71% vs book 49%, EV +0.35 at -110 (projection 10.9)
- Anfernee Simons (PHI) UNDER 16.5 Points: model 74% vs book 52%, EV +0.34 at -122 (projection 13.0)
- Jabari Walker (PHI) UNDER 10.5 Points: model 70% vs book 50%, EV +0.32 at -111 (projection 8.4)
- Ryan Rollins (MIL) UNDER 5.5 Assists: model 67% vs book 48%, EV +0.30 at -107 (projection 4.6)
- Mikel Brown Jr. (BKN) UNDER 12.5 Points: model 69% vs book 50%, EV +0.30 at -114 (projection 10.4)
- Tre Jones (CHI) UNDER 13.5 Points: model 65% vs book 49%, EV +0.26 at -106 (projection 12.0)
- Alex Sarr (WAS) UNDER 7.5 Rebounds: model 70% vs book 52%, EV +0.26 at -123 (projection 5.9)
- Wendell Carter Jr. (ORL) OVER 11.5 Points: model 65% vs book 49%, EV +0.26 at -106 (projection 14.5)
- Anfernee Simons (PHI) UNDER 2.5 3-pointers made: model 57% vs book 43%, EV +0.24 at +117 (projection 2.4)
- Kel'el Ware (MIL) UNDER 8.5 Rebounds: model 64% vs book 49%, EV +0.24 at -108 (projection 7.1)
- Kentavious Caldwell-Pope (PHI) UNDER 1.5 3-pointers made: model 62% vs book 47%, EV +0.22 at -103 (projection 1.3)
- Amen Thompson (HOU) OVER 3.5 Assists: model 56% vs book 44%, EV +0.21 at +115 (projection 3.5)

## ORL at WAS (game 401910046)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Bilal Coulibaly (WAS) UNDER 1.5 Steals | -219 (DraftKings via ESPN) | 1.0 | 64% | 64% | -0.06 |
| AJ Dybantsa (WAS) UNDER 1.5 Steals | -218 (DraftKings via ESPN) | 1.2 | 64% | 64% | -0.06 |
| Trae Young (WAS) UNDER 1.5 Steals | -216 (DraftKings via ESPN) | 1.3 | 64% | 64% | -0.06 |

Combined probability 26.5%; parlay pays 3.1x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Bilal Coulibaly (WAS) UNDER 1.5 Steals: 64%, EV -0.06 at -219
- AJ Dybantsa (WAS) UNDER 1.5 Steals: 64%, EV -0.06 at -218
- Trae Young (WAS) UNDER 1.5 Steals: 64%, EV -0.06 at -216
- Kyshawn George (WAS) OVER 0.5 Steals: 64%, EV -0.06 at -212
- Franz Wagner (ORL) UNDER 1.5 Steals: 63%, EV -0.06 at -202
- AJ Dybantsa (WAS) UNDER 1.5 3-pointers made: 60%, EV -0.06 at -177
- Trae Young (WAS) UNDER 2.5 3-pointers made: 60%, EV -0.06 at -176
- Alex Sarr (WAS) UNDER 1.5 3-pointers made: 59%, EV -0.06 at -172

## BKN at CHA (game 401910047)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Michael Porter Jr. (BKN) OVER 0.5 Steals | -242 (DraftKings via ESPN) | 1.0 | 66% | 66% | -0.06 |
| Moussa Diabate (CHA) OVER 0.5 Blocks | -242 (DraftKings via ESPN) | 1.1 | 66% | 66% | -0.06 |
| Naz Reid (CHA) OVER 0.5 Steals | -235 (DraftKings via ESPN) | 1.1 | 66% | 66% | -0.06 |

Combined probability 29.0%; parlay pays 2.8x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Michael Porter Jr. (BKN) OVER 0.5 Steals: 66%, EV -0.06 at -242
- Moussa Diabate (CHA) OVER 0.5 Blocks: 66%, EV -0.06 at -242
- Naz Reid (CHA) OVER 0.5 Steals: 66%, EV -0.06 at -235
- Danny Wolf (BKN) UNDER 1.5 3-pointers made: 65%, EV -0.06 at -226
- Moussa Diabate (CHA) UNDER 1.5 Steals: 64%, EV -0.06 at -219
- Mikel Brown Jr. (BKN) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -186
- Coby White (CHA) OVER 2.5 Rebounds: 59%, EV -0.06 at -172
- Coby White (CHA) UNDER 2.5 3-pointers made: 57%, EV -0.06 at -153

## IND at CHI (game 401910048)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Buddy Hield (CHI) OVER 0.5 Steals | -219 (DraftKings via ESPN) | 1.0 | 64% | 64% | -0.06 |
| Isaac Okoro (CHI) OVER 0.5 Steals | -200 (DraftKings via ESPN) | 0.9 | 62% | 62% | -0.06 |
| Ivica Zubac (IND) OVER 1.5 Assists | -189 (DraftKings via ESPN) | 2.1 | 61% | 61% | -0.06 |

Combined probability 24.7%; parlay pays 3.3x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Buddy Hield (CHI) OVER 0.5 Steals: 64%, EV -0.06 at -219
- Isaac Okoro (CHI) OVER 0.5 Steals: 62%, EV -0.06 at -200
- Isaac Okoro (CHI) UNDER 0.5 Blocks: 62%, EV -0.06 at -194
- Ivica Zubac (IND) OVER 1.5 Assists: 61%, EV -0.06 at -189
- Isaac Okoro (CHI) OVER 1.5 Assists: 61%, EV -0.06 at -186
- Matas Buzelis (CHI) OVER 0.5 Blocks: 61%, EV -0.07 at -184
- Nic Claxton (CHI) OVER 1.5 Assists: 60%, EV -0.06 at -180
- Matas Buzelis (CHI) OVER 1.5 Assists: 60%, EV -0.06 at -178

## OKC at MIL (game 401910049)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Ryan Rollins (MIL) UNDER 1.5 Steals | -242 (DraftKings via ESPN) | 1.0 | 66% | 66% | -0.06 |
| Shai Gilgeous-Alexander (OKC) UNDER 1.5 Steals | -237 (DraftKings via ESPN) | 1.0 | 66% | 66% | -0.06 |
| Ajay Mitchell (OKC) UNDER 1.5 3-pointers made | -220 (DraftKings via ESPN) | 1.6 | 65% | 65% | -0.06 |

Combined probability 28.2%; parlay pays 2.9x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Ryan Rollins (MIL) UNDER 1.5 Steals: 66%, EV -0.06 at -242
- Shai Gilgeous-Alexander (OKC) UNDER 1.5 Steals: 66%, EV -0.06 at -237
- Ajay Mitchell (OKC) UNDER 1.5 3-pointers made: 65%, EV -0.06 at -220
- Kel'el Ware (MIL) UNDER 1.5 3-pointers made: 62%, EV -0.06 at -191
- Shai Gilgeous-Alexander (OKC) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -187
- Bennett Stirtz (OKC) OVER 1.5 3-pointers made: 60%, EV -0.06 at -178
- Jared McCain (OKC) OVER 2.5 Rebounds: 59%, EV -0.06 at -173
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
