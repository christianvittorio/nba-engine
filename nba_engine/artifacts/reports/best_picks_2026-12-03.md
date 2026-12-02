# Best over/under picks and parlays with sportsbook lines (injury-adjusted projections, run 2026-12-02T12:15:13Z UTC)

Lines and prices are the DraftKings prop lines on the board before tip-off (from ESPN's feed, no key). **Backtest verdict: the model has earned no weight against the book on any stat** (see props_backtest.md): its disagreements with DraftKings have not beaten the book on finished games, so picks are shrunk to the book and no leg shows value. Treat the lists below as the book's own most likely outcomes, which still lose to the vig.  For each prop the model's probability for each side is compared with the book: EV is the expected profit per 1 staked at the book's price, using the model's probability (corrected by the calibration bias measured so far). Only legs with EV above 0, a model probability between 52% and 75%, and a model projection within 35% of the line are kept. **The model has not been proven to beat the market** (the market's closing line beat it on team margins), so a positive EV here is the model disagreeing with the book, not a guaranteed edge. Every pick is logged and graded against results in `picks_grade.md`. Parlay probability multiplies the legs (players treated as independent; legs in one game are usually positively linked), and parlay odds multiply the legs' decimal prices.

## Best parlay across the whole slate (4 legs, one per game)

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Jake LaRavia (LAL) UNDER 1.5 Steals | -237 (DraftKings via ESPN) | 1.2 | 66% | 66% | -0.06 |
| Christian Braun (DEN) UNDER 1.5 Steals | -237 (DraftKings via ESPN) | 1.0 | 66% | 66% | -0.06 |
| Scottie Barnes (TOR) OVER 0.5 Blocks | -229 (DraftKings via ESPN) | 1.2 | 65% | 65% | -0.06 |
| Shai Gilgeous-Alexander (OKC) UNDER 1.5 Steals | -228 (DraftKings via ESPN) | 0.9 | 65% | 65% | -0.06 |

**Combined probability 18.5%; parlay pays 4.2x; expected profit per 1 staked -0.23.**

Safest 3-leg slate parlay: Jake LaRavia (LAL) UNDER 1.5 Steals (66%); Christian Braun (DEN) UNDER 1.5 Steals (66%); Scottie Barnes (TOR) OVER 0.5 Blocks (65%). Combined probability 28.4%; parlay pays 2.9x; expected profit per 1 staked -0.18.

## Our model's own picks (unshrunk model probabilities)

These use the simulator's probabilities as they are, not pulled toward the book, and rank legs by the model's expected profit at DraftKings' price. **The backtest says the model has not beaten the book, so treat this as the model's opinion, not a proven edge.** Every pick is logged and graded in `picks_grade.md`, so the track record builds up.

**Best 2-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Mikel Brown Jr. (BKN) UNDER 3.5 Assists | +116 (DraftKings via ESPN) | 2.7 | 70% | 43% | +0.50 |
| VJ Edgecombe (PHI) UNDER 16.5 Points | -103 (DraftKings via ESPN) | 13.3 | 73% | 48% | +0.43 |

Combined probability 50.5%; parlay pays 4.3x; expected profit per 1 staked +1.15.

**Best 3-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Mikel Brown Jr. (BKN) UNDER 3.5 Assists | +116 (DraftKings via ESPN) | 2.7 | 70% | 43% | +0.50 |
| VJ Edgecombe (PHI) UNDER 16.5 Points | -103 (DraftKings via ESPN) | 13.3 | 73% | 48% | +0.43 |
| Moussa Diabate (CHA) OVER 6.5 Points | -119 (DraftKings via ESPN) | 8.6 | 72% | 51% | +0.33 |

Combined probability 36.6%; parlay pays 7.8x; expected profit per 1 staked +1.87.

**Best 4-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Mikel Brown Jr. (BKN) UNDER 3.5 Assists | +116 (DraftKings via ESPN) | 2.7 | 70% | 43% | +0.50 |
| VJ Edgecombe (PHI) UNDER 16.5 Points | -103 (DraftKings via ESPN) | 13.3 | 73% | 48% | +0.43 |
| Moussa Diabate (CHA) OVER 6.5 Points | -119 (DraftKings via ESPN) | 8.6 | 72% | 51% | +0.33 |
| Jonathan Kuminga (MIN) OVER 2.5 Assists | +113 (DraftKings via ESPN) | 3.3 | 62% | 44% | +0.32 |

Combined probability 22.7%; parlay pays 16.7x; expected profit per 1 staked +2.79.

Top single picks by model edge:

- Mikel Brown Jr. (BKN) UNDER 3.5 Assists: model 70% vs book 43%, EV +0.50 at +116 (projection 2.7)
- VJ Edgecombe (PHI) UNDER 16.5 Points: model 73% vs book 48%, EV +0.43 at -103 (projection 13.3)
- Tyrese Maxey (PHI) UNDER 27.5 Points: model 73% vs book 49%, EV +0.40 at -110 (projection 22.8)
- Moussa Diabate (CHA) OVER 6.5 Points: model 72% vs book 51%, EV +0.33 at -119 (projection 8.6)
- Jonathan Kuminga (MIN) OVER 2.5 Assists: model 62% vs book 44%, EV +0.32 at +113 (projection 3.3)
- Domantas Sabonis (SAC) UNDER 13.5 Points: model 66% vs book 48%, EV +0.31 at -103 (projection 11.7)
- Mikel Brown Jr. (BKN) OVER 2.5 Rebounds: model 64% vs book 46%, EV +0.31 at +104 (projection 3.4)
- Kel'el Ware (MIL) UNDER 9.5 Rebounds: model 65% vs book 47%, EV +0.30 at +100 (projection 8.0)
- Kingston Flemings (ATL) UNDER 9.5 Points: model 67% vs book 49%, EV +0.29 at -109 (projection 6.8)
- Mikel Brown Jr. (BKN) UNDER 13.5 Points: model 69% vs book 50%, EV +0.29 at -114 (projection 11.3)
- Tristan da Silva (ORL) UNDER 2.5 3-pointers made: model 64% vs book 46%, EV +0.29 at +102 (projection 2.1)
- Franz Wagner (ORL) UNDER 6.5 Assists: model 61% vs book 46%, EV +0.25 at +104 (projection 5.8)

## MEM at DET (game 401910076)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| John Collins (DET) UNDER 1.5 3-pointers made | -215 (DraftKings via ESPN) | 1.5 | 64% | 64% | -0.06 |
| Ty Jerome (MEM) OVER 2.5 Rebounds | -163 (DraftKings via ESPN) | 3.2 | 58% | 58% | -0.06 |
| Cedric Coward (MEM) UNDER 3.5 Assists | -162 (DraftKings via ESPN) | 3.1 | 58% | 58% | -0.06 |

Combined probability 21.6%; parlay pays 3.8x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- John Collins (DET) UNDER 1.5 3-pointers made: 64%, EV -0.06 at -215
- Ty Jerome (MEM) OVER 2.5 Rebounds: 58%, EV -0.06 at -163
- Cedric Coward (MEM) UNDER 3.5 Assists: 58%, EV -0.06 at -162
- Jaylen Wells (MEM) OVER 2.5 Rebounds: 57%, EV -0.06 at -156
- Taylor Hendricks (MEM) UNDER 4.5 Rebounds: 57%, EV -0.06 at -155
- Cam Spencer (MEM) OVER 2.5 Rebounds: 57%, EV -0.06 at -155
- Kris Murray (MEM) UNDER 4.5 Rebounds: 57%, EV -0.06 at -154
- Cam Spencer (MEM) OVER 4.5 Assists: 57%, EV -0.06 at -154

## DEN at PHI (game 401910077)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Christian Braun (DEN) UNDER 1.5 Steals | -237 (DraftKings via ESPN) | 1.0 | 66% | 66% | -0.06 |
| Tyrese Maxey (PHI) UNDER 1.5 Steals | -226 (DraftKings via ESPN) | 1.1 | 65% | 65% | -0.06 |
| Aaron Gordon (DEN) UNDER 1.5 3-pointers made | -204 (DraftKings via ESPN) | 1.1 | 63% | 63% | -0.06 |

Combined probability 26.9%; parlay pays 3.1x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Christian Braun (DEN) UNDER 1.5 Steals: 66%, EV -0.06 at -237
- Tyrese Maxey (PHI) UNDER 1.5 Steals: 65%, EV -0.06 at -226
- Aaron Gordon (DEN) UNDER 1.5 3-pointers made: 63%, EV -0.06 at -204
- Cameron Johnson (DEN) OVER 1.5 3-pointers made: 62%, EV -0.06 at -191
- Cameron Johnson (DEN) UNDER 2.5 Assists: 60%, EV -0.06 at -181
- Aaron Gordon (DEN) UNDER 2.5 Assists: 60%, EV -0.06 at -180
- Tyrese Maxey (PHI) UNDER 3.5 Rebounds: 60%, EV -0.06 at -177
- Nikola Jokic (DEN) UNDER 1.5 3-pointers made: 59%, EV -0.06 at -167

## CHA at BOS (game 401910078)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Baylor Scheierman (BOS) UNDER 1.5 3-pointers made | -216 (DraftKings via ESPN) | 1.2 | 64% | 64% | -0.06 |
| Naz Reid (CHA) UNDER 2.5 Assists | -188 (DraftKings via ESPN) | 2.7 | 61% | 61% | -0.06 |
| Neemias Queta (BOS) UNDER 2.5 Assists | -188 (DraftKings via ESPN) | 1.9 | 61% | 61% | -0.06 |

Combined probability 24.1%; parlay pays 3.4x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Baylor Scheierman (BOS) UNDER 1.5 3-pointers made: 64%, EV -0.06 at -216
- Naz Reid (CHA) UNDER 2.5 Assists: 61%, EV -0.06 at -188
- Neemias Queta (BOS) UNDER 2.5 Assists: 61%, EV -0.06 at -188
- Moussa Diabate (CHA) OVER 1.5 Assists: 60%, EV -0.06 at -180
- Derrick White (BOS) OVER 1.5 3-pointers made: 60%, EV -0.06 at -179
- Naz Reid (CHA) UNDER 2.5 3-pointers made: 60%, EV -0.06 at -174
- Baylor Scheierman (BOS) OVER 2.5 Rebounds: 59%, EV -0.06 at -169
- Coby White (CHA) UNDER 3.5 Rebounds: 58%, EV -0.06 at -162

## ORL at DAL (game 401910079)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Zaccharie Risacher (DAL) OVER 0.5 3-pointers made | -224 (DraftKings via ESPN) | 1.2 | 65% | 65% | -0.06 |
| Anthony Black (ORL) UNDER 1.5 3-pointers made | -217 (DraftKings via ESPN) | 1.2 | 64% | 64% | -0.06 |
| Franz Wagner (ORL) UNDER 1.5 3-pointers made | -194 (DraftKings via ESPN) | 1.3 | 62% | 62% | -0.06 |

Combined probability 25.8%; parlay pays 3.2x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Zaccharie Risacher (DAL) OVER 0.5 3-pointers made: 65%, EV -0.06 at -224
- Anthony Black (ORL) UNDER 1.5 3-pointers made: 64%, EV -0.06 at -217
- Franz Wagner (ORL) UNDER 1.5 3-pointers made: 62%, EV -0.06 at -194
- Naji Marshall (DAL) OVER 0.5 3-pointers made: 61%, EV -0.06 at -183
- Wendell Carter Jr. (ORL) OVER 0.5 3-pointers made: 60%, EV -0.06 at -176
- Kyrie Irving (DAL) UNDER 3.5 3-pointers made: 60%, EV -0.06 at -176
- Desmond Bane (ORL) UNDER 3.5 3-pointers made: 58%, EV -0.06 at -165
- Wendell Carter Jr. (ORL) OVER 1.5 Assists: 58%, EV -0.06 at -163

## NYK at MIL (game 401910080)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Ryan Rollins (MIL) OVER 1.5 3-pointers made | -182 (DraftKings via ESPN) | 2.0 | 60% | 60% | -0.06 |
| Mikal Bridges (NYK) OVER 2.5 Assists | -161 (DraftKings via ESPN) | 3.6 | 58% | 58% | -0.06 |
| Kel'el Ware (MIL) UNDER 1.5 3-pointers made | -153 (DraftKings via ESPN) | 1.2 | 57% | 57% | -0.06 |

Combined probability 19.8%; parlay pays 4.2x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Ryan Rollins (MIL) OVER 1.5 3-pointers made: 60%, EV -0.06 at -182
- Ryan Rollins (MIL) OVER 3.5 Rebounds: 58%, EV -0.06 at -164
- Mikal Bridges (NYK) OVER 2.5 Assists: 58%, EV -0.06 at -161
- Kel'el Ware (MIL) UNDER 1.5 3-pointers made: 57%, EV -0.06 at -153
- Karl-Anthony Towns (NYK) OVER 1.5 3-pointers made: 56%, EV -0.06 at -152
- Tyler Herro (MIL) UNDER 4.5 Assists: 56%, EV -0.06 at -149
- Karl-Anthony Towns (NYK) UNDER 4.5 Assists: 55%, EV -0.07 at -146

## LAL at NOP (game 401910081)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Jake LaRavia (LAL) UNDER 1.5 Steals | -237 (DraftKings via ESPN) | 1.2 | 66% | 66% | -0.06 |
| Herbert Jones (NOP) UNDER 1.5 3-pointers made | -222 (DraftKings via ESPN) | 1.1 | 65% | 65% | -0.06 |
| Luka Doncic (LAL) UNDER 1.5 Steals | -195 (DraftKings via ESPN) | 1.6 | 62% | 62% | -0.06 |

Combined probability 26.4%; parlay pays 3.1x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Jake LaRavia (LAL) UNDER 1.5 Steals: 66%, EV -0.06 at -237
- Herbert Jones (NOP) UNDER 1.5 3-pointers made: 65%, EV -0.06 at -222
- Herbert Jones (NOP) UNDER 2.5 Assists: 62%, EV -0.06 at -196
- Luka Doncic (LAL) UNDER 1.5 Steals: 62%, EV -0.06 at -195
- Quentin Grimes (LAL) UNDER 1.5 3-pointers made: 61%, EV -0.06 at -188
- Matisse Thybulle (LAL) UNDER 1.5 3-pointers made: 61%, EV -0.06 at -183
- Quentin Grimes (LAL) UNDER 2.5 Assists: 59%, EV -0.06 at -173
- Jeremiah Fears (NOP) UNDER 1.5 3-pointers made: 59%, EV -0.06 at -172

## BKN at OKC (game 401910082)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Shai Gilgeous-Alexander (OKC) UNDER 1.5 Steals | -228 (DraftKings via ESPN) | 0.9 | 65% | 65% | -0.06 |
| Noah Clowney (BKN) UNDER 1.5 Assists | -208 (DraftKings via ESPN) | 1.2 | 63% | 63% | -0.06 |
| Ajay Mitchell (OKC) UNDER 1.5 Steals | -189 (DraftKings via ESPN) | 1.2 | 61% | 61% | -0.06 |

Combined probability 25.3%; parlay pays 3.3x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Shai Gilgeous-Alexander (OKC) UNDER 1.5 Steals: 65%, EV -0.06 at -228
- Noah Clowney (BKN) UNDER 1.5 Assists: 63%, EV -0.06 at -208
- Ajay Mitchell (OKC) UNDER 1.5 Steals: 61%, EV -0.06 at -189
- Michael Porter Jr. (BKN) UNDER 2.5 Assists: 61%, EV -0.06 at -185
- Shai Gilgeous-Alexander (OKC) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -184
- Egor Demin (BKN) OVER 1.5 3-pointers made: 61%, EV -0.06 at -183
- Jared McCain (OKC) UNDER 2.5 3-pointers made: 60%, EV -0.06 at -179
- Ajay Mitchell (OKC) UNDER 1.5 3-pointers made: 60%, EV -0.06 at -177

## SAC at PHX (game 401910083)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Collin Gillespie (PHX) UNDER 2.5 3-pointers made | -186 (DraftKings via ESPN) | 2.0 | 61% | 61% | -0.06 |
| Dillon Brooks (PHX) UNDER 2.5 Assists | -184 (DraftKings via ESPN) | 2.2 | 61% | 61% | -0.06 |
| Jalen Green (PHX) OVER 2.5 Assists | -177 (DraftKings via ESPN) | 3.0 | 60% | 60% | -0.06 |

Combined probability 22.2%; parlay pays 3.7x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Collin Gillespie (PHX) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -186
- Dillon Brooks (PHX) UNDER 2.5 Assists: 61%, EV -0.06 at -184
- Jalen Green (PHX) OVER 2.5 Assists: 60%, EV -0.06 at -177
- De'Andre Hunter (SAC) OVER 1.5 3-pointers made: 60%, EV -0.06 at -176
- Devin Booker (PHX) UNDER 2.5 3-pointers made: 60%, EV -0.06 at -176
- Dillon Brooks (PHX) OVER 1.5 3-pointers made: 59%, EV -0.06 at -170
- De'Andre Hunter (SAC) OVER 1.5 Assists: 59%, EV -0.06 at -167
- Jalen Green (PHX) UNDER 1.5 3-pointers made: 58%, EV -0.06 at -163

## MIN at LAC (game 401910084)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Derrick Jones Jr. (LAC) UNDER 1.5 Assists | -214 (DraftKings via ESPN) | 1.1 | 64% | 64% | -0.06 |
| Rui Hachimura (LAC) UNDER 2.5 3-pointers made | -187 (DraftKings via ESPN) | 1.6 | 61% | 61% | -0.06 |
| Jaden McDaniels (MIN) OVER 2.5 Assists | -178 (DraftKings via ESPN) | 3.5 | 60% | 60% | -0.06 |

Combined probability 23.4%; parlay pays 3.5x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Derrick Jones Jr. (LAC) UNDER 1.5 Assists: 64%, EV -0.06 at -214
- Rui Hachimura (LAC) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -187
- Jaden McDaniels (MIN) OVER 2.5 Assists: 60%, EV -0.06 at -178
- Brook Lopez (LAC) UNDER 1.5 3-pointers made: 60%, EV -0.06 at -176
- Ayo Dosunmu (MIN) UNDER 2.5 3-pointers made: 59%, EV -0.06 at -167
- Bones Hyland (MIN) UNDER 2.5 3-pointers made: 58%, EV -0.06 at -161
- Jonathan Kuminga (MIN) UNDER 1.5 3-pointers made: 58%, EV -0.06 at -159
- Brandon Ingram (LAC) UNDER 5.5 Rebounds: 56%, EV -0.06 at -151

## IND at ATL (game 401910085)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Onyeka Okongwu (ATL) OVER 1.5 3-pointers made | -183 (DraftKings via ESPN) | 1.8 | 61% | 61% | -0.06 |
| Ivica Zubac (IND) UNDER 2.5 Assists | -179 (DraftKings via ESPN) | 1.9 | 60% | 60% | -0.06 |
| Nickeil Alexander-Walker (ATL) OVER 2.5 Rebounds | -175 (DraftKings via ESPN) | 3.3 | 60% | 60% | -0.06 |

Combined probability 21.7%; parlay pays 3.8x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Onyeka Okongwu (ATL) OVER 1.5 3-pointers made: 61%, EV -0.06 at -183
- Ivica Zubac (IND) UNDER 2.5 Assists: 60%, EV -0.06 at -179
- Nickeil Alexander-Walker (ATL) OVER 2.5 Rebounds: 60%, EV -0.06 at -175
- Obi Toppin (IND) UNDER 1.5 3-pointers made: 59%, EV -0.06 at -167
- Luguentz Dort (ATL) UNDER 3.5 Rebounds: 58%, EV -0.06 at -162
- Kingston Flemings (ATL) UNDER 3.5 Rebounds: 57%, EV -0.06 at -153
- Obi Toppin (IND) OVER 3.5 Rebounds: 56%, EV -0.06 at -147
- Kelly Oubre Jr. (IND) UNDER 1.5 3-pointers made: 56%, EV -0.06 at -146

## TOR at SAS (game 401910088)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Scottie Barnes (TOR) OVER 0.5 Blocks | -229 (DraftKings via ESPN) | 1.2 | 65% | 65% | -0.06 |
| Allen Graves (TOR) UNDER 1.5 3-pointers made | -190 (DraftKings via ESPN) | 1.3 | 61% | 61% | -0.06 |
| Ja'Kobe Walter (TOR) OVER 1.5 Assists | -187 (DraftKings via ESPN) | 2.3 | 61% | 61% | -0.06 |

Combined probability 24.5%; parlay pays 3.4x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Scottie Barnes (TOR) OVER 0.5 Blocks: 65%, EV -0.06 at -229
- Scottie Barnes (TOR) OVER 0.5 3-pointers made: 64%, EV -0.06 at -213
- Allen Graves (TOR) UNDER 1.5 3-pointers made: 61%, EV -0.06 at -190
- Ja'Kobe Walter (TOR) OVER 1.5 Assists: 61%, EV -0.06 at -187
- Scottie Barnes (TOR) UNDER 1.5 Steals: 60%, EV -0.06 at -175
- Devin Vassell (SAS) UNDER 4.5 Rebounds: 58%, EV -0.06 at -162
- Ja'Kobe Walter (TOR) UNDER 2.5 3-pointers made: 56%, EV -0.06 at -152
- Allen Graves (TOR) OVER 4.5 Rebounds: 56%, EV -0.06 at -152
