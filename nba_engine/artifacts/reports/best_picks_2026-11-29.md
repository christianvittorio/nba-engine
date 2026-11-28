# Best over/under picks and parlays with sportsbook lines (injury-adjusted projections, run 2026-11-28T17:25:32Z UTC)

Lines and prices are the DraftKings prop lines on the board before tip-off (from ESPN's feed, no key). **Backtest verdict: the model has earned no weight against the book on any stat** (see props_backtest.md): its disagreements with DraftKings have not beaten the book on finished games, so picks are shrunk to the book and no leg shows value. Treat the lists below as the book's own most likely outcomes, which still lose to the vig.  For each prop the model's probability for each side is compared with the book: EV is the expected profit per 1 staked at the book's price, using the model's probability (corrected by the calibration bias measured so far). Only legs with EV above 0, a model probability between 52% and 75%, and a model projection within 35% of the line are kept. **The model has not been proven to beat the market** (the market's closing line beat it on team margins), so a positive EV here is the model disagreeing with the book, not a guaranteed edge. Every pick is logged and graded against results in `picks_grade.md`. Parlay probability multiplies the legs (players treated as independent; legs in one game are usually positively linked), and parlay odds multiply the legs' decimal prices.

## Best parlay across the whole slate (4 legs, one per game)

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Amen Thompson (HOU) UNDER 0.5 3-pointers made | -353 (DraftKings via ESPN) | 0.5 | 74% | 74% | -0.06 |
| AJ Dybantsa (WAS) OVER 0.5 3-pointers made | -240 (DraftKings via ESPN) | 1.3 | 66% | 66% | -0.06 |
| Shai Gilgeous-Alexander (OKC) OVER 0.5 Steals | -238 (DraftKings via ESPN) | 1.0 | 66% | 66% | -0.06 |
| Danny Wolf (BKN) UNDER 1.5 3-pointers made | -226 (DraftKings via ESPN) | 1.4 | 65% | 65% | -0.06 |

**Combined probability 21.0%; parlay pays 3.7x; expected profit per 1 staked -0.22.**

Safest 3-leg slate parlay: Amen Thompson (HOU) UNDER 0.5 3-pointers made (74%); AJ Dybantsa (WAS) OVER 0.5 3-pointers made (66%); Shai Gilgeous-Alexander (OKC) OVER 0.5 Steals (66%). Combined probability 32.2%; parlay pays 2.6x; expected profit per 1 staked -0.17.

## Our model's own picks (unshrunk model probabilities)

These use the simulator's probabilities as they are, not pulled toward the book, and rank legs by the model's expected profit at DraftKings' price. **The backtest says the model has not beaten the book, so treat this as the model's opinion, not a proven edge.** Every pick is logged and graded in `picks_grade.md`, so the track record builds up.

**Best 2-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Ivica Zubac (IND) UNDER 13.5 Points | +100 (DraftKings via ESPN) | 11.6 | 67% | 47% | +0.34 |
| Anfernee Simons (PHI) UNDER 15.5 Points | -106 (DraftKings via ESPN) | 13.1 | 69% | 49% | +0.34 |

Combined probability 46.2%; parlay pays 3.9x; expected profit per 1 staked +0.80.

**Best 3-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Ivica Zubac (IND) UNDER 13.5 Points | +100 (DraftKings via ESPN) | 11.6 | 67% | 47% | +0.34 |
| Anfernee Simons (PHI) UNDER 15.5 Points | -106 (DraftKings via ESPN) | 13.1 | 69% | 49% | +0.34 |
| AJ Dybantsa (WAS) UNDER 3.5 Assists | -102 (DraftKings via ESPN) | 3.0 | 65% | 47% | +0.29 |

Combined probability 30.2%; parlay pays 7.7x; expected profit per 1 staked +1.32.

**Best 4-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Ivica Zubac (IND) UNDER 13.5 Points | +100 (DraftKings via ESPN) | 11.6 | 67% | 47% | +0.34 |
| Anfernee Simons (PHI) UNDER 15.5 Points | -106 (DraftKings via ESPN) | 13.1 | 69% | 49% | +0.34 |
| AJ Dybantsa (WAS) UNDER 3.5 Assists | -102 (DraftKings via ESPN) | 3.0 | 65% | 47% | +0.29 |
| Ryan Rollins (MIL) UNDER 3.5 Assists | +116 (DraftKings via ESPN) | 3.3 | 58% | 43% | +0.25 |

Combined probability 17.5%; parlay pays 16.6x; expected profit per 1 staked +1.90.

Top single picks by model edge:

- Ivica Zubac (IND) UNDER 13.5 Points: model 67% vs book 47%, EV +0.34 at +100 (projection 11.6)
- Anfernee Simons (PHI) UNDER 15.5 Points: model 69% vs book 49%, EV +0.34 at -106 (projection 13.1)
- AJ Dybantsa (WAS) UNDER 3.5 Assists: model 65% vs book 47%, EV +0.29 at -102 (projection 3.0)
- Kelly Oubre Jr. (IND) UNDER 13.5 Points: model 69% vs book 51%, EV +0.27 at -119 (projection 11.2)
- Ryan Rollins (MIL) UNDER 3.5 Assists: model 58% vs book 43%, EV +0.25 at +116 (projection 3.3)
- Kentavious Caldwell-Pope (PHI) UNDER 3.5 Rebounds: model 74% vs book 57%, EV +0.21 at -155 (projection 2.4)
- Pascal Siakam (IND) UNDER 6.5 Rebounds: model 61% vs book 48%, EV +0.21 at -103 (projection 5.8)
- Kelly Oubre Jr. (IND) UNDER 1.5 3-pointers made: model 65% vs book 50%, EV +0.21 at -117 (projection 1.2)
- Anthony Davis (WAS) UNDER 23.5 Points: model 65% vs book 51%, EV +0.20 at -118 (projection 21.0)
- Kentavious Caldwell-Pope (PHI) UNDER 1.5 3-pointers made: model 62% vs book 49%, EV +0.19 at -110 (projection 1.3)
- Pascal Siakam (IND) UNDER 3.5 Assists: model 55% vs book 43%, EV +0.18 at +117 (projection 3.5)
- Kyle Kuzma (MIL) UNDER 13.5 Points: model 65% vs book 52%, EV +0.18 at -121 (projection 10.1)

## ORL at WAS (game 401910046)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| AJ Dybantsa (WAS) OVER 0.5 3-pointers made | -240 (DraftKings via ESPN) | 1.3 | 66% | 66% | -0.06 |
| Alex Sarr (WAS) OVER 0.5 3-pointers made | -237 (DraftKings via ESPN) | 1.1 | 66% | 66% | -0.06 |
| Anthony Davis (WAS) UNDER 1.5 Steals | -224 (DraftKings via ESPN) | 1.2 | 65% | 65% | -0.06 |

Combined probability 28.4%; parlay pays 2.9x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- AJ Dybantsa (WAS) OVER 0.5 3-pointers made: 66%, EV -0.06 at -240
- Alex Sarr (WAS) OVER 0.5 3-pointers made: 66%, EV -0.06 at -237
- Anthony Davis (WAS) UNDER 1.5 Steals: 65%, EV -0.06 at -224
- Anthony Davis (WAS) UNDER 1.5 Blocks: 64%, EV -0.06 at -218
- Trae Young (WAS) UNDER 1.5 Steals: 64%, EV -0.06 at -218
- Franz Wagner (ORL) UNDER 1.5 Steals: 63%, EV -0.06 at -209
- Alex Sarr (WAS) UNDER 1.5 Blocks: 63%, EV -0.06 at -207
- AJ Dybantsa (WAS) UNDER 1.5 Steals: 63%, EV -0.06 at -206

## BKN at CHA (game 401910047)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Danny Wolf (BKN) UNDER 1.5 3-pointers made | -226 (DraftKings via ESPN) | 1.4 | 65% | 65% | -0.06 |
| Michael Porter Jr. (BKN) UNDER 1.5 Steals | -225 (DraftKings via ESPN) | 1.1 | 65% | 65% | -0.06 |
| Julius Randle (BKN) UNDER 1.5 3-pointers made | -177 (DraftKings via ESPN) | 1.5 | 60% | 60% | -0.06 |

Combined probability 25.3%; parlay pays 3.3x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Danny Wolf (BKN) UNDER 1.5 3-pointers made: 65%, EV -0.06 at -226
- Michael Porter Jr. (BKN) UNDER 1.5 Steals: 65%, EV -0.06 at -225
- Julius Randle (BKN) UNDER 1.5 3-pointers made: 60%, EV -0.06 at -177
- Coby White (CHA) UNDER 3.5 Rebounds: 59%, EV -0.06 at -172
- Sion James (CHA) OVER 2.5 Assists: 57%, EV -0.06 at -159
- Coby White (CHA) UNDER 2.5 3-pointers made: 57%, EV -0.06 at -153
- Julius Randle (BKN) UNDER 6.5 Rebounds: 56%, EV -0.06 at -149
- Sion James (CHA) OVER 3.5 Rebounds: 56%, EV -0.06 at -149

## IND at CHI (game 401910048)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Isaac Okoro (CHI) OVER 1.5 Assists | -169 (DraftKings via ESPN) | 2.2 | 59% | 59% | -0.06 |
| Aaron Nesmith (IND) OVER 1.5 3-pointers made | -160 (DraftKings via ESPN) | 1.5 | 58% | 58% | -0.06 |
| Pascal Siakam (IND) OVER 3.5 Assists | -154 (DraftKings via ESPN) | 3.5 | 57% | 57% | -0.06 |

Combined probability 19.3%; parlay pays 4.3x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Isaac Okoro (CHI) OVER 1.5 Assists: 59%, EV -0.06 at -169
- Isaac Okoro (CHI) OVER 2.5 Rebounds: 59%, EV -0.06 at -169
- Isaac Okoro (CHI) UNDER 1.5 3-pointers made: 58%, EV -0.06 at -165
- Aaron Nesmith (IND) OVER 1.5 3-pointers made: 58%, EV -0.06 at -160
- Pascal Siakam (IND) OVER 3.5 Assists: 57%, EV -0.06 at -154
- Buddy Hield (CHI) OVER 2.5 3-pointers made: 57%, EV -0.06 at -154
- Tre Jones (CHI) UNDER 2.5 Rebounds: 57%, EV -0.06 at -153
- Josh Giddey (CHI) UNDER 1.5 3-pointers made: 56%, EV -0.06 at -151

## OKC at MIL (game 401910049)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Shai Gilgeous-Alexander (OKC) OVER 0.5 Steals | -238 (DraftKings via ESPN) | 1.0 | 66% | 66% | -0.06 |
| Ajay Mitchell (OKC) UNDER 1.5 3-pointers made | -199 (DraftKings via ESPN) | 1.6 | 62% | 62% | -0.06 |
| Jaime Jaquez Jr. (MIL) UNDER 3.5 Assists | -172 (DraftKings via ESPN) | 3.1 | 59% | 59% | -0.06 |

Combined probability 24.4%; parlay pays 3.4x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Shai Gilgeous-Alexander (OKC) OVER 0.5 Steals: 66%, EV -0.06 at -238
- Ajay Mitchell (OKC) UNDER 1.5 3-pointers made: 62%, EV -0.06 at -199
- Shai Gilgeous-Alexander (OKC) UNDER 2.5 3-pointers made: 60%, EV -0.06 at -180
- Jaime Jaquez Jr. (MIL) UNDER 3.5 Assists: 59%, EV -0.06 at -172
- Bennett Stirtz (OKC) OVER 1.5 3-pointers made: 59%, EV -0.06 at -167
- Bennett Stirtz (OKC) UNDER 2.5 Assists: 58%, EV -0.06 at -162
- Jared McCain (OKC) OVER 2.5 Rebounds: 58%, EV -0.06 at -161
- Jaime Jaquez Jr. (MIL) UNDER 1.5 3-pointers made: 58%, EV -0.06 at -159

## PHI at HOU (game 401910050)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Amen Thompson (HOU) UNDER 0.5 3-pointers made | -353 (DraftKings via ESPN) | 0.5 | 74% | 74% | -0.06 |
| Fred VanVleet (HOU) OVER 0.5 Steals | -231 (DraftKings via ESPN) | 1.0 | 65% | 65% | -0.06 |
| Tari Eason (HOU) OVER 0.5 3-pointers made | -215 (DraftKings via ESPN) | 1.1 | 64% | 64% | -0.06 |

Combined probability 30.8%; parlay pays 2.7x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Amen Thompson (HOU) UNDER 0.5 3-pointers made: 74%, EV -0.06 at -353
- Amen Thompson (HOU) OVER 0.5 Steals: 66%, EV -0.06 at -236
- Fred VanVleet (HOU) OVER 0.5 Steals: 65%, EV -0.06 at -231
- Tari Eason (HOU) OVER 0.5 3-pointers made: 64%, EV -0.06 at -215
- Tyrese Maxey (PHI) UNDER 1.5 Steals: 62%, EV -0.06 at -200
- Jabari Smith Jr. (HOU) OVER 1.5 3-pointers made: 60%, EV -0.06 at -181
- Tyrese Maxey (PHI) UNDER 3.5 Rebounds: 60%, EV -0.06 at -176
- Anfernee Simons (PHI) UNDER 2.5 Rebounds: 59%, EV -0.06 at -173
