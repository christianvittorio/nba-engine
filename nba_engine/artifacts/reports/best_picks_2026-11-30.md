# Best over/under picks and parlays with sportsbook lines (injury-adjusted projections, run 2026-11-30T22:02:19Z UTC)

Lines and prices are the DraftKings prop lines on the board before tip-off (from ESPN's feed, no key). **Backtest verdict: the model has earned no weight against the book on any stat** (see props_backtest.md): its disagreements with DraftKings have not beaten the book on finished games, so picks are shrunk to the book and no leg shows value. Treat the lists below as the book's own most likely outcomes, which still lose to the vig.  For each prop the model's probability for each side is compared with the book: EV is the expected profit per 1 staked at the book's price, using the model's probability (corrected by the calibration bias measured so far). Only legs with EV above 0, a model probability between 52% and 75%, and a model projection within 35% of the line are kept. **The model has not been proven to beat the market** (the market's closing line beat it on team margins), so a positive EV here is the model disagreeing with the book, not a guaranteed edge. Every pick is logged and graded against results in `picks_grade.md`. Parlay probability multiplies the legs (players treated as independent; legs in one game are usually positively linked), and parlay odds multiply the legs' decimal prices.

## Best parlay across the whole slate (4 legs, one per game)

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Day'Ron Sharpe (BKN) UNDER 0.5 3-pointers made | -315 (DraftKings via ESPN) | 0.6 | 72% | 72% | -0.06 |
| Trae Young (WAS) OVER 0.5 Steals | -245 (DraftKings via ESPN) | 1.1 | 67% | 67% | -0.06 |
| Zaccharie Risacher (DAL) UNDER 1.5 3-pointers made | -227 (DraftKings via ESPN) | 1.3 | 65% | 65% | -0.06 |
| Marcus Smart (HOU) OVER 0.5 3-pointers made | -226 (DraftKings via ESPN) | 1.1 | 65% | 65% | -0.06 |

**Combined probability 20.2%; parlay pays 3.9x; expected profit per 1 staked -0.22.**

Safest 3-leg slate parlay: Day'Ron Sharpe (BKN) UNDER 0.5 3-pointers made (72%); Trae Young (WAS) OVER 0.5 Steals (67%); Zaccharie Risacher (DAL) UNDER 1.5 3-pointers made (65%). Combined probability 31.0%; parlay pays 2.7x; expected profit per 1 staked -0.17.

## Our model's own picks (unshrunk model probabilities)

These use the simulator's probabilities as they are, not pulled toward the book, and rank legs by the model's expected profit at DraftKings' price. **The backtest says the model has not beaten the book, so treat this as the model's opinion, not a proven edge.** Every pick is logged and graded in `picks_grade.md`, so the track record builds up.

**Best 2-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Mikel Brown Jr. (BKN) OVER 2.5 Rebounds | +140 (DraftKings via ESPN) | 3.1 | 60% | 39% | +0.45 |
| Kel'el Ware (MIL) UNDER 12.5 Points | -105 (DraftKings via ESPN) | 10.4 | 68% | 48% | +0.34 |

Combined probability 41.2%; parlay pays 4.7x; expected profit per 1 staked +0.93.

**Best 3-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Mikel Brown Jr. (BKN) OVER 2.5 Rebounds | +140 (DraftKings via ESPN) | 3.1 | 60% | 39% | +0.45 |
| Kel'el Ware (MIL) UNDER 12.5 Points | -105 (DraftKings via ESPN) | 10.4 | 68% | 48% | +0.34 |
| Naz Reid (CHA) OVER 2.5 3-pointers made | +143 (DraftKings via ESPN) | 2.8 | 53% | 39% | +0.30 |

Combined probability 22.0%; parlay pays 11.4x; expected profit per 1 staked +1.51.

**Best 4-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Mikel Brown Jr. (BKN) OVER 2.5 Rebounds | +140 (DraftKings via ESPN) | 3.1 | 60% | 39% | +0.45 |
| Kel'el Ware (MIL) UNDER 12.5 Points | -105 (DraftKings via ESPN) | 10.4 | 68% | 48% | +0.34 |
| Naz Reid (CHA) OVER 2.5 3-pointers made | +143 (DraftKings via ESPN) | 2.8 | 53% | 39% | +0.30 |
| Saddiq Bey (NOP) OVER 16.5 Points | -107 (DraftKings via ESPN) | 20.6 | 66% | 49% | +0.28 |

Combined probability 14.6%; parlay pays 22.0x; expected profit per 1 staked +2.21.

Top single picks by model edge:

- Mikel Brown Jr. (BKN) OVER 2.5 Rebounds: model 60% vs book 39%, EV +0.45 at +140 (projection 3.1)
- Kel'el Ware (MIL) UNDER 12.5 Points: model 68% vs book 48%, EV +0.34 at -105 (projection 10.4)
- Mikel Brown Jr. (BKN) UNDER 13.5 Points: model 74% vs book 52%, EV +0.32 at -125 (projection 10.6)
- Naz Reid (CHA) OVER 2.5 3-pointers made: model 53% vs book 39%, EV +0.30 at +143 (projection 2.8)
- Saddiq Bey (NOP) OVER 16.5 Points: model 66% vs book 49%, EV +0.28 at -107 (projection 20.6)
- Naz Reid (CHA) OVER 18.5 Points: model 64% vs book 48%, EV +0.27 at -102 (projection 22.1)
- Emanuel Sharp (SAC) UNDER 7.5 Points: model 62% vs book 46%, EV +0.26 at +103 (projection 6.8)
- Cooper Flagg (DAL) UNDER 6.5 Assists: model 68% vs book 51%, EV +0.25 at -118 (projection 5.3)
- Nate Ament (MIL) UNDER 7.5 Points: model 65% vs book 49%, EV +0.25 at -108 (projection 6.5)
- Quentin Grimes (LAL) OVER 2.5 Rebounds: model 57% vs book 43%, EV +0.25 at +117 (projection 2.9)
- Naz Reid (CHA) OVER 2.5 Assists: model 62% vs book 48%, EV +0.22 at -104 (projection 3.2)
- Payton Pritchard (BOS) OVER 4.5 Assists: model 60% vs book 46%, EV +0.22 at +105 (projection 5.2)

## WAS at CHA (game 401910061)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Trae Young (WAS) OVER 0.5 Steals | -245 (DraftKings via ESPN) | 1.1 | 67% | 67% | -0.06 |
| Alex Sarr (WAS) OVER 0.5 3-pointers made | -239 (DraftKings via ESPN) | 1.2 | 66% | 66% | -0.06 |
| Sion James (CHA) OVER 0.5 3-pointers made | -230 (DraftKings via ESPN) | 1.3 | 65% | 65% | -0.06 |

Combined probability 28.9%; parlay pays 2.9x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Trae Young (WAS) OVER 0.5 Steals: 67%, EV -0.06 at -245
- Alex Sarr (WAS) OVER 0.5 3-pointers made: 66%, EV -0.06 at -239
- Sion James (CHA) OVER 0.5 3-pointers made: 65%, EV -0.06 at -230
- AJ Dybantsa (WAS) UNDER 1.5 Steals: 65%, EV -0.06 at -228
- Christian Anderson (CHA) UNDER 1.5 3-pointers made: 64%, EV -0.06 at -219
- Anthony Davis (WAS) UNDER 1.5 Steals: 62%, EV -0.06 at -195
- Naz Reid (CHA) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -190
- AJ Dybantsa (WAS) UNDER 1.5 3-pointers made: 61%, EV -0.06 at -190

## DEN at DET (game 401910062)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Paul Reed (DET) OVER 0.5 Blocks | -226 (DraftKings via ESPN) | 1.0 | 65% | 65% | -0.06 |
| Aaron Gordon (DEN) UNDER 1.5 3-pointers made | -223 (DraftKings via ESPN) | 1.2 | 65% | 65% | -0.06 |
| John Collins (DET) UNDER 1.5 3-pointers made | -209 (DraftKings via ESPN) | 1.5 | 63% | 63% | -0.06 |

Combined probability 26.8%; parlay pays 3.1x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Paul Reed (DET) OVER 0.5 Blocks: 65%, EV -0.06 at -226
- Aaron Gordon (DEN) UNDER 1.5 3-pointers made: 65%, EV -0.06 at -223
- John Collins (DET) UNDER 1.5 3-pointers made: 63%, EV -0.06 at -209
- Paul Reed (DET) UNDER 1.5 Steals: 62%, EV -0.06 at -200
- Nikola Jokic (DEN) UNDER 1.5 3-pointers made: 62%, EV -0.06 at -193
- Isaiah Joe (DET) UNDER 2.5 Assists: 61%, EV -0.06 at -187
- Daniss Jenkins (DET) UNDER 1.5 Steals: 61%, EV -0.06 at -186
- Daniss Jenkins (DET) OVER 1.5 3-pointers made: 60%, EV -0.06 at -178

## OKC at BKN (game 401910063)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Day'Ron Sharpe (BKN) UNDER 0.5 3-pointers made | -315 (DraftKings via ESPN) | 0.6 | 72% | 72% | -0.06 |
| Shai Gilgeous-Alexander (OKC) UNDER 1.5 Steals | -242 (DraftKings via ESPN) | 1.0 | 66% | 66% | -0.06 |
| Ajay Mitchell (OKC) UNDER 1.5 3-pointers made | -213 (DraftKings via ESPN) | 1.4 | 64% | 64% | -0.06 |

Combined probability 30.3%; parlay pays 2.7x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Day'Ron Sharpe (BKN) UNDER 0.5 3-pointers made: 72%, EV -0.06 at -315
- Shai Gilgeous-Alexander (OKC) UNDER 1.5 Steals: 66%, EV -0.06 at -242
- Ajay Mitchell (OKC) UNDER 1.5 3-pointers made: 64%, EV -0.06 at -213
- Ajay Mitchell (OKC) UNDER 1.5 Steals: 64%, EV -0.06 at -213
- Egor Demin (BKN) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -187
- Mikel Brown Jr. (BKN) UNDER 2.5 Rebounds: 61%, EV -0.06 at -185
- Mikel Brown Jr. (BKN) UNDER 2.5 3-pointers made: 60%, EV -0.06 at -177
- Michael Porter Jr. (BKN) OVER 1.5 Assists: 59%, EV -0.06 at -173

## LAL at HOU (game 401910064)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Marcus Smart (HOU) OVER 0.5 3-pointers made | -226 (DraftKings via ESPN) | 1.1 | 65% | 65% | -0.06 |
| Quentin Grimes (LAL) UNDER 1.5 3-pointers made | -205 (DraftKings via ESPN) | 1.4 | 63% | 63% | -0.06 |
| Tari Eason (HOU) OVER 0.5 3-pointers made | -192 (DraftKings via ESPN) | 1.1 | 62% | 62% | -0.06 |

Combined probability 25.3%; parlay pays 3.3x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Marcus Smart (HOU) OVER 0.5 3-pointers made: 65%, EV -0.06 at -226
- Quentin Grimes (LAL) UNDER 1.5 3-pointers made: 63%, EV -0.06 at -205
- Tari Eason (HOU) OVER 0.5 3-pointers made: 62%, EV -0.06 at -192
- Reed Sheppard (HOU) UNDER 2.5 Assists: 62%, EV -0.06 at -192
- Amen Thompson (HOU) UNDER 1.5 Steals: 61%, EV -0.06 at -187
- Matisse Thybulle (LAL) UNDER 1.5 3-pointers made: 60%, EV -0.06 at -176
- Jabari Smith Jr. (HOU) OVER 1.5 3-pointers made: 59%, EV -0.06 at -171
- Amen Thompson (HOU) UNDER 3.5 Assists: 59%, EV -0.06 at -167

## BOS at DAL (game 401910065)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Zaccharie Risacher (DAL) UNDER 1.5 3-pointers made | -227 (DraftKings via ESPN) | 1.3 | 65% | 65% | -0.06 |
| Baylor Scheierman (BOS) UNDER 1.5 3-pointers made | -216 (DraftKings via ESPN) | 1.2 | 64% | 64% | -0.06 |
| Derrick White (BOS) OVER 0.5 Steals | -216 (DraftKings via ESPN) | 0.8 | 64% | 64% | -0.06 |

Combined probability 26.7%; parlay pays 3.1x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Zaccharie Risacher (DAL) UNDER 1.5 3-pointers made: 65%, EV -0.06 at -227
- Baylor Scheierman (BOS) UNDER 1.5 3-pointers made: 64%, EV -0.06 at -216
- Derrick White (BOS) OVER 0.5 Steals: 64%, EV -0.06 at -216
- Jayson Tatum (BOS) UNDER 1.5 Steals: 64%, EV -0.06 at -213
- Zaccharie Risacher (DAL) UNDER 1.5 Assists: 64%, EV -0.06 at -210
- Kyrie Irving (DAL) UNDER 1.5 Steals: 61%, EV -0.07 at -191
- Neemias Queta (BOS) UNDER 1.5 Blocks: 61%, EV -0.06 at -185
- Kyrie Irving (DAL) OVER 2.5 3-pointers made: 59%, EV -0.06 at -174

## SAS at MIL (game 401910066)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Stephon Castle (SAS) UNDER 1.5 Steals | -210 (DraftKings via ESPN) | 1.1 | 63% | 63% | -0.06 |
| Kel'el Ware (MIL) UNDER 1.5 3-pointers made | -198 (DraftKings via ESPN) | 1.1 | 62% | 62% | -0.06 |
| Jaime Jaquez Jr. (MIL) UNDER 1.5 3-pointers made | -197 (DraftKings via ESPN) | 1.2 | 62% | 62% | -0.06 |

Combined probability 24.6%; parlay pays 3.3x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Stephon Castle (SAS) UNDER 1.5 Steals: 63%, EV -0.06 at -210
- Kel'el Ware (MIL) UNDER 1.5 3-pointers made: 62%, EV -0.06 at -198
- Jaime Jaquez Jr. (MIL) UNDER 1.5 3-pointers made: 62%, EV -0.06 at -197
- Brayden Burries (MIL) UNDER 1.5 3-pointers made: 62%, EV -0.06 at -192
- Stephon Castle (SAS) UNDER 2.5 3-pointers made: 59%, EV -0.06 at -171
- Brayden Burries (MIL) OVER 2.5 Assists: 58%, EV -0.06 at -165
- Devin Vassell (SAS) UNDER 2.5 3-pointers made: 56%, EV -0.06 at -152
- Jaime Jaquez Jr. (MIL) OVER 2.5 Assists: 56%, EV -0.06 at -150

## NOP at SAC (game 401910067)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| De'Andre Hunter (SAC) OVER 1.5 3-pointers made | -194 (DraftKings via ESPN) | 2.2 | 62% | 62% | -0.06 |
| Jordan Poole (NOP) UNDER 2.5 3-pointers made | -172 (DraftKings via ESPN) | 2.7 | 59% | 59% | -0.06 |
| Saddiq Bey (NOP) UNDER 2.5 3-pointers made | -170 (DraftKings via ESPN) | 2.7 | 59% | 59% | -0.06 |

Combined probability 21.7%; parlay pays 3.8x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- De'Andre Hunter (SAC) OVER 1.5 3-pointers made: 62%, EV -0.06 at -194
- Jordan Poole (NOP) UNDER 2.5 3-pointers made: 59%, EV -0.06 at -172
- Saddiq Bey (NOP) UNDER 2.5 3-pointers made: 59%, EV -0.06 at -170
- Jordan Poole (NOP) UNDER 3.5 Assists: 59%, EV -0.06 at -168
- Darius Acuff Jr. (SAC) UNDER 3.5 3-pointers made: 58%, EV -0.06 at -160
- Saddiq Bey (NOP) UNDER 5.5 Rebounds: 57%, EV -0.06 at -158
- Jeremiah Fears (NOP) UNDER 5.5 Rebounds: 57%, EV -0.06 at -155
- Keegan Murray (SAC) OVER 4.5 Rebounds: 56%, EV -0.06 at -152
