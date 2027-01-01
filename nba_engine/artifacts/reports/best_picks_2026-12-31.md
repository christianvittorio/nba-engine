# Best over/under picks and parlays with sportsbook lines (injury-adjusted projections, run 2027-01-01T02:30:33Z UTC)

Lines and prices are the DraftKings prop lines on the board before tip-off (from ESPN's feed, no key). **Backtest verdict: the model has earned no weight against the book on any stat** (see props_backtest.md): its disagreements with DraftKings have not beaten the book on finished games, so picks are shrunk to the book and no leg shows value. Treat the lists below as the book's own most likely outcomes, which still lose to the vig.  For each prop the model's probability for each side is compared with the book: EV is the expected profit per 1 staked at the book's price, using the model's probability (corrected by the calibration bias measured so far). Only legs with EV above 0, a model probability between 52% and 75%, and a model projection within 35% of the line are kept. **The model has not been proven to beat the market** (the market's closing line beat it on team margins), so a positive EV here is the model disagreeing with the book, not a guaranteed edge. Every pick is logged and graded against results in `picks_grade.md`. Parlay probability multiplies the legs (players treated as independent; legs in one game are usually positively linked), and parlay odds multiply the legs' decimal prices.

## Best parlay across the whole slate (4 legs, one per game)

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Day'Ron Sharpe (BKN) UNDER 0.5 3-pointers made | -287 (DraftKings via ESPN) | 0.5 | 70% | 70% | -0.06 |
| Luguentz Dort (ATL) OVER 0.5 Steals | -246 (DraftKings via ESPN) | 1.1 | 67% | 67% | -0.06 |
| Jamal Murray (DEN) UNDER 1.5 Steals | -245 (DraftKings via ESPN) | 1.1 | 67% | 67% | -0.06 |
| Grayson Allen (CHA) OVER 0.5 Steals | -242 (DraftKings via ESPN) | 0.9 | 66% | 66% | -0.06 |

**Combined probability 20.6%; parlay pays 3.8x; expected profit per 1 staked -0.22.**

Safest 3-leg slate parlay: Day'Ron Sharpe (BKN) UNDER 0.5 3-pointers made (70%); Luguentz Dort (ATL) OVER 0.5 Steals (67%); Jamal Murray (DEN) UNDER 1.5 Steals (67%). Combined probability 31.0%; parlay pays 2.7x; expected profit per 1 staked -0.17.

## Our model's own picks (unshrunk model probabilities)

These use the simulator's probabilities as they are, not pulled toward the book, and rank legs by the model's expected profit at DraftKings' price. **The backtest says the model has not beaten the book, so treat this as the model's opinion, not a proven edge.** Every pick is logged and graded in `picks_grade.md`, so the track record builds up.

**Best 2-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Darius Garland (LAC) UNDER 5.5 Assists | +107 (DraftKings via ESPN) | 3.9 | 70% | 45% | +0.46 |
| Trendon Watford (NOP) UNDER 8.5 Points | -109 (DraftKings via ESPN) | 5.9 | 74% | 49% | +0.42 |

Combined probability 52.0%; parlay pays 4.0x; expected profit per 1 staked +1.06.

**Best 3-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Darius Garland (LAC) UNDER 5.5 Assists | +107 (DraftKings via ESPN) | 3.9 | 70% | 45% | +0.46 |
| Trendon Watford (NOP) UNDER 8.5 Points | -109 (DraftKings via ESPN) | 5.9 | 74% | 49% | +0.42 |
| Mikel Brown Jr. (BKN) UNDER 17.5 Points | -110 (DraftKings via ESPN) | 13.1 | 73% | 49% | +0.39 |

Combined probability 37.8%; parlay pays 7.6x; expected profit per 1 staked +1.87.

**Best 4-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Darius Garland (LAC) UNDER 5.5 Assists | +107 (DraftKings via ESPN) | 3.9 | 70% | 45% | +0.46 |
| Trendon Watford (NOP) UNDER 8.5 Points | -109 (DraftKings via ESPN) | 5.9 | 74% | 49% | +0.42 |
| Mikel Brown Jr. (BKN) UNDER 17.5 Points | -110 (DraftKings via ESPN) | 13.1 | 73% | 49% | +0.39 |
| Brandon Miller (CHA) UNDER 2.5 3-pointers made | +107 (DraftKings via ESPN) | 1.8 | 66% | 45% | +0.37 |

Combined probability 25.1%; parlay pays 15.7x; expected profit per 1 staked +2.94.

Top single picks by model edge:

- Darius Garland (LAC) UNDER 5.5 Assists: model 70% vs book 45%, EV +0.46 at +107 (projection 3.9)
- Trendon Watford (NOP) UNDER 8.5 Points: model 74% vs book 49%, EV +0.42 at -109 (projection 5.9)
- Mikel Brown Jr. (BKN) UNDER 17.5 Points: model 73% vs book 49%, EV +0.39 at -110 (projection 13.1)
- Brandon Miller (CHA) UNDER 2.5 3-pointers made: model 66% vs book 45%, EV +0.37 at +107 (projection 1.8)
- Aaron Gordon (LAC) UNDER 13.5 Points: model 74% vs book 52%, EV +0.36 at -121 (projection 9.8)
- Derik Queen (NOP) UNDER 13.5 Points: model 69% vs book 48%, EV +0.35 at -105 (projection 10.3)
- Karl-Anthony Towns (NYK) OVER 3.5 Assists: model 71% vs book 49%, EV +0.35 at -111 (projection 4.5)
- Dylan Harper (SAS) UNDER 5.5 Assists: model 73% vs book 50%, EV +0.35 at -117 (projection 3.8)
- Bryce McGowens (NOP) UNDER 9.5 Points: model 70% vs book 49%, EV +0.33 at -110 (projection 7.2)
- Mikel Brown Jr. (BKN) UNDER 2.5 3-pointers made: model 61% vs book 43%, EV +0.32 at +118 (projection 2.1)
- Brandon Miller (CHA) UNDER 20.5 Points: model 69% vs book 49%, EV +0.32 at -109 (projection 16.2)
- Quentin Grimes (LAL) OVER 2.5 Assists: model 63% vs book 45%, EV +0.31 at +108 (projection 3.0)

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
- Grant Williams (CHA) UNDER 1.5 3-pointers made: 61%, EV -0.06 at -183

## MIL at ATL (game 401910227)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Luguentz Dort (ATL) OVER 0.5 Steals | -246 (DraftKings via ESPN) | 1.1 | 67% | 67% | -0.06 |
| Nickeil Alexander-Walker (ATL) UNDER 1.5 Steals | -240 (DraftKings via ESPN) | 1.0 | 66% | 66% | -0.06 |
| Kel'el Ware (MIL) UNDER 1.5 3-pointers made | -232 (DraftKings via ESPN) | 1.2 | 66% | 66% | -0.06 |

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
| Brook Lopez (LAC) OVER 0.5 Blocks | -226 (DraftKings via ESPN) | 0.9 | 65% | 65% | -0.06 |
| Aaron Gordon (LAC) UNDER 1.5 3-pointers made | -210 (DraftKings via ESPN) | 1.0 | 64% | 64% | -0.06 |
| Peyton Watson (CLE) UNDER 1.5 3-pointers made | -191 (DraftKings via ESPN) | 1.2 | 62% | 62% | -0.06 |

Combined probability 25.5%; parlay pays 3.2x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Brook Lopez (LAC) OVER 0.5 Blocks: 65%, EV -0.06 at -226
- Aaron Gordon (LAC) UNDER 1.5 3-pointers made: 64%, EV -0.06 at -210
- Peyton Watson (CLE) UNDER 1.5 3-pointers made: 62%, EV -0.06 at -191
- Darius Garland (LAC) UNDER 2.5 Rebounds: 61%, EV -0.06 at -185
- Evan Mobley (CLE) UNDER 1.5 3-pointers made: 59%, EV -0.06 at -172
- Brandon Miller (LAC) OVER 1.5 Assists: 59%, EV -0.06 at -172
- Keaton Wagler (LAC) UNDER 2.5 Assists: 59%, EV -0.06 at -170
- Darius Garland (LAC) OVER 1.5 3-pointers made: 58%, EV -0.06 at -161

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
| Jamal Murray (DEN) UNDER 1.5 Steals | -245 (DraftKings via ESPN) | 1.1 | 67% | 67% | -0.06 |
| Rudy Gobert (MIN) UNDER 1.5 Blocks | -236 (DraftKings via ESPN) | 1.0 | 66% | 66% | -0.06 |
| Christian Braun (DEN) UNDER 1.5 Steals | -219 (DraftKings via ESPN) | 1.1 | 64% | 64% | -0.06 |

Combined probability 28.2%; parlay pays 2.9x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Jamal Murray (DEN) UNDER 1.5 Steals: 67%, EV -0.06 at -245
- Rudy Gobert (MIN) UNDER 1.5 Blocks: 66%, EV -0.06 at -236
- Christian Braun (DEN) UNDER 1.5 Steals: 64%, EV -0.06 at -219
- Jaden McDaniels (MIN) UNDER 1.5 Steals: 63%, EV -0.06 at -209
- Ayo Dosunmu (MIN) UNDER 2.5 3-pointers made: 62%, EV -0.06 at -194
- LaMelo Ball (MIN) UNDER 1.5 Steals: 62%, EV -0.06 at -194
- Kris Dunn (DEN) OVER 0.5 3-pointers made: 61%, EV -0.06 at -184
- Cameron Johnson (DEN) OVER 1.5 3-pointers made: 60%, EV -0.06 at -178

## BKN at SAC (game 401910231)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Day'Ron Sharpe (BKN) UNDER 0.5 3-pointers made | -287 (DraftKings via ESPN) | 0.5 | 70% | 70% | -0.06 |
| Precious Achiuwa (SAC) UNDER 0.5 3-pointers made | -246 (DraftKings via ESPN) | 0.6 | 67% | 67% | -0.06 |
| Danny Wolf (BKN) OVER 1.5 Assists | -185 (DraftKings via ESPN) | 2.0 | 61% | 61% | -0.06 |

Combined probability 28.3%; parlay pays 2.9x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Day'Ron Sharpe (BKN) UNDER 0.5 3-pointers made: 70%, EV -0.06 at -287
- Precious Achiuwa (SAC) UNDER 0.5 3-pointers made: 67%, EV -0.06 at -246
- Day'Ron Sharpe (BKN) UNDER 1.5 Steals: 63%, EV -0.06 at -206
- Danny Wolf (BKN) OVER 1.5 Assists: 61%, EV -0.06 at -185
- Keegan Murray (SAC) UNDER 1.5 3-pointers made: 60%, EV -0.06 at -177
- Precious Achiuwa (SAC) UNDER 1.5 Assists: 59%, EV -0.06 at -174
- Keegan Murray (SAC) UNDER 1.5 Assists: 59%, EV -0.06 at -172
- Zach LaVine (SAC) UNDER 3.5 Rebounds: 59%, EV -0.06 at -171

## LAL at NOP (game 401910232)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Jeremiah Fears (NOP) UNDER 1.5 Steals | -223 (DraftKings via ESPN) | 1.1 | 65% | 65% | -0.06 |
| Jake LaRavia (LAL) OVER 0.5 Steals | -202 (DraftKings via ESPN) | 1.0 | 63% | 63% | -0.06 |
| Saddiq Bey (NOP) OVER 1.5 Assists | -196 (DraftKings via ESPN) | 2.1 | 62% | 62% | -0.06 |

Combined probability 25.2%; parlay pays 3.3x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Jeremiah Fears (NOP) UNDER 1.5 Steals: 65%, EV -0.06 at -223
- Jake LaRavia (LAL) OVER 0.5 Steals: 63%, EV -0.06 at -202
- Jeremiah Fears (NOP) UNDER 1.5 3-pointers made: 62%, EV -0.06 at -196
- Saddiq Bey (NOP) OVER 1.5 Assists: 62%, EV -0.06 at -196
- Matisse Thybulle (LAL) UNDER 2.5 Steals: 61%, EV -0.06 at -191
- Saddiq Bey (NOP) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -184
- Luka Doncic (LAL) UNDER 1.5 Steals: 60%, EV -0.06 at -176
- Jake LaRavia (LAL) OVER 0.5 3-pointers made: 58%, EV -0.06 at -164

## MIA at OKC (game 401910233)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Davion Mitchell (MIA) UNDER 1.5 Steals | -239 (DraftKings via ESPN) | 0.8 | 66% | 66% | -0.06 |
| Isaiah Hartenstein (OKC) UNDER 0.5 3-pointers made | -211 (DraftKings via ESPN) | 0.5 | 64% | 64% | -0.06 |
| Giannis Antetokounmpo (MIA) UNDER 1.5 Blocks | -213 (DraftKings via ESPN) | 1.0 | 64% | 64% | -0.06 |

Combined probability 26.9%; parlay pays 3.1x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Davion Mitchell (MIA) UNDER 1.5 Steals: 66%, EV -0.06 at -239
- Isaiah Hartenstein (OKC) UNDER 0.5 3-pointers made: 64%, EV -0.06 at -211
- Giannis Antetokounmpo (MIA) UNDER 1.5 Blocks: 64%, EV -0.06 at -213
- Bam Adebayo (MIA) UNDER 1.5 3-pointers made: 61%, EV -0.06 at -190
- Kenrich Williams (OKC) UNDER 1.5 3-pointers made: 61%, EV -0.06 at -188
- Myron Gardner (MIA) UNDER 1.5 3-pointers made: 61%, EV -0.06 at -184
- Jared McCain (OKC) UNDER 2.5 Assists: 61%, EV -0.06 at -184
- Shai Gilgeous-Alexander (OKC) UNDER 1.5 Steals: 60%, EV -0.06 at -182

## NYK at PHX (game 401910234)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Josh Hart (NYK) UNDER 1.5 Steals | -208 (DraftKings via ESPN) | 1.0 | 63% | 63% | -0.06 |
| Mikal Bridges (NYK) UNDER 2.5 3-pointers made | -188 (DraftKings via ESPN) | 2.1 | 61% | 61% | -0.06 |
| Oso Ighodaro (PHX) OVER 1.5 Assists | -188 (DraftKings via ESPN) | 2.2 | 61% | 61% | -0.06 |

Combined probability 23.7%; parlay pays 3.5x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Josh Hart (NYK) UNDER 1.5 Steals: 63%, EV -0.06 at -208
- Mikal Bridges (NYK) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -188
- Oso Ighodaro (PHX) OVER 1.5 Assists: 61%, EV -0.06 at -188
- Jalen Brunson (NYK) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -184
- Jose Alvarado (NYK) UNDER 2.5 Rebounds: 60%, EV -0.06 at -177
- Ryan Dunn (PHX) OVER 0.5 3-pointers made: 59%, EV -0.06 at -171
- Jose Alvarado (NYK) OVER 2.5 Assists: 59%, EV -0.06 at -167
- Devin Booker (PHX) OVER 4.5 Assists: 58%, EV -0.06 at -164
