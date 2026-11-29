# Best over/under picks and parlays with sportsbook lines (injury-adjusted projections, run 2026-11-29T22:20:46Z UTC)

Lines and prices are the DraftKings prop lines on the board before tip-off (from ESPN's feed, no key). **Backtest verdict: the model has earned no weight against the book on any stat** (see props_backtest.md): its disagreements with DraftKings have not beaten the book on finished games, so picks are shrunk to the book and no leg shows value. Treat the lists below as the book's own most likely outcomes, which still lose to the vig.  For each prop the model's probability for each side is compared with the book: EV is the expected profit per 1 staked at the book's price, using the model's probability (corrected by the calibration bias measured so far). Only legs with EV above 0, a model probability between 52% and 75%, and a model projection within 35% of the line are kept. **The model has not been proven to beat the market** (the market's closing line beat it on team margins), so a positive EV here is the model disagreeing with the book, not a guaranteed edge. Every pick is logged and graded against results in `picks_grade.md`. Parlay probability multiplies the legs (players treated as independent; legs in one game are usually positively linked), and parlay odds multiply the legs' decimal prices.

## Best parlay across the whole slate (4 legs, one per game)

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Taylor Hendricks (MEM) UNDER 1.5 Assists | -238 (DraftKings via ESPN) | 1.3 | 66% | 66% | -0.06 |
| Stephon Castle (SAS) UNDER 1.5 Steals | -236 (DraftKings via ESPN) | 0.9 | 66% | 66% | -0.06 |
| Tyrese Proctor (CLE) UNDER 1.5 3-pointers made | -233 (DraftKings via ESPN) | 1.4 | 66% | 66% | -0.06 |
| Herbert Jones (NOP) UNDER 1.5 3-pointers made | -226 (DraftKings via ESPN) | 1.3 | 65% | 65% | -0.06 |

**Combined probability 18.6%; parlay pays 4.2x; expected profit per 1 staked -0.22.**

Safest 3-leg slate parlay: Taylor Hendricks (MEM) UNDER 1.5 Assists (66%); Stephon Castle (SAS) UNDER 1.5 Steals (66%); Tyrese Proctor (CLE) UNDER 1.5 3-pointers made (66%). Combined probability 28.6%; parlay pays 2.9x; expected profit per 1 staked -0.17.

## Our model's own picks (unshrunk model probabilities)

These use the simulator's probabilities as they are, not pulled toward the book, and rank legs by the model's expected profit at DraftKings' price. **The backtest says the model has not beaten the book, so treat this as the model's opinion, not a proven edge.** Every pick is logged and graded in `picks_grade.md`, so the track record builds up.

**Best 2-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Quentin Grimes (LAL) OVER 2.5 Assists | +139 (DraftKings via ESPN) | 3.1 | 60% | 39% | +0.42 |
| Franz Wagner (ORL) UNDER 6.5 Assists | -108 (DraftKings via ESPN) | 5.1 | 72% | 49% | +0.38 |

Combined probability 42.8%; parlay pays 4.6x; expected profit per 1 staked +0.97.

**Best 3-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Quentin Grimes (LAL) OVER 2.5 Assists | +139 (DraftKings via ESPN) | 3.1 | 60% | 39% | +0.42 |
| Franz Wagner (ORL) UNDER 6.5 Assists | -108 (DraftKings via ESPN) | 5.1 | 72% | 49% | +0.38 |
| Giannis Antetokounmpo (MIA) UNDER 29.5 Points | -110 (DraftKings via ESPN) | 23.1 | 66% | 49% | +0.26 |

Combined probability 28.2%; parlay pays 8.8x; expected profit per 1 staked +1.48.

**Best 4-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Quentin Grimes (LAL) OVER 2.5 Assists | +139 (DraftKings via ESPN) | 3.1 | 60% | 39% | +0.42 |
| Franz Wagner (ORL) UNDER 6.5 Assists | -108 (DraftKings via ESPN) | 5.1 | 72% | 49% | +0.38 |
| Giannis Antetokounmpo (MIA) UNDER 29.5 Points | -110 (DraftKings via ESPN) | 23.1 | 66% | 49% | +0.26 |
| Mikal Bridges (NYK) OVER 2.5 Assists | +105 (DraftKings via ESPN) | 3.2 | 61% | 46% | +0.26 |

Combined probability 17.3%; parlay pays 18.0x; expected profit per 1 staked +2.12.

Top single picks by model edge:

- Quentin Grimes (LAL) OVER 2.5 Assists: model 60% vs book 39%, EV +0.42 at +139 (projection 3.1)
- Kris Murray (MEM) UNDER 3.5 Rebounds: model 67% vs book 45%, EV +0.41 at +109 (projection 2.7)
- Franz Wagner (ORL) UNDER 6.5 Assists: model 72% vs book 49%, EV +0.38 at -108 (projection 5.1)
- Giannis Antetokounmpo (MIA) UNDER 29.5 Points: model 66% vs book 49%, EV +0.26 at -110 (projection 23.1)
- Franz Wagner (ORL) UNDER 6.5 Rebounds: model 62% vs book 46%, EV +0.26 at +103 (projection 5.7)
- Mikal Bridges (NYK) OVER 2.5 Assists: model 61% vs book 46%, EV +0.26 at +105 (projection 3.2)
- Deni Avdija (POR) OVER 5.5 Assists: model 71% vs book 53%, EV +0.25 at -131 (projection 6.5)
- Emanuel Sharp (SAC) UNDER 6.5 Points: model 64% vs book 49%, EV +0.23 at -110 (projection 5.8)
- Terrence Shannon Jr. (MIN) UNDER 4.5 Rebounds: model 75% vs book 57%, EV +0.22 at -158 (projection 3.2)
- Jalen Brunson (NYK) OVER 25.5 Points: model 64% vs book 49%, EV +0.22 at -110 (projection 29.2)
- Jonathan Kuminga (MIN) OVER 15.5 Points: model 67% vs book 52%, EV +0.20 at -125 (projection 19.2)
- Rudy Gobert (MIN) OVER 9.5 Points: model 63% vs book 50%, EV +0.20 at -112 (projection 11.8)

## LAL at MEM (game 401910051)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Taylor Hendricks (MEM) UNDER 1.5 Assists | -238 (DraftKings via ESPN) | 1.3 | 66% | 66% | -0.06 |
| Ziaire Williams (LAL) UNDER 1.5 Assists | -235 (DraftKings via ESPN) | 1.3 | 66% | 66% | -0.06 |
| Ty Jerome (MEM) UNDER 1.5 Steals | -203 (DraftKings via ESPN) | 1.0 | 63% | 63% | -0.06 |

Combined probability 27.3%; parlay pays 3.0x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Taylor Hendricks (MEM) UNDER 1.5 Assists: 66%, EV -0.06 at -238
- Ziaire Williams (LAL) UNDER 1.5 Assists: 66%, EV -0.06 at -235
- Ziaire Williams (LAL) OVER 0.5 3-pointers made: 63%, EV -0.06 at -205
- Ty Jerome (MEM) UNDER 1.5 Steals: 63%, EV -0.06 at -203
- Matisse Thybulle (LAL) OVER 1.5 Steals: 62%, EV -0.06 at -193
- Cedric Coward (MEM) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -190
- Quentin Grimes (LAL) UNDER 2.5 Assists: 61%, EV -0.06 at -185
- Cedric Coward (MEM) UNDER 1.5 Steals: 60%, EV -0.06 at -179

## BOS at SAS (game 401910052)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Stephon Castle (SAS) UNDER 1.5 Steals | -236 (DraftKings via ESPN) | 0.9 | 66% | 66% | -0.06 |
| Devin Vassell (SAS) UNDER 1.5 Steals | -214 (DraftKings via ESPN) | 1.1 | 64% | 64% | -0.06 |
| Victor Wembanyama (SAS) UNDER 1.5 Steals | -208 (DraftKings via ESPN) | 1.1 | 63% | 63% | -0.06 |

Combined probability 26.6%; parlay pays 3.1x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Stephon Castle (SAS) UNDER 1.5 Steals: 66%, EV -0.06 at -236
- Devin Vassell (SAS) UNDER 1.5 Steals: 64%, EV -0.06 at -214
- Victor Wembanyama (SAS) UNDER 1.5 Steals: 63%, EV -0.06 at -208
- Sam Hauser (BOS) OVER 1.5 3-pointers made: 61%, EV -0.06 at -183
- Neemias Queta (BOS) UNDER 1.5 Blocks: 60%, EV -0.06 at -176
- Payton Pritchard (BOS) UNDER 2.5 3-pointers made: 60%, EV -0.06 at -174
- Neemias Queta (BOS) OVER 1.5 Assists: 59%, EV -0.06 at -170
- Payton Pritchard (BOS) OVER 2.5 Rebounds: 59%, EV -0.06 at -168

## PHX at UTA (game 401910053)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Collin Gillespie (PHX) UNDER 2.5 3-pointers made | -189 (DraftKings via ESPN) | 2.1 | 61% | 61% | -0.06 |
| Darryn Peterson (UTA) OVER 1.5 3-pointers made | -189 (DraftKings via ESPN) | 1.8 | 61% | 61% | -0.06 |
| Jordan Goodwin (PHX) OVER 1.5 Assists | -185 (DraftKings via ESPN) | 2.2 | 61% | 61% | -0.06 |

Combined probability 22.9%; parlay pays 3.6x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Collin Gillespie (PHX) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -189
- Darryn Peterson (UTA) OVER 1.5 3-pointers made: 61%, EV -0.06 at -189
- Jordan Goodwin (PHX) OVER 1.5 Assists: 61%, EV -0.06 at -185
- Devin Booker (PHX) OVER 1.5 3-pointers made: 61%, EV -0.06 at -183
- Josh Green (UTA) UNDER 1.5 3-pointers made: 60%, EV -0.06 at -176
- Brice Sensabaugh (UTA) OVER 1.5 3-pointers made: 59%, EV -0.06 at -168
- Dillon Brooks (PHX) UNDER 2.5 Assists: 59%, EV -0.06 at -166
- Darryn Peterson (UTA) OVER 3.5 Assists: 58%, EV -0.06 at -160

## MIA at CLE (game 401910054)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Tyrese Proctor (CLE) UNDER 1.5 3-pointers made | -233 (DraftKings via ESPN) | 1.4 | 66% | 66% | -0.06 |
| Peyton Watson (CLE) UNDER 1.5 Blocks | -233 (DraftKings via ESPN) | 1.1 | 66% | 66% | -0.06 |
| James Harden (CLE) UNDER 1.5 Steals | -226 (DraftKings via ESPN) | 0.8 | 65% | 65% | -0.06 |

Combined probability 28.0%; parlay pays 2.9x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Tyrese Proctor (CLE) UNDER 1.5 3-pointers made: 66%, EV -0.06 at -233
- Peyton Watson (CLE) UNDER 1.5 Blocks: 66%, EV -0.06 at -233
- James Harden (CLE) UNDER 1.5 Steals: 65%, EV -0.06 at -226
- Davion Mitchell (MIA) UNDER 1.5 Steals: 65%, EV -0.06 at -223
- Giannis Antetokounmpo (MIA) OVER 0.5 Steals: 64%, EV -0.06 at -216
- Bobby Portis (MIA) UNDER 1.5 3-pointers made: 63%, EV -0.06 at -201
- Bam Adebayo (MIA) UNDER 1.5 3-pointers made: 62%, EV -0.06 at -194
- Peyton Watson (CLE) OVER 1.5 Assists: 62%, EV -0.06 at -193

## ORL at DET (game 401910055)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Javonte Green (DET) UNDER 1.5 Steals | -218 (DraftKings via ESPN) | 1.4 | 64% | 64% | -0.06 |
| John Collins (DET) UNDER 1.5 3-pointers made | -213 (DraftKings via ESPN) | 1.5 | 64% | 64% | -0.06 |
| Daniss Jenkins (DET) UNDER 1.5 Steals | -208 (DraftKings via ESPN) | 1.2 | 63% | 63% | -0.06 |

Combined probability 26.0%; parlay pays 3.2x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Javonte Green (DET) UNDER 1.5 Steals: 64%, EV -0.06 at -218
- John Collins (DET) UNDER 1.5 3-pointers made: 64%, EV -0.06 at -213
- Daniss Jenkins (DET) UNDER 1.5 Steals: 63%, EV -0.06 at -208
- Daniss Jenkins (DET) OVER 1.5 3-pointers made: 61%, EV -0.06 at -187
- Franz Wagner (ORL) UNDER 1.5 3-pointers made: 61%, EV -0.06 at -185
- Tristan da Silva (ORL) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -184
- Desmond Bane (ORL) OVER 2.5 Assists: 60%, EV -0.06 at -175
- Anthony Black (ORL) UNDER 4.5 Rebounds: 58%, EV -0.06 at -161

## ATL at NYK (game 401910056)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Dyson Daniels (ATL) UNDER 2.5 Steals | -182 (DraftKings via ESPN) | 2.3 | 60% | 60% | -0.06 |
| Jalen Johnson (ATL) UNDER 1.5 3-pointers made | -170 (DraftKings via ESPN) | 1.4 | 59% | 59% | -0.06 |
| Aaron Wiggins (ATL) OVER 1.5 3-pointers made | -169 (DraftKings via ESPN) | 2.0 | 59% | 59% | -0.06 |

Combined probability 21.0%; parlay pays 3.9x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Dyson Daniels (ATL) UNDER 2.5 Steals: 60%, EV -0.06 at -182
- Jalen Johnson (ATL) UNDER 1.5 3-pointers made: 59%, EV -0.06 at -170
- Aaron Wiggins (ATL) OVER 1.5 3-pointers made: 59%, EV -0.06 at -169
- Nickeil Alexander-Walker (ATL) UNDER 3.5 Rebounds: 59%, EV -0.06 at -166
- Aaron Wiggins (ATL) UNDER 3.5 Rebounds: 58%, EV -0.06 at -164
- Aaron Wiggins (ATL) OVER 1.5 Assists: 58%, EV -0.06 at -161
- Onyeka Okongwu (ATL) UNDER 2.5 Assists: 58%, EV -0.06 at -159
- Jalen Brunson (NYK) UNDER 3.5 Rebounds: 57%, EV -0.06 at -158

## DEN at TOR (game 401910057)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Aaron Gordon (DEN) UNDER 1.5 3-pointers made | -225 (DraftKings via ESPN) | 1.1 | 65% | 65% | -0.06 |
| Nikola Jokic (DEN) UNDER 1.5 3-pointers made | -220 (DraftKings via ESPN) | 1.3 | 65% | 65% | -0.06 |
| Ja'Kobe Walter (TOR) UNDER 1.5 Steals | -202 (DraftKings via ESPN) | 1.1 | 63% | 63% | -0.06 |

Combined probability 26.3%; parlay pays 3.1x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Aaron Gordon (DEN) UNDER 1.5 3-pointers made: 65%, EV -0.06 at -225
- Nikola Jokic (DEN) UNDER 1.5 3-pointers made: 65%, EV -0.06 at -220
- Ja'Kobe Walter (TOR) UNDER 1.5 Steals: 63%, EV -0.06 at -202
- Scottie Barnes (TOR) OVER 0.5 3-pointers made: 61%, EV -0.06 at -187
- Cameron Johnson (DEN) OVER 1.5 3-pointers made: 60%, EV -0.06 at -181
- DeMar DeRozan (DEN) OVER 1.5 Assists: 60%, EV -0.06 at -180
- Allen Graves (TOR) UNDER 1.5 3-pointers made: 58%, EV -0.06 at -163
- Christian Braun (DEN) UNDER 2.5 Assists: 57%, EV -0.06 at -159

## NOP at POR (game 401910058)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Herbert Jones (NOP) UNDER 1.5 3-pointers made | -226 (DraftKings via ESPN) | 1.3 | 65% | 65% | -0.06 |
| Toumani Camara (POR) OVER 0.5 Steals | -225 (DraftKings via ESPN) | 0.9 | 65% | 65% | -0.06 |
| Donovan Clingan (POR) OVER 0.5 3-pointers made | -193 (DraftKings via ESPN) | 1.3 | 62% | 62% | -0.06 |

Combined probability 26.1%; parlay pays 3.2x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Herbert Jones (NOP) UNDER 1.5 3-pointers made: 65%, EV -0.06 at -226
- Toumani Camara (POR) OVER 0.5 Steals: 65%, EV -0.06 at -225
- Donovan Clingan (POR) OVER 0.5 3-pointers made: 62%, EV -0.06 at -193
- Herbert Jones (NOP) OVER 1.5 Assists: 61%, EV -0.06 at -185
- Donovan Clingan (POR) OVER 1.5 Assists: 61%, EV -0.06 at -184
- Donovan Clingan (POR) UNDER 2.5 Blocks: 61%, EV -0.06 at -183
- Deni Avdija (POR) OVER 0.5 Steals: 60%, EV -0.06 at -181
- Saddiq Bey (NOP) OVER 1.5 3-pointers made: 60%, EV -0.06 at -179

## LAC at GSW (game 401910059)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Will Richard (GSW) OVER 0.5 3-pointers made | -221 (DraftKings via ESPN) | 1.0 | 65% | 65% | -0.06 |
| Derrick Jones Jr. (LAC) OVER 0.5 3-pointers made | -211 (DraftKings via ESPN) | 1.2 | 64% | 64% | -0.06 |
| Keaton Wagler (LAC) OVER 0.5 3-pointers made | -210 (DraftKings via ESPN) | 1.1 | 64% | 64% | -0.06 |

Combined probability 26.2%; parlay pays 3.2x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Will Richard (GSW) OVER 0.5 3-pointers made: 65%, EV -0.06 at -221
- Derrick Jones Jr. (LAC) OVER 0.5 3-pointers made: 64%, EV -0.06 at -211
- Keaton Wagler (LAC) OVER 0.5 3-pointers made: 64%, EV -0.06 at -210
- Keaton Wagler (LAC) UNDER 2.5 Assists: 60%, EV -0.06 at -177
- Brook Lopez (LAC) UNDER 1.5 3-pointers made: 60%, EV -0.06 at -175
- Draymond Green (GSW) OVER 0.5 3-pointers made: 59%, EV -0.06 at -167
- De'Anthony Melton (GSW) UNDER 2.5 3-pointers made: 58%, EV -0.06 at -160
- De'Anthony Melton (GSW) UNDER 3.5 Assists: 57%, EV -0.06 at -158

## MIN at SAC (game 401910060)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Malik Monk (SAC) OVER 0.5 3-pointers made | -223 (DraftKings via ESPN) | 1.0 | 65% | 65% | -0.06 |
| Rudy Gobert (MIN) UNDER 2.5 Assists | -180 (DraftKings via ESPN) | 2.4 | 60% | 60% | -0.06 |
| Jaden McDaniels (MIN) UNDER 1.5 Steals | -176 (DraftKings via ESPN) | 1.3 | 60% | 60% | -0.06 |

Combined probability 23.3%; parlay pays 3.5x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Malik Monk (SAC) OVER 0.5 3-pointers made: 65%, EV -0.06 at -223
- Rudy Gobert (MIN) UNDER 2.5 Assists: 60%, EV -0.06 at -180
- Jaden McDaniels (MIN) UNDER 1.5 Steals: 60%, EV -0.06 at -176
- Ayo Dosunmu (MIN) UNDER 2.5 3-pointers made: 60%, EV -0.06 at -175
- De'Andre Hunter (SAC) OVER 1.5 3-pointers made: 59%, EV -0.06 at -171
- Emanuel Sharp (SAC) UNDER 1.5 3-pointers made: 58%, EV -0.06 at -164
- Ayo Dosunmu (MIN) OVER 4.5 Assists: 58%, EV -0.06 at -160
- Terrence Shannon Jr. (MIN) UNDER 4.5 Rebounds: 57%, EV -0.06 at -158
