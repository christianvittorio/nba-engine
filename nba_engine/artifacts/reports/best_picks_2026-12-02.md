# Best over/under picks and parlays with sportsbook lines (injury-adjusted projections, run 2026-12-02T17:18:20Z UTC)

Lines and prices are the DraftKings prop lines on the board before tip-off (from ESPN's feed, no key). **Backtest verdict: the model has earned no weight against the book on any stat** (see props_backtest.md): its disagreements with DraftKings have not beaten the book on finished games, so picks are shrunk to the book and no leg shows value. Treat the lists below as the book's own most likely outcomes, which still lose to the vig.  For each prop the model's probability for each side is compared with the book: EV is the expected profit per 1 staked at the book's price, using the model's probability (corrected by the calibration bias measured so far). Only legs with EV above 0, a model probability between 52% and 75%, and a model projection within 35% of the line are kept. **The model has not been proven to beat the market** (the market's closing line beat it on team margins), so a positive EV here is the model disagreeing with the book, not a guaranteed edge. Every pick is logged and graded against results in `picks_grade.md`. Parlay probability multiplies the legs (players treated as independent; legs in one game are usually positively linked), and parlay odds multiply the legs' decimal prices.

## Best parlay across the whole slate (4 legs, one per game)

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Christian Braun (DEN) UNDER 1.5 Steals | -246 (DraftKings via ESPN) | 1.0 | 67% | 67% | -0.06 |
| Jayson Tatum (BOS) UNDER 1.5 Steals | -242 (DraftKings via ESPN) | 1.0 | 66% | 66% | -0.06 |
| John Collins (DET) UNDER 1.5 Assists | -239 (DraftKings via ESPN) | 1.1 | 66% | 66% | -0.06 |
| Desmond Bane (ORL) UNDER 1.5 Steals | -237 (DraftKings via ESPN) | 1.1 | 66% | 66% | -0.06 |

**Combined probability 19.3%; parlay pays 4.0x; expected profit per 1 staked -0.22.**

Safest 3-leg slate parlay: Christian Braun (DEN) UNDER 1.5 Steals (67%); Jayson Tatum (BOS) UNDER 1.5 Steals (66%); John Collins (DET) UNDER 1.5 Assists (66%). Combined probability 29.3%; parlay pays 2.8x; expected profit per 1 staked -0.17.

## Our model's own picks (unshrunk model probabilities)

These use the simulator's probabilities as they are, not pulled toward the book, and rank legs by the model's expected profit at DraftKings' price. **The backtest says the model has not beaten the book, so treat this as the model's opinion, not a proven edge.** Every pick is logged and graded in `picks_grade.md`, so the track record builds up.

**Best 2-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Mikel Brown Jr. (BKN) UNDER 3.5 Assists | +116 (DraftKings via ESPN) | 2.7 | 70% | 43% | +0.50 |
| Moussa Diabate (CHA) OVER 6.5 Points | -110 (DraftKings via ESPN) | 8.6 | 72% | 49% | +0.38 |

Combined probability 50.4%; parlay pays 4.1x; expected profit per 1 staked +1.08.

**Best 3-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Mikel Brown Jr. (BKN) UNDER 3.5 Assists | +116 (DraftKings via ESPN) | 2.7 | 70% | 43% | +0.50 |
| Moussa Diabate (CHA) OVER 6.5 Points | -110 (DraftKings via ESPN) | 8.6 | 72% | 49% | +0.38 |
| Tyrese Maxey (PHI) UNDER 27.5 Points | -121 (DraftKings via ESPN) | 22.8 | 73% | 52% | +0.34 |

Combined probability 36.8%; parlay pays 7.5x; expected profit per 1 staked +1.77.

**Best 4-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Mikel Brown Jr. (BKN) UNDER 3.5 Assists | +116 (DraftKings via ESPN) | 2.7 | 70% | 43% | +0.50 |
| Moussa Diabate (CHA) OVER 6.5 Points | -110 (DraftKings via ESPN) | 8.6 | 72% | 49% | +0.38 |
| Tyrese Maxey (PHI) UNDER 27.5 Points | -121 (DraftKings via ESPN) | 22.8 | 73% | 52% | +0.34 |
| Kel'el Ware (MIL) UNDER 13.5 Points | -112 (DraftKings via ESPN) | 11.2 | 70% | 50% | +0.33 |

Combined probability 25.9%; parlay pays 14.3x; expected profit per 1 staked +2.69.

Top single picks by model edge:

- Mikel Brown Jr. (BKN) UNDER 3.5 Assists: model 70% vs book 43%, EV +0.50 at +116 (projection 2.7)
- Moussa Diabate (CHA) OVER 6.5 Points: model 72% vs book 49%, EV +0.38 at -110 (projection 8.6)
- Mikel Brown Jr. (BKN) OVER 2.5 Rebounds: model 64% vs book 44%, EV +0.35 at +111 (projection 3.4)
- Tyrese Maxey (PHI) UNDER 27.5 Points: model 73% vs book 52%, EV +0.34 at -121 (projection 22.8)
- Kel'el Ware (MIL) UNDER 13.5 Points: model 70% vs book 50%, EV +0.33 at -112 (projection 11.2)
- Jonathan Kuminga (MIN) OVER 2.5 Assists: model 62% vs book 44%, EV +0.32 at +113 (projection 3.3)
- Tristan da Silva (ORL) UNDER 2.5 3-pointers made: model 64% vs book 46%, EV +0.29 at +102 (projection 2.1)
- Domantas Sabonis (SAC) UNDER 4.5 Assists: model 65% vs book 48%, EV +0.28 at -104 (projection 3.7)
- Max Christie (DAL) UNDER 1.5 3-pointers made: model 69% vs book 51%, EV +0.27 at -121 (projection 1.1)
- Kingston Flemings (ATL) UNDER 9.5 Points: model 67% vs book 50%, EV +0.26 at -114 (projection 6.8)
- Devin Vassell (SAS) OVER 2.5 Assists: model 62% vs book 46%, EV +0.26 at +102 (projection 3.3)
- Mikel Brown Jr. (BKN) UNDER 13.5 Points: model 69% vs book 51%, EV +0.26 at -120 (projection 11.3)

## MEM at DET (game 401910076)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| John Collins (DET) UNDER 1.5 Assists | -239 (DraftKings via ESPN) | 1.1 | 66% | 66% | -0.06 |
| Daniss Jenkins (DET) UNDER 1.5 Steals | -191 (DraftKings via ESPN) | 1.1 | 61% | 61% | -0.06 |
| Ausar Thompson (DET) OVER 1.5 Steals | -172 (DraftKings via ESPN) | 1.9 | 59% | 59% | -0.06 |

Combined probability 24.1%; parlay pays 3.4x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- John Collins (DET) UNDER 1.5 Assists: 66%, EV -0.06 at -239
- John Collins (DET) UNDER 1.5 3-pointers made: 65%, EV -0.06 at -220
- Daniss Jenkins (DET) UNDER 1.5 Steals: 61%, EV -0.06 at -191
- Ausar Thompson (DET) OVER 1.5 Steals: 59%, EV -0.06 at -172
- Ty Jerome (MEM) OVER 2.5 Rebounds: 59%, EV -0.06 at -171
- Cam Spencer (MEM) OVER 2.5 Rebounds: 58%, EV -0.06 at -160
- Cedric Coward (MEM) UNDER 3.5 Assists: 57%, EV -0.06 at -158
- Jaylen Wells (MEM) OVER 2.5 Rebounds: 57%, EV -0.06 at -156

## DEN at PHI (game 401910077)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Christian Braun (DEN) UNDER 1.5 Steals | -246 (DraftKings via ESPN) | 1.0 | 67% | 67% | -0.06 |
| Tyrese Maxey (PHI) UNDER 1.5 Steals | -227 (DraftKings via ESPN) | 1.1 | 65% | 65% | -0.06 |
| Aaron Gordon (DEN) UNDER 1.5 3-pointers made | -202 (DraftKings via ESPN) | 1.1 | 63% | 63% | -0.06 |

Combined probability 27.2%; parlay pays 3.0x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Christian Braun (DEN) UNDER 1.5 Steals: 67%, EV -0.06 at -246
- Tyrese Maxey (PHI) UNDER 1.5 Steals: 65%, EV -0.06 at -227
- Aaron Gordon (DEN) UNDER 1.5 3-pointers made: 63%, EV -0.06 at -202
- Cameron Johnson (DEN) OVER 1.5 3-pointers made: 62%, EV -0.06 at -191
- Aaron Gordon (DEN) UNDER 2.5 Assists: 60%, EV -0.06 at -181
- Tyrese Maxey (PHI) UNDER 3.5 Rebounds: 60%, EV -0.06 at -175
- Cameron Johnson (DEN) UNDER 2.5 Assists: 59%, EV -0.06 at -174
- Nikola Jokic (DEN) UNDER 1.5 Steals: 58%, EV -0.07 at -164

## CHA at BOS (game 401910078)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Jayson Tatum (BOS) UNDER 1.5 Steals | -242 (DraftKings via ESPN) | 1.0 | 66% | 66% | -0.06 |
| Derrick White (BOS) OVER 0.5 Steals | -224 (DraftKings via ESPN) | 1.0 | 65% | 65% | -0.06 |
| Baylor Scheierman (BOS) UNDER 1.5 3-pointers made | -218 (DraftKings via ESPN) | 1.2 | 64% | 64% | -0.06 |

Combined probability 27.7%; parlay pays 3.0x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Jayson Tatum (BOS) UNDER 1.5 Steals: 66%, EV -0.06 at -242
- Derrick White (BOS) OVER 0.5 Steals: 65%, EV -0.06 at -224
- Baylor Scheierman (BOS) UNDER 1.5 3-pointers made: 64%, EV -0.06 at -218
- Naz Reid (CHA) UNDER 2.5 3-pointers made: 60%, EV -0.06 at -177
- Jayson Tatum (BOS) OVER 2.5 3-pointers made: 60%, EV -0.06 at -176
- Christian Anderson (CHA) UNDER 3.5 Assists: 59%, EV -0.06 at -172
- Moussa Diabate (CHA) OVER 1.5 Assists: 59%, EV -0.06 at -172
- Derrick White (BOS) UNDER 3.5 Rebounds: 59%, EV -0.06 at -170

## ORL at DAL (game 401910079)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Desmond Bane (ORL) UNDER 1.5 Steals | -237 (DraftKings via ESPN) | 1.1 | 66% | 66% | -0.06 |
| Kyrie Irving (DAL) UNDER 1.5 Steals | -231 (DraftKings via ESPN) | 1.0 | 65% | 65% | -0.06 |
| Zaccharie Risacher (DAL) OVER 0.5 3-pointers made | -224 (DraftKings via ESPN) | 1.2 | 65% | 65% | -0.06 |

Combined probability 28.0%; parlay pays 2.9x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Desmond Bane (ORL) UNDER 1.5 Steals: 66%, EV -0.06 at -237
- Kyrie Irving (DAL) UNDER 1.5 Steals: 65%, EV -0.06 at -231
- Zaccharie Risacher (DAL) OVER 0.5 3-pointers made: 65%, EV -0.06 at -224
- Anthony Black (ORL) UNDER 1.5 3-pointers made: 63%, EV -0.06 at -208
- Franz Wagner (ORL) UNDER 1.5 3-pointers made: 62%, EV -0.06 at -198
- Naji Marshall (DAL) OVER 0.5 3-pointers made: 60%, EV -0.06 at -179
- Wendell Carter Jr. (ORL) OVER 0.5 3-pointers made: 60%, EV -0.06 at -177
- Anthony Black (ORL) UNDER 1.5 Steals: 59%, EV -0.06 at -170

## NYK at MIL (game 401910080)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Ryan Rollins (MIL) OVER 1.5 3-pointers made | -193 (DraftKings via ESPN) | 2.0 | 62% | 62% | -0.06 |
| Mikal Bridges (NYK) OVER 2.5 Assists | -156 (DraftKings via ESPN) | 3.4 | 57% | 57% | -0.06 |
| Kel'el Ware (MIL) UNDER 1.5 3-pointers made | -149 (DraftKings via ESPN) | 1.2 | 56% | 56% | -0.06 |

Combined probability 19.7%; parlay pays 4.2x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Ryan Rollins (MIL) OVER 1.5 3-pointers made: 62%, EV -0.06 at -193
- Ryan Rollins (MIL) UNDER 1.5 Steals: 57%, EV -0.06 at -159
- Mikal Bridges (NYK) OVER 2.5 Assists: 57%, EV -0.06 at -156
- Kel'el Ware (MIL) UNDER 1.5 3-pointers made: 56%, EV -0.06 at -149
- Kyle Kuzma (MIL) UNDER 2.5 Assists: 56%, EV -0.06 at -147
- Karl-Anthony Towns (NYK) UNDER 4.5 Assists: 56%, EV -0.06 at -146
- Karl-Anthony Towns (NYK) OVER 1.5 3-pointers made: 55%, EV -0.07 at -146
- Mikal Bridges (NYK) UNDER 1.5 3-pointers made: 55%, EV -0.06 at -143

## LAL at NOP (game 401910081)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Jake LaRavia (LAL) UNDER 1.5 Steals | -237 (DraftKings via ESPN) | 1.2 | 66% | 66% | -0.06 |
| Herbert Jones (NOP) UNDER 1.5 3-pointers made | -236 (DraftKings via ESPN) | 1.1 | 66% | 66% | -0.06 |
| Sandro Mamukelashvili (LAL) UNDER 1.5 3-pointers made | -207 (DraftKings via ESPN) | 1.3 | 63% | 63% | -0.06 |

Combined probability 27.5%; parlay pays 3.0x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Jake LaRavia (LAL) UNDER 1.5 Steals: 66%, EV -0.06 at -237
- Herbert Jones (NOP) UNDER 1.5 3-pointers made: 66%, EV -0.06 at -236
- Sandro Mamukelashvili (LAL) UNDER 1.5 3-pointers made: 63%, EV -0.06 at -207
- Luka Doncic (LAL) UNDER 1.5 Steals: 62%, EV -0.06 at -195
- Matisse Thybulle (LAL) UNDER 1.5 3-pointers made: 61%, EV -0.06 at -186
- Herbert Jones (NOP) UNDER 2.5 Assists: 61%, EV -0.06 at -185
- Quentin Grimes (LAL) UNDER 1.5 3-pointers made: 60%, EV -0.06 at -179
- Jeremiah Fears (NOP) UNDER 1.5 3-pointers made: 59%, EV -0.06 at -172

## BKN at OKC (game 401910082)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Shai Gilgeous-Alexander (OKC) UNDER 1.5 Steals | -228 (DraftKings via ESPN) | 0.9 | 65% | 65% | -0.06 |
| Ajay Mitchell (OKC) UNDER 1.5 Steals | -197 (DraftKings via ESPN) | 1.2 | 62% | 62% | -0.06 |
| Egor Demin (BKN) OVER 1.5 3-pointers made | -186 (DraftKings via ESPN) | 1.7 | 61% | 61% | -0.06 |

Combined probability 24.7%; parlay pays 3.3x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Shai Gilgeous-Alexander (OKC) UNDER 1.5 Steals: 65%, EV -0.06 at -228
- Ajay Mitchell (OKC) UNDER 1.5 Steals: 62%, EV -0.06 at -197
- Egor Demin (BKN) OVER 1.5 3-pointers made: 61%, EV -0.06 at -186
- Shai Gilgeous-Alexander (OKC) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -183
- Ajay Mitchell (OKC) UNDER 1.5 3-pointers made: 61%, EV -0.06 at -183
- Keon Ellis (BKN) OVER 0.5 3-pointers made: 60%, EV -0.06 at -181
- Michael Porter Jr. (BKN) UNDER 2.5 Assists: 60%, EV -0.06 at -178
- Jared McCain (OKC) OVER 2.5 Rebounds: 59%, EV -0.06 at -171

## SAC at PHX (game 401910083)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Collin Gillespie (PHX) OVER 1.5 3-pointers made | -194 (DraftKings via ESPN) | 2.0 | 62% | 62% | -0.06 |
| Dillon Brooks (PHX) UNDER 2.5 Assists | -186 (DraftKings via ESPN) | 2.2 | 61% | 61% | -0.06 |
| Devin Booker (PHX) UNDER 2.5 3-pointers made | -181 (DraftKings via ESPN) | 2.3 | 60% | 60% | -0.06 |

Combined probability 22.8%; parlay pays 3.6x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Collin Gillespie (PHX) OVER 1.5 3-pointers made: 62%, EV -0.06 at -194
- Dillon Brooks (PHX) UNDER 2.5 Assists: 61%, EV -0.06 at -186
- Devin Booker (PHX) UNDER 2.5 3-pointers made: 60%, EV -0.06 at -181
- De'Andre Hunter (SAC) OVER 1.5 3-pointers made: 60%, EV -0.06 at -176
- Jalen Green (PHX) OVER 2.5 Assists: 60%, EV -0.06 at -174
- Jalen Green (PHX) UNDER 1.5 3-pointers made: 59%, EV -0.06 at -174
- De'Andre Hunter (SAC) OVER 1.5 Assists: 58%, EV -0.06 at -164
- Dillon Brooks (PHX) OVER 1.5 3-pointers made: 57%, EV -0.06 at -156

## MIN at LAC (game 401910084)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Derrick Jones Jr. (LAC) UNDER 1.5 Assists | -225 (DraftKings via ESPN) | 1.1 | 65% | 65% | -0.06 |
| Rudy Gobert (MIN) UNDER 1.5 Blocks | -197 (DraftKings via ESPN) | 1.1 | 62% | 62% | -0.06 |
| Rui Hachimura (LAC) UNDER 2.5 3-pointers made | -195 (DraftKings via ESPN) | 1.6 | 62% | 62% | -0.06 |

Combined probability 25.0%; parlay pays 3.3x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Derrick Jones Jr. (LAC) UNDER 1.5 Assists: 65%, EV -0.06 at -225
- Rudy Gobert (MIN) UNDER 1.5 Blocks: 62%, EV -0.06 at -197
- Rui Hachimura (LAC) UNDER 2.5 3-pointers made: 62%, EV -0.06 at -195
- Jaden McDaniels (MIN) UNDER 1.5 Steals: 62%, EV -0.06 at -196
- Brook Lopez (LAC) UNDER 1.5 3-pointers made: 61%, EV -0.06 at -183
- Ayo Dosunmu (MIN) UNDER 1.5 Steals: 60%, EV -0.06 at -175
- Jaden McDaniels (MIN) UNDER 3.5 Assists: 59%, EV -0.06 at -174
- Ayo Dosunmu (MIN) UNDER 2.5 3-pointers made: 59%, EV -0.06 at -167

## IND at ATL (game 401910085)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Onyeka Okongwu (ATL) UNDER 1.5 Blocks | -227 (DraftKings via ESPN) | 0.9 | 65% | 65% | -0.06 |
| Jalen Johnson (ATL) UNDER 1.5 Steals | -226 (DraftKings via ESPN) | 1.0 | 65% | 65% | -0.06 |
| Ivica Zubac (IND) UNDER 2.5 Assists | -180 (DraftKings via ESPN) | 1.9 | 60% | 60% | -0.06 |

Combined probability 25.5%; parlay pays 3.2x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Onyeka Okongwu (ATL) UNDER 1.5 Blocks: 65%, EV -0.06 at -227
- Jalen Johnson (ATL) UNDER 1.5 Steals: 65%, EV -0.06 at -226
- Ivica Zubac (IND) UNDER 2.5 Assists: 60%, EV -0.06 at -180
- Onyeka Okongwu (ATL) OVER 1.5 3-pointers made: 60%, EV -0.06 at -175
- Nickeil Alexander-Walker (ATL) UNDER 3.5 Rebounds: 59%, EV -0.06 at -171
- Obi Toppin (IND) UNDER 1.5 3-pointers made: 59%, EV -0.06 at -168
- Aaron Nesmith (IND) OVER 3.5 Rebounds: 59%, EV -0.06 at -168
- Dyson Daniels (ATL) UNDER 2.5 Steals: 58%, EV -0.07 at -164

## TOR at SAS (game 401910088)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Scottie Barnes (TOR) OVER 0.5 Blocks | -225 (DraftKings via ESPN) | 1.2 | 65% | 65% | -0.06 |
| Immanuel Quickley (TOR) OVER 0.5 Steals | -198 (DraftKings via ESPN) | 1.0 | 62% | 62% | -0.06 |
| Ja'Kobe Walter (TOR) OVER 1.5 Assists | -195 (DraftKings via ESPN) | 2.3 | 62% | 62% | -0.06 |

Combined probability 25.0%; parlay pays 3.3x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Scottie Barnes (TOR) OVER 0.5 Blocks: 65%, EV -0.06 at -225
- Scottie Barnes (TOR) OVER 0.5 3-pointers made: 64%, EV -0.06 at -213
- Scottie Barnes (TOR) UNDER 1.5 Steals: 63%, EV -0.06 at -203
- Immanuel Quickley (TOR) OVER 0.5 Steals: 62%, EV -0.06 at -198
- Ja'Kobe Walter (TOR) OVER 1.5 Assists: 62%, EV -0.06 at -195
- Allen Graves (TOR) UNDER 1.5 3-pointers made: 61%, EV -0.06 at -190
- Ja'Kobe Walter (TOR) UNDER 1.5 Steals: 61%, EV -0.06 at -187
- Devin Vassell (SAS) UNDER 1.5 Steals: 60%, EV -0.06 at -182
