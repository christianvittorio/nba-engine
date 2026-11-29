# Best over/under picks and parlays with sportsbook lines (injury-adjusted projections, run 2026-11-29T21:35:04Z UTC)

Lines and prices are the DraftKings prop lines on the board before tip-off (from ESPN's feed, no key). **Backtest verdict: the model has earned no weight against the book on any stat** (see props_backtest.md): its disagreements with DraftKings have not beaten the book on finished games, so picks are shrunk to the book and no leg shows value. Treat the lists below as the book's own most likely outcomes, which still lose to the vig.  For each prop the model's probability for each side is compared with the book: EV is the expected profit per 1 staked at the book's price, using the model's probability (corrected by the calibration bias measured so far). Only legs with EV above 0, a model probability between 52% and 75%, and a model projection within 35% of the line are kept. **The model has not been proven to beat the market** (the market's closing line beat it on team margins), so a positive EV here is the model disagreeing with the book, not a guaranteed edge. Every pick is logged and graded against results in `picks_grade.md`. Parlay probability multiplies the legs (players treated as independent; legs in one game are usually positively linked), and parlay odds multiply the legs' decimal prices.

## Best parlay across the whole slate (4 legs, one per game)

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Aaron Gordon (DEN) UNDER 1.5 3-pointers made | -239 (DraftKings via ESPN) | 1.1 | 66% | 66% | -0.06 |
| Taylor Hendricks (MEM) UNDER 1.5 Assists | -238 (DraftKings via ESPN) | 1.3 | 66% | 66% | -0.06 |
| Stephon Castle (SAS) UNDER 1.5 Steals | -236 (DraftKings via ESPN) | 0.9 | 66% | 66% | -0.06 |
| Tyrese Proctor (CLE) UNDER 1.5 3-pointers made | -233 (DraftKings via ESPN) | 1.4 | 66% | 66% | -0.06 |

**Combined probability 19.0%; parlay pays 4.1x; expected profit per 1 staked -0.22.**

Safest 3-leg slate parlay: Aaron Gordon (DEN) UNDER 1.5 3-pointers made (66%); Taylor Hendricks (MEM) UNDER 1.5 Assists (66%); Stephon Castle (SAS) UNDER 1.5 Steals (66%). Combined probability 28.8%; parlay pays 2.9x; expected profit per 1 staked -0.17.

## Our model's own picks (unshrunk model probabilities)

These use the simulator's probabilities as they are, not pulled toward the book, and rank legs by the model's expected profit at DraftKings' price. **The backtest says the model has not beaten the book, so treat this as the model's opinion, not a proven edge.** Every pick is logged and graded in `picks_grade.md`, so the track record builds up.

**Best 2-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Franz Wagner (ORL) UNDER 6.5 Assists | +105 (DraftKings via ESPN) | 5.1 | 72% | 46% | +0.47 |
| Quentin Grimes (LAL) OVER 2.5 Assists | +139 (DraftKings via ESPN) | 3.1 | 60% | 39% | +0.42 |

Combined probability 42.8%; parlay pays 4.9x; expected profit per 1 staked +1.10.

**Best 3-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Franz Wagner (ORL) UNDER 6.5 Assists | +105 (DraftKings via ESPN) | 5.1 | 72% | 46% | +0.47 |
| Quentin Grimes (LAL) OVER 2.5 Assists | +139 (DraftKings via ESPN) | 3.1 | 60% | 39% | +0.42 |
| Giannis Antetokounmpo (MIA) UNDER 29.5 Points | -110 (DraftKings via ESPN) | 23.1 | 66% | 49% | +0.26 |

Combined probability 28.2%; parlay pays 9.4x; expected profit per 1 staked +1.64.

**Best 4-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Franz Wagner (ORL) UNDER 6.5 Assists | +105 (DraftKings via ESPN) | 5.1 | 72% | 46% | +0.47 |
| Quentin Grimes (LAL) OVER 2.5 Assists | +139 (DraftKings via ESPN) | 3.1 | 60% | 39% | +0.42 |
| Giannis Antetokounmpo (MIA) UNDER 29.5 Points | -110 (DraftKings via ESPN) | 23.1 | 66% | 49% | +0.26 |
| Terrence Shannon Jr. (MIN) UNDER 3.5 Rebounds | +116 (DraftKings via ESPN) | 3.2 | 58% | 43% | +0.25 |

Combined probability 16.3%; parlay pays 20.2x; expected profit per 1 staked +2.30.

Top single picks by model edge:

- Franz Wagner (ORL) UNDER 6.5 Assists: model 72% vs book 46%, EV +0.47 at +105 (projection 5.1)
- Quentin Grimes (LAL) OVER 2.5 Assists: model 60% vs book 39%, EV +0.42 at +139 (projection 3.1)
- Kris Murray (MEM) UNDER 3.5 Rebounds: model 67% vs book 45%, EV +0.41 at +109 (projection 2.7)
- Giannis Antetokounmpo (MIA) UNDER 29.5 Points: model 66% vs book 49%, EV +0.26 at -110 (projection 23.1)
- Franz Wagner (ORL) UNDER 24.5 Points: model 68% vs book 51%, EV +0.26 at -116 (projection 21.2)
- Terrence Shannon Jr. (MIN) UNDER 3.5 Rebounds: model 58% vs book 43%, EV +0.25 at +116 (projection 3.2)
- Franz Wagner (ORL) UNDER 7.5 Rebounds: model 74% vs book 56%, EV +0.25 at -147 (projection 5.7)
- Jakob Poeltl (TOR) UNDER 9.5 Rebounds: model 71% vs book 54%, EV +0.24 at -135 (projection 7.5)
- Deni Avdija (POR) OVER 5.5 Assists: model 70% vs book 53%, EV +0.23 at -131 (projection 6.4)
- Mikal Bridges (NYK) OVER 2.5 Assists: model 61% vs book 47%, EV +0.23 at +101 (projection 3.2)
- Jalen Brunson (NYK) OVER 24.5 Points: model 68% vs book 52%, EV +0.23 at -123 (projection 29.2)
- Saddiq Bey (NOP) UNDER 17.5 Points: model 64% vs book 50%, EV +0.22 at -112 (projection 15.5)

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
| Darryn Peterson (UTA) OVER 1.5 3-pointers made | -193 (DraftKings via ESPN) | 1.8 | 62% | 62% | -0.06 |
| Jordan Goodwin (PHX) UNDER 2.5 Assists | -188 (DraftKings via ESPN) | 2.2 | 61% | 61% | -0.06 |
| Collin Gillespie (PHX) UNDER 2.5 3-pointers made | -187 (DraftKings via ESPN) | 2.1 | 61% | 61% | -0.06 |

Combined probability 23.1%; parlay pays 3.6x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Darryn Peterson (UTA) OVER 1.5 3-pointers made: 62%, EV -0.06 at -193
- Jordan Goodwin (PHX) UNDER 2.5 Assists: 61%, EV -0.06 at -188
- Collin Gillespie (PHX) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -187
- Devin Booker (PHX) OVER 1.5 3-pointers made: 61%, EV -0.06 at -184
- Josh Green (UTA) UNDER 1.5 3-pointers made: 61%, EV -0.06 at -183
- Dillon Brooks (PHX) UNDER 2.5 Assists: 59%, EV -0.06 at -166
- Josh Green (UTA) UNDER 2.5 Rebounds: 57%, EV -0.06 at -159
- Jalen Green (PHX) OVER 2.5 Assists: 57%, EV -0.06 at -154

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
- Tristan da Silva (ORL) UNDER 2.5 3-pointers made: 62%, EV -0.06 at -192
- Daniss Jenkins (DET) OVER 1.5 3-pointers made: 61%, EV -0.06 at -187
- Franz Wagner (ORL) UNDER 1.5 3-pointers made: 59%, EV -0.06 at -169
- Ausar Thompson (DET) OVER 1.5 Steals: 58%, EV -0.06 at -165
- Desmond Bane (ORL) OVER 2.5 3-pointers made: 58%, EV -0.06 at -163

## ATL at NYK (game 401910056)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Dyson Daniels (ATL) UNDER 2.5 Steals | -188 (DraftKings via ESPN) | 2.3 | 61% | 61% | -0.06 |
| Jalen Johnson (ATL) UNDER 1.5 3-pointers made | -177 (DraftKings via ESPN) | 1.4 | 60% | 60% | -0.06 |
| Aaron Wiggins (ATL) OVER 1.5 3-pointers made | -167 (DraftKings via ESPN) | 2.0 | 59% | 59% | -0.06 |

Combined probability 21.5%; parlay pays 3.8x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Dyson Daniels (ATL) UNDER 2.5 Steals: 61%, EV -0.06 at -188
- Jalen Johnson (ATL) UNDER 1.5 3-pointers made: 60%, EV -0.06 at -177
- Aaron Wiggins (ATL) OVER 1.5 3-pointers made: 59%, EV -0.06 at -167
- Onyeka Okongwu (ATL) UNDER 2.5 Assists: 58%, EV -0.06 at -166
- Aaron Wiggins (ATL) OVER 1.5 Assists: 58%, EV -0.06 at -164
- Landry Shamet (NYK) UNDER 2.5 Rebounds: 58%, EV -0.06 at -162
- Onyeka Okongwu (ATL) OVER 1.5 3-pointers made: 58%, EV -0.06 at -161
- Jalen Brunson (NYK) UNDER 3.5 Rebounds: 58%, EV -0.06 at -160

## DEN at TOR (game 401910057)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Aaron Gordon (DEN) UNDER 1.5 3-pointers made | -239 (DraftKings via ESPN) | 1.1 | 66% | 66% | -0.06 |
| Scottie Barnes (TOR) OVER 0.5 3-pointers made | -227 (DraftKings via ESPN) | 1.1 | 65% | 65% | -0.06 |
| Nikola Jokic (DEN) UNDER 1.5 3-pointers made | -220 (DraftKings via ESPN) | 1.3 | 65% | 65% | -0.06 |

Combined probability 27.9%; parlay pays 3.0x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Aaron Gordon (DEN) UNDER 1.5 3-pointers made: 66%, EV -0.06 at -239
- Scottie Barnes (TOR) OVER 0.5 3-pointers made: 65%, EV -0.06 at -227
- Nikola Jokic (DEN) UNDER 1.5 3-pointers made: 65%, EV -0.06 at -220
- Cameron Johnson (DEN) OVER 1.5 3-pointers made: 60%, EV -0.06 at -181
- Ja'Kobe Walter (TOR) UNDER 1.5 Steals: 60%, EV -0.07 at -181
- DeMar DeRozan (DEN) OVER 1.5 Assists: 60%, EV -0.06 at -178
- Christian Braun (DEN) UNDER 2.5 Assists: 58%, EV -0.06 at -166
- Nikola Jokic (DEN) UNDER 1.5 Steals: 57%, EV -0.07 at -157

## NOP at POR (game 401910058)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Herbert Jones (NOP) UNDER 1.5 3-pointers made | -226 (DraftKings via ESPN) | 1.1 | 65% | 65% | -0.06 |
| Toumani Camara (POR) OVER 0.5 Steals | -225 (DraftKings via ESPN) | 1.0 | 65% | 65% | -0.06 |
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
| Rudy Gobert (MIN) UNDER 2.5 Assists | -181 (DraftKings via ESPN) | 2.4 | 60% | 60% | -0.06 |
| De'Andre Hunter (SAC) OVER 1.5 3-pointers made | -178 (DraftKings via ESPN) | 2.1 | 60% | 60% | -0.06 |
| Jaden McDaniels (MIN) UNDER 1.5 Steals | -176 (DraftKings via ESPN) | 1.3 | 60% | 60% | -0.06 |

Combined probability 21.6%; parlay pays 3.8x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Rudy Gobert (MIN) UNDER 2.5 Assists: 60%, EV -0.06 at -181
- De'Andre Hunter (SAC) OVER 1.5 3-pointers made: 60%, EV -0.06 at -178
- Jaden McDaniels (MIN) UNDER 1.5 Steals: 60%, EV -0.06 at -176
- Ayo Dosunmu (MIN) UNDER 2.5 3-pointers made: 59%, EV -0.06 at -168
- Domantas Sabonis (SAC) OVER 4.5 Assists: 57%, EV -0.06 at -156
- Ayo Dosunmu (MIN) UNDER 5.5 Assists: 57%, EV -0.06 at -156
- Terrence Shannon Jr. (MIN) OVER 3.5 Rebounds: 57%, EV -0.06 at -153
- Jaden McDaniels (MIN) OVER 5.5 Rebounds: 56%, EV -0.06 at -152
