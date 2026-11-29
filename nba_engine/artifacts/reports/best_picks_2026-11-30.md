# Best over/under picks and parlays with sportsbook lines (injury-adjusted projections, run 2026-11-29T17:29:16Z UTC)

Lines and prices are the DraftKings prop lines on the board before tip-off (from ESPN's feed, no key). **Backtest verdict: the model has earned no weight against the book on any stat** (see props_backtest.md): its disagreements with DraftKings have not beaten the book on finished games, so picks are shrunk to the book and no leg shows value. Treat the lists below as the book's own most likely outcomes, which still lose to the vig.  For each prop the model's probability for each side is compared with the book: EV is the expected profit per 1 staked at the book's price, using the model's probability (corrected by the calibration bias measured so far). Only legs with EV above 0, a model probability between 52% and 75%, and a model projection within 35% of the line are kept. **The model has not been proven to beat the market** (the market's closing line beat it on team margins), so a positive EV here is the model disagreeing with the book, not a guaranteed edge. Every pick is logged and graded against results in `picks_grade.md`. Parlay probability multiplies the legs (players treated as independent; legs in one game are usually positively linked), and parlay odds multiply the legs' decimal prices.

## Best parlay across the whole slate (4 legs, one per game)

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Herbert Jones (NOP) OVER 0.5 3-pointers made | -236 (DraftKings via ESPN) | 1.1 | 66% | 66% | -0.06 |
| Stephon Castle (SAS) UNDER 1.5 Steals | -234 (DraftKings via ESPN) | 0.9 | 66% | 66% | -0.06 |
| Ziaire Williams (LAL) UNDER 1.5 Assists | -231 (DraftKings via ESPN) | 1.3 | 65% | 65% | -0.06 |
| Aaron Gordon (DEN) UNDER 1.5 3-pointers made | -230 (DraftKings via ESPN) | 1.1 | 65% | 65% | -0.06 |

**Combined probability 18.6%; parlay pays 4.2x; expected profit per 1 staked -0.22.**

Safest 3-leg slate parlay: Herbert Jones (NOP) OVER 0.5 3-pointers made (66%); Stephon Castle (SAS) UNDER 1.5 Steals (66%); Ziaire Williams (LAL) UNDER 1.5 Assists (65%). Combined probability 28.4%; parlay pays 2.9x; expected profit per 1 staked -0.17.

## Our model's own picks (unshrunk model probabilities)

These use the simulator's probabilities as they are, not pulled toward the book, and rank legs by the model's expected profit at DraftKings' price. **The backtest says the model has not beaten the book, so treat this as the model's opinion, not a proven edge.** Every pick is logged and graded in `picks_grade.md`, so the track record builds up.

**Best 2-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Kris Murray (MEM) UNDER 3.5 Rebounds | +123 (DraftKings via ESPN) | 2.7 | 67% | 42% | +0.50 |
| Franz Wagner (ORL) UNDER 23.5 Points | -111 (DraftKings via ESPN) | 19.3 | 73% | 50% | +0.39 |

Combined probability 49.2%; parlay pays 4.2x; expected profit per 1 staked +1.09.

**Best 3-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Kris Murray (MEM) UNDER 3.5 Rebounds | +123 (DraftKings via ESPN) | 2.7 | 67% | 42% | +0.50 |
| Franz Wagner (ORL) UNDER 23.5 Points | -111 (DraftKings via ESPN) | 19.3 | 73% | 50% | +0.39 |
| Darryn Peterson (UTA) UNDER 17.5 Points | -107 (DraftKings via ESPN) | 14.9 | 69% | 49% | +0.34 |

Combined probability 34.1%; parlay pays 8.2x; expected profit per 1 staked +1.80.

**Best 4-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Kris Murray (MEM) UNDER 3.5 Rebounds | +123 (DraftKings via ESPN) | 2.7 | 67% | 42% | +0.50 |
| Franz Wagner (ORL) UNDER 23.5 Points | -111 (DraftKings via ESPN) | 19.3 | 73% | 50% | +0.39 |
| Darryn Peterson (UTA) UNDER 17.5 Points | -107 (DraftKings via ESPN) | 14.9 | 69% | 49% | +0.34 |
| Deni Avdija (POR) OVER 6.5 Assists | +109 (DraftKings via ESPN) | 6.9 | 64% | 45% | +0.34 |

Combined probability 21.9%; parlay pays 17.1x; expected profit per 1 staked +2.75.

Top single picks by model edge:

- Kris Murray (MEM) UNDER 3.5 Rebounds: model 67% vs book 42%, EV +0.50 at +123 (projection 2.7)
- Quentin Grimes (LAL) OVER 2.5 Assists: model 60% vs book 40%, EV +0.41 at +137 (projection 3.1)
- Cam Spencer (MEM) OVER 5.5 Assists: model 67% vs book 45%, EV +0.40 at +109 (projection 7.0)
- Franz Wagner (ORL) UNDER 23.5 Points: model 73% vs book 50%, EV +0.39 at -111 (projection 19.3)
- Darryn Peterson (UTA) UNDER 17.5 Points: model 69% vs book 49%, EV +0.34 at -107 (projection 14.9)
- Deni Avdija (POR) OVER 6.5 Assists: model 64% vs book 45%, EV +0.34 at +109 (projection 6.9)
- Franz Wagner (ORL) UNDER 6.5 Rebounds: model 62% vs book 44%, EV +0.32 at +113 (projection 5.6)
- Mikal Bridges (NYK) OVER 2.5 Assists: model 62% vs book 46%, EV +0.28 at +105 (projection 3.3)
- Desmond Bane (ORL) UNDER 17.5 Points: model 67% vs book 50%, EV +0.27 at -112 (projection 15.1)
- Giannis Antetokounmpo (MIA) UNDER 29.5 Points: model 66% vs book 49%, EV +0.27 at -108 (projection 23.1)
- Donovan Clingan (POR) OVER 11.5 Points: model 62% vs book 47%, EV +0.25 at +102 (projection 14.0)
- Isaiah Joe (DET) UNDER 15.5 Points: model 63% vs book 48%, EV +0.25 at -103 (projection 13.7)

## LAL at MEM (game 401910051)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Ziaire Williams (LAL) UNDER 1.5 Assists | -231 (DraftKings via ESPN) | 1.3 | 65% | 65% | -0.06 |
| Ty Jerome (MEM) UNDER 1.5 Steals | -201 (DraftKings via ESPN) | 1.0 | 63% | 63% | -0.06 |
| Matisse Thybulle (LAL) OVER 1.5 Steals | -194 (DraftKings via ESPN) | 2.3 | 62% | 62% | -0.06 |

Combined probability 25.3%; parlay pays 3.3x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Ziaire Williams (LAL) UNDER 1.5 Assists: 65%, EV -0.06 at -231
- Ziaire Williams (LAL) OVER 0.5 3-pointers made: 64%, EV -0.06 at -210
- Ty Jerome (MEM) UNDER 1.5 Steals: 63%, EV -0.06 at -201
- Matisse Thybulle (LAL) OVER 1.5 Steals: 62%, EV -0.06 at -194
- Cedric Coward (MEM) OVER 1.5 3-pointers made: 61%, EV -0.06 at -185
- Quentin Grimes (LAL) UNDER 2.5 Assists: 60%, EV -0.06 at -182
- Jaylen Wells (MEM) UNDER 1.5 Assists: 60%, EV -0.06 at -181
- Cedric Coward (MEM) UNDER 1.5 Steals: 60%, EV -0.06 at -175

## BOS at SAS (game 401910052)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Stephon Castle (SAS) UNDER 1.5 Steals | -234 (DraftKings via ESPN) | 0.9 | 66% | 66% | -0.06 |
| Victor Wembanyama (SAS) UNDER 1.5 Steals | -206 (DraftKings via ESPN) | 1.1 | 63% | 63% | -0.06 |
| Devin Vassell (SAS) UNDER 1.5 Steals | -200 (DraftKings via ESPN) | 1.1 | 62% | 62% | -0.06 |

Combined probability 25.9%; parlay pays 3.2x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Stephon Castle (SAS) UNDER 1.5 Steals: 66%, EV -0.06 at -234
- Victor Wembanyama (SAS) UNDER 1.5 Steals: 63%, EV -0.06 at -206
- Devin Vassell (SAS) UNDER 1.5 Steals: 62%, EV -0.06 at -200
- Neemias Queta (BOS) UNDER 1.5 Blocks: 62%, EV -0.06 at -195
- Stephon Castle (SAS) OVER 1.5 3-pointers made: 61%, EV -0.06 at -184
- Sam Hauser (BOS) OVER 1.5 3-pointers made: 60%, EV -0.06 at -178
- Neemias Queta (BOS) OVER 1.5 Assists: 60%, EV -0.06 at -176
- Derrick White (BOS) OVER 1.5 3-pointers made: 59%, EV -0.06 at -167

## PHX at UTA (game 401910053)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Devin Booker (PHX) OVER 1.5 3-pointers made | -192 (DraftKings via ESPN) | 2.1 | 62% | 62% | -0.06 |
| Collin Gillespie (PHX) OVER 1.5 3-pointers made | -191 (DraftKings via ESPN) | 2.1 | 62% | 62% | -0.06 |
| Josh Green (UTA) UNDER 1.5 3-pointers made | -188 (DraftKings via ESPN) | 0.8 | 61% | 61% | -0.06 |

Combined probability 23.2%; parlay pays 3.5x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Devin Booker (PHX) OVER 1.5 3-pointers made: 62%, EV -0.06 at -192
- Collin Gillespie (PHX) OVER 1.5 3-pointers made: 62%, EV -0.06 at -191
- Josh Green (UTA) UNDER 1.5 3-pointers made: 61%, EV -0.06 at -188
- Jordan Goodwin (PHX) OVER 1.5 Assists: 61%, EV -0.06 at -185
- Darryn Peterson (UTA) OVER 1.5 3-pointers made: 60%, EV -0.06 at -176
- Dillon Brooks (PHX) UNDER 2.5 Assists: 59%, EV -0.06 at -166
- Darryn Peterson (UTA) UNDER 4.5 Assists: 58%, EV -0.06 at -163
- Jalen Green (PHX) OVER 2.5 Assists: 57%, EV -0.06 at -158

## MIA at CLE (game 401910054)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Peyton Watson (CLE) UNDER 1.5 Blocks | -223 (DraftKings via ESPN) | 1.1 | 65% | 65% | -0.06 |
| James Harden (CLE) UNDER 1.5 Steals | -218 (DraftKings via ESPN) | 0.8 | 64% | 64% | -0.06 |
| Bam Adebayo (MIA) UNDER 1.5 3-pointers made | -208 (DraftKings via ESPN) | 1.4 | 63% | 63% | -0.06 |

Combined probability 26.3%; parlay pays 3.1x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Peyton Watson (CLE) UNDER 1.5 Blocks: 65%, EV -0.06 at -223
- James Harden (CLE) UNDER 1.5 Steals: 64%, EV -0.06 at -218
- Bam Adebayo (MIA) UNDER 1.5 3-pointers made: 63%, EV -0.06 at -208
- Peyton Watson (CLE) OVER 1.5 Assists: 62%, EV -0.06 at -192
- Davion Mitchell (MIA) OVER 1.5 3-pointers made: 61%, EV -0.06 at -188
- Donovan Mitchell (CLE) UNDER 1.5 Steals: 61%, EV -0.06 at -184
- Pelle Larsson (MIA) UNDER 1.5 3-pointers made: 61%, EV -0.06 at -183
- Meleek Thomas (CLE) UNDER 2.5 Rebounds: 60%, EV -0.06 at -180

## ORL at DET (game 401910055)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| John Collins (DET) UNDER 1.5 3-pointers made | -213 (DraftKings via ESPN) | 1.5 | 64% | 64% | -0.06 |
| Daniss Jenkins (DET) UNDER 1.5 Steals | -213 (DraftKings via ESPN) | 1.2 | 64% | 64% | -0.06 |
| Javonte Green (DET) UNDER 1.5 Steals | -181 (DraftKings via ESPN) | 1.4 | 60% | 60% | -0.06 |

Combined probability 24.6%; parlay pays 3.4x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- John Collins (DET) UNDER 1.5 3-pointers made: 64%, EV -0.06 at -213
- Daniss Jenkins (DET) UNDER 1.5 Steals: 64%, EV -0.06 at -213
- Daniss Jenkins (DET) OVER 1.5 3-pointers made: 61%, EV -0.06 at -186
- Javonte Green (DET) UNDER 1.5 Steals: 60%, EV -0.06 at -181
- Wendell Carter Jr. (ORL) OVER 0.5 3-pointers made: 59%, EV -0.06 at -174
- Desmond Bane (ORL) UNDER 3.5 Assists: 59%, EV -0.06 at -170
- Desmond Bane (ORL) UNDER 3.5 3-pointers made: 59%, EV -0.06 at -167
- Ausar Thompson (DET) OVER 1.5 Steals: 58%, EV -0.06 at -165

## ATL at NYK (game 401910056)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Josh Hart (NYK) UNDER 1.5 3-pointers made | -219 (DraftKings via ESPN) | 1.5 | 64% | 64% | -0.06 |
| Dyson Daniels (ATL) UNDER 2.5 Steals | -194 (DraftKings via ESPN) | 2.3 | 62% | 62% | -0.06 |
| Jalen Johnson (ATL) UNDER 1.5 3-pointers made | -173 (DraftKings via ESPN) | 1.4 | 59% | 59% | -0.06 |

Combined probability 23.7%; parlay pays 3.5x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Josh Hart (NYK) UNDER 1.5 3-pointers made: 64%, EV -0.06 at -219
- Dyson Daniels (ATL) UNDER 2.5 Steals: 62%, EV -0.06 at -194
- Jalen Johnson (ATL) UNDER 1.5 3-pointers made: 59%, EV -0.06 at -173
- Luguentz Dort (ATL) OVER 2.5 Rebounds: 59%, EV -0.06 at -168
- Aaron Wiggins (ATL) UNDER 3.5 Rebounds: 59%, EV -0.06 at -166
- Jalen Brunson (NYK) OVER 2.5 Rebounds: 58%, EV -0.06 at -164
- Aaron Wiggins (ATL) OVER 1.5 3-pointers made: 58%, EV -0.06 at -163
- Nickeil Alexander-Walker (ATL) UNDER 3.5 Rebounds: 58%, EV -0.06 at -161

## DEN at TOR (game 401910057)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Aaron Gordon (DEN) UNDER 1.5 3-pointers made | -230 (DraftKings via ESPN) | 1.1 | 65% | 65% | -0.06 |
| Nikola Jokic (DEN) UNDER 1.5 3-pointers made | -220 (DraftKings via ESPN) | 1.3 | 65% | 65% | -0.06 |
| Scottie Barnes (TOR) OVER 0.5 3-pointers made | -218 (DraftKings via ESPN) | 1.1 | 64% | 64% | -0.06 |

Combined probability 27.2%; parlay pays 3.0x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Aaron Gordon (DEN) UNDER 1.5 3-pointers made: 65%, EV -0.06 at -230
- Nikola Jokic (DEN) UNDER 1.5 3-pointers made: 65%, EV -0.06 at -220
- Scottie Barnes (TOR) OVER 0.5 3-pointers made: 64%, EV -0.06 at -218
- Cameron Johnson (DEN) OVER 1.5 3-pointers made: 60%, EV -0.06 at -178
- DeMar DeRozan (DEN) OVER 1.5 Assists: 60%, EV -0.06 at -174
- Christian Braun (DEN) UNDER 2.5 Assists: 58%, EV -0.06 at -166
- Christian Braun (DEN) UNDER 1.5 3-pointers made: 57%, EV -0.06 at -158
- Aaron Gordon (DEN) UNDER 2.5 Assists: 57%, EV -0.06 at -156

## NOP at POR (game 401910058)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Herbert Jones (NOP) OVER 0.5 3-pointers made | -236 (DraftKings via ESPN) | 1.1 | 66% | 66% | -0.06 |
| Donovan Clingan (POR) UNDER 2.5 Blocks | -190 (DraftKings via ESPN) | 2.3 | 61% | 61% | -0.06 |
| Yves Missi (NOP) UNDER 1.5 Assists | -185 (DraftKings via ESPN) | 1.4 | 61% | 61% | -0.06 |

Combined probability 24.6%; parlay pays 3.3x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Herbert Jones (NOP) OVER 0.5 3-pointers made: 66%, EV -0.06 at -236
- Donovan Clingan (POR) UNDER 2.5 Blocks: 61%, EV -0.06 at -190
- Donovan Clingan (POR) OVER 0.5 3-pointers made: 61%, EV -0.06 at -187
- Yves Missi (NOP) UNDER 1.5 Assists: 61%, EV -0.06 at -185
- Deni Avdija (POR) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -184
- Jeremiah Fears (NOP) UNDER 1.5 3-pointers made: 61%, EV -0.06 at -183
- Sidy Cissoko (POR) OVER 1.5 Assists: 60%, EV -0.06 at -179
- Herbert Jones (NOP) UNDER 1.5 Steals: 60%, EV -0.06 at -179

## LAC at GSW (game 401910059)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Will Richard (GSW) OVER 0.5 3-pointers made | -221 (DraftKings via ESPN) | 1.0 | 65% | 65% | -0.06 |
| Keaton Wagler (LAC) OVER 0.5 3-pointers made | -204 (DraftKings via ESPN) | 1.0 | 63% | 63% | -0.06 |
| Derrick Jones Jr. (LAC) OVER 0.5 3-pointers made | -185 (DraftKings via ESPN) | 1.2 | 61% | 61% | -0.06 |

Combined probability 24.8%; parlay pays 3.3x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Will Richard (GSW) OVER 0.5 3-pointers made: 65%, EV -0.06 at -221
- Keaton Wagler (LAC) OVER 0.5 3-pointers made: 63%, EV -0.06 at -204
- Derrick Jones Jr. (LAC) OVER 0.5 3-pointers made: 61%, EV -0.06 at -185
- Brook Lopez (LAC) UNDER 1.5 3-pointers made: 60%, EV -0.06 at -175
- Draymond Green (GSW) OVER 0.5 3-pointers made: 59%, EV -0.06 at -174
- De'Anthony Melton (GSW) UNDER 3.5 Assists: 57%, EV -0.06 at -158
- De'Anthony Melton (GSW) UNDER 4.5 Rebounds: 57%, EV -0.06 at -158
- Keaton Wagler (LAC) UNDER 2.5 Rebounds: 57%, EV -0.06 at -156

## MIN at SAC (game 401910060)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Zach LaVine (SAC) UNDER 2.5 3-pointers made | -189 (DraftKings via ESPN) | 1.7 | 61% | 61% | -0.06 |
| Jaden McDaniels (MIN) UNDER 1.5 Steals | -186 (DraftKings via ESPN) | 1.3 | 61% | 61% | -0.06 |
| Rudy Gobert (MIN) UNDER 2.5 Assists | -177 (DraftKings via ESPN) | 2.4 | 60% | 60% | -0.06 |

Combined probability 22.3%; parlay pays 3.7x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Zach LaVine (SAC) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -189
- Jaden McDaniels (MIN) UNDER 1.5 Steals: 61%, EV -0.06 at -186
- Rudy Gobert (MIN) UNDER 2.5 Assists: 60%, EV -0.06 at -177
- Ayo Dosunmu (MIN) UNDER 2.5 3-pointers made: 59%, EV -0.06 at -173
- De'Andre Hunter (SAC) OVER 1.5 3-pointers made: 58%, EV -0.06 at -164
- Zach LaVine (SAC) UNDER 2.5 Assists: 58%, EV -0.06 at -162
- Zach LaVine (SAC) UNDER 3.5 Rebounds: 57%, EV -0.06 at -158
- Ayo Dosunmu (MIN) UNDER 5.5 Assists: 57%, EV -0.06 at -154
