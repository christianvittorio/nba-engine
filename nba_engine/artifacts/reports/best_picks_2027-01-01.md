# Best over/under picks and parlays with sportsbook lines (injury-adjusted projections, run 2026-12-31T20:48:07Z UTC)

Lines and prices are the DraftKings prop lines on the board before tip-off (from ESPN's feed, no key). **Backtest verdict: the model has earned no weight against the book on any stat** (see props_backtest.md): its disagreements with DraftKings have not beaten the book on finished games, so picks are shrunk to the book and no leg shows value. Treat the lists below as the book's own most likely outcomes, which still lose to the vig.  For each prop the model's probability for each side is compared with the book: EV is the expected profit per 1 staked at the book's price, using the model's probability (corrected by the calibration bias measured so far). Only legs with EV above 0, a model probability between 52% and 75%, and a model projection within 35% of the line are kept. **The model has not been proven to beat the market** (the market's closing line beat it on team margins), so a positive EV here is the model disagreeing with the book, not a guaranteed edge. Every pick is logged and graded against results in `picks_grade.md`. Parlay probability multiplies the legs (players treated as independent; legs in one game are usually positively linked), and parlay odds multiply the legs' decimal prices.

## Best parlay across the whole slate (4 legs, one per game)

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Luguentz Dort (ATL) OVER 0.5 Steals | -246 (DraftKings via ESPN) | 1.1 | 67% | 67% | -0.06 |
| Grayson Allen (CHA) OVER 0.5 Steals | -242 (DraftKings via ESPN) | 0.9 | 66% | 66% | -0.06 |
| Rudy Gobert (MIN) UNDER 1.5 Blocks | -236 (DraftKings via ESPN) | 1.0 | 66% | 66% | -0.06 |
| Jeremiah Fears (NOP) UNDER 1.5 3-pointers made | -233 (DraftKings via ESPN) | 1.1 | 66% | 66% | -0.06 |

**Combined probability 19.2%; parlay pays 4.0x; expected profit per 1 staked -0.22.**

Safest 3-leg slate parlay: Luguentz Dort (ATL) OVER 0.5 Steals (67%); Grayson Allen (CHA) OVER 0.5 Steals (66%); Rudy Gobert (MIN) UNDER 1.5 Blocks (66%). Combined probability 29.2%; parlay pays 2.8x; expected profit per 1 staked -0.17.

## Our model's own picks (unshrunk model probabilities)

These use the simulator's probabilities as they are, not pulled toward the book, and rank legs by the model's expected profit at DraftKings' price. **The backtest says the model has not beaten the book, so treat this as the model's opinion, not a proven edge.** Every pick is logged and graded in `picks_grade.md`, so the track record builds up.

**Best 2-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Mikel Brown Jr. (BKN) UNDER 17.5 Points | -109 (DraftKings via ESPN) | 13.1 | 73% | 49% | +0.40 |
| Dylan Harper (SAS) UNDER 18.5 Points | -116 (DraftKings via ESPN) | 13.5 | 74% | 51% | +0.38 |

Combined probability 54.1%; parlay pays 3.6x; expected profit per 1 staked +0.93.

**Best 3-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Mikel Brown Jr. (BKN) UNDER 17.5 Points | -109 (DraftKings via ESPN) | 13.1 | 73% | 49% | +0.40 |
| Dylan Harper (SAS) UNDER 18.5 Points | -116 (DraftKings via ESPN) | 13.5 | 74% | 51% | +0.38 |
| Darius Garland (LAC) UNDER 16.5 Points | -120 (DraftKings via ESPN) | 12.2 | 73% | 51% | +0.33 |

Combined probability 39.3%; parlay pays 6.5x; expected profit per 1 staked +1.57.

**Best 4-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Mikel Brown Jr. (BKN) UNDER 17.5 Points | -109 (DraftKings via ESPN) | 13.1 | 73% | 49% | +0.40 |
| Dylan Harper (SAS) UNDER 18.5 Points | -116 (DraftKings via ESPN) | 13.5 | 74% | 51% | +0.38 |
| Darius Garland (LAC) UNDER 16.5 Points | -120 (DraftKings via ESPN) | 12.2 | 73% | 51% | +0.33 |
| Kasparas Jakucionis (MIL) UNDER 9.5 Points | -116 (DraftKings via ESPN) | 7.1 | 71% | 51% | +0.32 |

Combined probability 27.9%; parlay pays 12.2x; expected profit per 1 staked +2.40.

Top single picks by model edge:

- Mikel Brown Jr. (BKN) UNDER 17.5 Points: model 73% vs book 49%, EV +0.40 at -109 (projection 13.1)
- Dylan Harper (SAS) UNDER 18.5 Points: model 74% vs book 51%, EV +0.38 at -116 (projection 13.5)
- Dylan Harper (SAS) UNDER 5.5 Assists: model 73% vs book 50%, EV +0.35 at -117 (projection 3.8)
- Darius Garland (LAC) UNDER 16.5 Points: model 73% vs book 51%, EV +0.33 at -120 (projection 12.2)
- Kasparas Jakucionis (MIL) UNDER 9.5 Points: model 71% vs book 51%, EV +0.32 at -116 (projection 7.1)
- CJ McCollum (ATL) OVER 11.5 Points: model 66% vs book 47%, EV +0.31 at +100 (projection 13.9)
- Julius Randle (BKN) UNDER 22.5 Points: model 67% vs book 48%, EV +0.31 at -103 (projection 18.1)
- Darius Garland (LAC) UNDER 5.5 Assists: model 63% vs book 45%, EV +0.30 at +107 (projection 4.5)
- Jalen Brunson (NYK) OVER 25.5 Points: model 67% vs book 49%, EV +0.30 at -107 (projection 27.1)
- Dyson Daniels (ATL) OVER 0.5 3-pointers made: model 55% vs book 40%, EV +0.28 at +134 (projection 0.7)
- Brandon Miller (CHA) UNDER 2.5 3-pointers made: model 62% vs book 45%, EV +0.28 at +107 (projection 2.0)
- Domantas Sabonis (SAC) UNDER 11.5 Rebounds: model 63% vs book 46%, EV +0.27 at +102 (projection 9.3)

## SAS at CHA (game 401910226)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Grayson Allen (CHA) OVER 0.5 Steals | -242 (DraftKings via ESPN) | 0.9 | 66% | 66% | -0.06 |
| Carter Bryant (SAS) UNDER 1.5 3-pointers made | -237 (DraftKings via ESPN) | 1.1 | 66% | 66% | -0.06 |
| Stephon Castle (SAS) UNDER 1.5 Steals | -227 (DraftKings via ESPN) | 1.1 | 65% | 65% | -0.06 |

Combined probability 28.5%; parlay pays 2.9x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Grayson Allen (CHA) OVER 0.5 Steals: 66%, EV -0.06 at -242
- Carter Bryant (SAS) UNDER 1.5 3-pointers made: 66%, EV -0.06 at -237
- Stephon Castle (SAS) UNDER 1.5 Steals: 65%, EV -0.06 at -227
- Dylan Harper (SAS) OVER 0.5 Steals: 64%, EV -0.06 at -219
- Devin Vassell (SAS) UNDER 1.5 Steals: 62%, EV -0.06 at -195
- Dennis Schroder (CHA) UNDER 1.5 3-pointers made: 62%, EV -0.06 at -194
- Victor Wembanyama (SAS) UNDER 1.5 Steals: 62%, EV -0.06 at -193
- Moussa Diabate (CHA) OVER 1.5 Assists: 59%, EV -0.06 at -172

## MIL at ATL (game 401910227)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Luguentz Dort (ATL) OVER 0.5 Steals | -246 (DraftKings via ESPN) | 1.1 | 67% | 67% | -0.06 |
| Nickeil Alexander-Walker (ATL) UNDER 1.5 Steals | -240 (DraftKings via ESPN) | 1.0 | 66% | 66% | -0.06 |
| Kel'el Ware (MIL) UNDER 1.5 3-pointers made | -232 (DraftKings via ESPN) | 1.4 | 66% | 66% | -0.06 |

Combined probability 29.0%; parlay pays 2.9x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Luguentz Dort (ATL) OVER 0.5 Steals: 67%, EV -0.06 at -246
- Nickeil Alexander-Walker (ATL) UNDER 1.5 Steals: 66%, EV -0.06 at -240
- Kel'el Ware (MIL) UNDER 1.5 3-pointers made: 66%, EV -0.06 at -232
- Ousmane Dieng (MIL) UNDER 1.5 3-pointers made: 65%, EV -0.06 at -227
- Nate Ament (MIL) OVER 0.5 3-pointers made: 64%, EV -0.06 at -210
- Zuby Ejiofor (ATL) OVER 0.5 3-pointers made: 63%, EV -0.06 at -207
- Kingston Flemings (ATL) OVER 0.5 3-pointers made: 62%, EV -0.06 at -195
- Onyeka Okongwu (ATL) OVER 1.5 3-pointers made: 62%, EV -0.06 at -193

## LAC at CLE (game 401910228)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Brook Lopez (LAC) OVER 0.5 Blocks | -226 (DraftKings via ESPN) | 0.8 | 65% | 65% | -0.06 |
| Aaron Gordon (LAC) UNDER 1.5 3-pointers made | -210 (DraftKings via ESPN) | 1.1 | 64% | 64% | -0.06 |
| Peyton Watson (CLE) UNDER 1.5 3-pointers made | -191 (DraftKings via ESPN) | 1.2 | 62% | 62% | -0.06 |

Combined probability 25.5%; parlay pays 3.2x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Brook Lopez (LAC) OVER 0.5 Blocks: 65%, EV -0.06 at -226
- Aaron Gordon (LAC) UNDER 1.5 3-pointers made: 64%, EV -0.06 at -210
- Peyton Watson (CLE) UNDER 1.5 3-pointers made: 62%, EV -0.06 at -191
- Darius Garland (LAC) UNDER 2.5 Rebounds: 61%, EV -0.06 at -185
- Evan Mobley (CLE) UNDER 1.5 3-pointers made: 59%, EV -0.06 at -172
- Keaton Wagler (LAC) UNDER 2.5 Assists: 59%, EV -0.06 at -170
- Darius Garland (LAC) OVER 1.5 3-pointers made: 58%, EV -0.06 at -161
- Donovan Mitchell (CLE) OVER 4.5 Assists: 58%, EV -0.06 at -160

## ORL at IND (game 401910229)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Kelly Oubre Jr. (IND) UNDER 1.5 Assists | -211 (DraftKings via ESPN) | 1.1 | 64% | 64% | -0.06 |
| Nikola Vucevic (ORL) UNDER 1.5 3-pointers made | -208 (DraftKings via ESPN) | 1.2 | 63% | 63% | -0.06 |
| Aaron Nesmith (IND) UNDER 2.5 Assists | -192 (DraftKings via ESPN) | 2.1 | 62% | 62% | -0.06 |

Combined probability 24.9%; parlay pays 3.3x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Kelly Oubre Jr. (IND) UNDER 1.5 Assists: 64%, EV -0.06 at -211
- Nikola Vucevic (ORL) UNDER 1.5 3-pointers made: 63%, EV -0.06 at -208
- Aaron Nesmith (IND) UNDER 2.5 Assists: 62%, EV -0.06 at -192
- Anthony Black (ORL) UNDER 1.5 Steals: 61%, EV -0.06 at -186
- Aaron Nesmith (IND) UNDER 2.5 3-pointers made: 60%, EV -0.06 at -174
- Nikola Vucevic (ORL) UNDER 2.5 Assists: 59%, EV -0.06 at -173
- T.J. McConnell (IND) UNDER 2.5 Rebounds: 59%, EV -0.06 at -172
- Pascal Siakam (IND) UNDER 3.5 Assists: 59%, EV -0.06 at -168

## DEN at MIN (game 401910230)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Rudy Gobert (MIN) UNDER 1.5 Blocks | -236 (DraftKings via ESPN) | 1.0 | 66% | 66% | -0.06 |
| Jamal Murray (DEN) UNDER 1.5 Steals | -230 (DraftKings via ESPN) | 1.1 | 65% | 65% | -0.06 |
| Jaden McDaniels (MIN) UNDER 1.5 Steals | -209 (DraftKings via ESPN) | 1.1 | 63% | 63% | -0.06 |

Combined probability 27.3%; parlay pays 3.0x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Rudy Gobert (MIN) UNDER 1.5 Blocks: 66%, EV -0.06 at -236
- Jamal Murray (DEN) UNDER 1.5 Steals: 65%, EV -0.06 at -230
- Jaden McDaniels (MIN) UNDER 1.5 Steals: 63%, EV -0.06 at -209
- Christian Braun (DEN) UNDER 1.5 Steals: 63%, EV -0.06 at -209
- LaMelo Ball (MIN) UNDER 1.5 Steals: 62%, EV -0.06 at -194
- Ayo Dosunmu (MIN) OVER 1.5 3-pointers made: 62%, EV -0.06 at -193
- Kris Dunn (DEN) OVER 0.5 3-pointers made: 61%, EV -0.06 at -184
- Cameron Johnson (DEN) UNDER 2.5 Assists: 61%, EV -0.06 at -183

## BKN at SAC (game 401910231)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Day'Ron Sharpe (BKN) UNDER 1.5 Steals | -231 (DraftKings via ESPN) | 1.1 | 65% | 65% | -0.06 |
| Zach LaVine (SAC) UNDER 2.5 Assists | -178 (DraftKings via ESPN) | 2.2 | 60% | 60% | -0.06 |
| Mikel Brown Jr. (BKN) UNDER 4.5 Assists | -164 (DraftKings via ESPN) | 3.0 | 58% | 58% | -0.06 |

Combined probability 22.8%; parlay pays 3.6x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Day'Ron Sharpe (BKN) UNDER 1.5 Steals: 65%, EV -0.06 at -231
- Zach LaVine (SAC) UNDER 2.5 Assists: 60%, EV -0.06 at -178
- Mikel Brown Jr. (BKN) UNDER 4.5 Assists: 58%, EV -0.06 at -164
- Zach LaVine (SAC) UNDER 3.5 Rebounds: 58%, EV -0.06 at -161
- Trey Murphy III (BKN) UNDER 1.5 Steals: 58%, EV -0.06 at -161
- Zach LaVine (SAC) UNDER 2.5 3-pointers made: 57%, EV -0.06 at -153
- Trey Murphy III (BKN) UNDER 2.5 Assists: 56%, EV -0.06 at -151
- Darius Acuff Jr. (SAC) UNDER 7.5 Assists: 56%, EV -0.06 at -148

## LAL at NOP (game 401910232)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Jeremiah Fears (NOP) UNDER 1.5 3-pointers made | -233 (DraftKings via ESPN) | 1.1 | 66% | 66% | -0.06 |
| Jake LaRavia (LAL) UNDER 1.5 Steals | -232 (DraftKings via ESPN) | 1.0 | 66% | 66% | -0.06 |
| Austin Reaves (LAL) UNDER 2.5 3-pointers made | -169 (DraftKings via ESPN) | 1.9 | 59% | 59% | -0.06 |

Combined probability 25.4%; parlay pays 3.3x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Jeremiah Fears (NOP) UNDER 1.5 3-pointers made: 66%, EV -0.06 at -233
- Jake LaRavia (LAL) UNDER 1.5 Steals: 66%, EV -0.06 at -232
- Jeremiah Fears (NOP) UNDER 1.5 Steals: 62%, EV -0.06 at -200
- Austin Reaves (LAL) UNDER 2.5 3-pointers made: 59%, EV -0.06 at -169
- Austin Reaves (LAL) UNDER 4.5 Rebounds: 58%, EV -0.06 at -161
- Jalen Green (NOP) OVER 1.5 3-pointers made: 57%, EV -0.06 at -157
- Jalen Green (NOP) UNDER 3.5 Assists: 57%, EV -0.06 at -155
- Luka Doncic (LAL) UNDER 1.5 Steals: 57%, EV -0.07 at -156

## MIA at OKC (game 401910233)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Davion Mitchell (MIA) UNDER 1.5 Steals | -227 (DraftKings via ESPN) | 0.8 | 65% | 65% | -0.06 |
| Pelle Larsson (MIA) OVER 0.5 3-pointers made | -221 (DraftKings via ESPN) | 0.9 | 65% | 65% | -0.06 |
| Isaiah Hartenstein (OKC) UNDER 0.5 3-pointers made | -219 (DraftKings via ESPN) | 0.5 | 64% | 64% | -0.06 |

Combined probability 27.1%; parlay pays 3.0x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Davion Mitchell (MIA) UNDER 1.5 Steals: 65%, EV -0.06 at -227
- Pelle Larsson (MIA) OVER 0.5 3-pointers made: 65%, EV -0.06 at -221
- Isaiah Hartenstein (OKC) UNDER 0.5 3-pointers made: 64%, EV -0.06 at -219
- Kenrich Williams (OKC) UNDER 2.5 Assists: 61%, EV -0.06 at -190
- Shai Gilgeous-Alexander (OKC) UNDER 1.5 Steals: 61%, EV -0.06 at -188
- Giannis Antetokounmpo (MIA) UNDER 1.5 Blocks: 61%, EV -0.06 at -184
- Jared McCain (OKC) UNDER 2.5 Assists: 60%, EV -0.06 at -177
- Bam Adebayo (MIA) UNDER 1.5 Steals: 59%, EV -0.06 at -173

## NYK at PHX (game 401910234)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Dejounte Murray (PHX) UNDER 1.5 3-pointers made | -226 (DraftKings via ESPN) | 1.2 | 65% | 65% | -0.06 |
| Devin Booker (PHX) OVER 2.5 Rebounds | -177 (DraftKings via ESPN) | 2.9 | 60% | 60% | -0.06 |
| Collin Gillespie (PHX) OVER 2.5 Rebounds | -170 (DraftKings via ESPN) | 2.9 | 59% | 59% | -0.06 |

Combined probability 23.0%; parlay pays 3.6x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Dejounte Murray (PHX) UNDER 1.5 3-pointers made: 65%, EV -0.06 at -226
- Devin Booker (PHX) OVER 2.5 Rebounds: 60%, EV -0.06 at -177
- Collin Gillespie (PHX) OVER 2.5 Rebounds: 59%, EV -0.06 at -170
- Jalen Brunson (NYK) UNDER 2.5 3-pointers made: 58%, EV -0.06 at -163
- Miles Bridges (PHX) OVER 1.5 3-pointers made: 56%, EV -0.06 at -152
- Jalen Brunson (NYK) OVER 5.5 Assists: 56%, EV -0.06 at -151
- Ryan Dunn (PHX) OVER 4.5 Rebounds: 56%, EV -0.06 at -151
- Devin Booker (PHX) UNDER 2.5 3-pointers made: 56%, EV -0.06 at -148
