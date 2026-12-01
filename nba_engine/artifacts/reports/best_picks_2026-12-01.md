# Best over/under picks and parlays with sportsbook lines (injury-adjusted projections, run 2026-12-01T04:26:07Z UTC)

Lines and prices are the DraftKings prop lines on the board before tip-off (from ESPN's feed, no key). **Backtest verdict: the model has earned no weight against the book on any stat** (see props_backtest.md): its disagreements with DraftKings have not beaten the book on finished games, so picks are shrunk to the book and no leg shows value. Treat the lists below as the book's own most likely outcomes, which still lose to the vig.  For each prop the model's probability for each side is compared with the book: EV is the expected profit per 1 staked at the book's price, using the model's probability (corrected by the calibration bias measured so far). Only legs with EV above 0, a model probability between 52% and 75%, and a model projection within 35% of the line are kept. **The model has not been proven to beat the market** (the market's closing line beat it on team margins), so a positive EV here is the model disagreeing with the book, not a guaranteed edge. Every pick is logged and graded against results in `picks_grade.md`. Parlay probability multiplies the legs (players treated as independent; legs in one game are usually positively linked), and parlay odds multiply the legs' decimal prices.

## Best parlay across the whole slate (4 legs, one per game)

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Day'Ron Sharpe (BKN) UNDER 0.5 3-pointers made | -315 (DraftKings via ESPN) | 0.5 | 72% | 72% | -0.06 |
| Trae Young (WAS) UNDER 1.5 Steals | -244 (DraftKings via ESPN) | 1.1 | 67% | 67% | -0.06 |
| Stephon Castle (SAS) UNDER 1.5 Steals | -237 (DraftKings via ESPN) | 1.1 | 66% | 66% | -0.06 |
| Zaccharie Risacher (DAL) UNDER 1.5 3-pointers made | -235 (DraftKings via ESPN) | 1.3 | 66% | 66% | -0.06 |

**Combined probability 20.7%; parlay pays 3.8x; expected profit per 1 staked -0.22.**

Safest 3-leg slate parlay: Day'Ron Sharpe (BKN) UNDER 0.5 3-pointers made (72%); Trae Young (WAS) UNDER 1.5 Steals (67%); Stephon Castle (SAS) UNDER 1.5 Steals (66%). Combined probability 31.4%; parlay pays 2.6x; expected profit per 1 staked -0.17.

## Our model's own picks (unshrunk model probabilities)

These use the simulator's probabilities as they are, not pulled toward the book, and rank legs by the model's expected profit at DraftKings' price. **The backtest says the model has not beaten the book, so treat this as the model's opinion, not a proven edge.** Every pick is logged and graded in `picks_grade.md`, so the track record builds up.

**Best 2-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Mikel Brown Jr. (BKN) OVER 2.5 Rebounds | +144 (DraftKings via ESPN) | 3.3 | 65% | 38% | +0.59 |
| Cameron Johnson (DEN) UNDER 15.5 Points | -107 (DraftKings via ESPN) | 12.6 | 72% | 49% | +0.40 |

Combined probability 46.9%; parlay pays 4.7x; expected profit per 1 staked +1.22.

**Best 3-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Mikel Brown Jr. (BKN) OVER 2.5 Rebounds | +144 (DraftKings via ESPN) | 3.3 | 65% | 38% | +0.59 |
| Cameron Johnson (DEN) UNDER 15.5 Points | -107 (DraftKings via ESPN) | 12.6 | 72% | 49% | +0.40 |
| Stephon Castle (SAS) UNDER 22.5 Points | -112 (DraftKings via ESPN) | 18.4 | 74% | 50% | +0.39 |

Combined probability 34.5%; parlay pays 8.9x; expected profit per 1 staked +2.08.

**Best 4-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Mikel Brown Jr. (BKN) OVER 2.5 Rebounds | +144 (DraftKings via ESPN) | 3.3 | 65% | 38% | +0.59 |
| Cameron Johnson (DEN) UNDER 15.5 Points | -107 (DraftKings via ESPN) | 12.6 | 72% | 49% | +0.40 |
| Stephon Castle (SAS) UNDER 22.5 Points | -112 (DraftKings via ESPN) | 18.4 | 74% | 50% | +0.39 |
| Saddiq Bey (NOP) OVER 15.5 Points | -107 (DraftKings via ESPN) | 20.7 | 71% | 49% | +0.37 |

Combined probability 24.4%; parlay pays 17.3x; expected profit per 1 staked +3.22.

Top single picks by model edge:

- Mikel Brown Jr. (BKN) OVER 2.5 Rebounds: model 65% vs book 38%, EV +0.59 at +144 (projection 3.3)
- Cameron Johnson (DEN) UNDER 15.5 Points: model 72% vs book 49%, EV +0.40 at -107 (projection 12.6)
- Stephon Castle (SAS) UNDER 22.5 Points: model 74% vs book 50%, EV +0.39 at -112 (projection 18.4)
- Saddiq Bey (NOP) OVER 15.5 Points: model 71% vs book 49%, EV +0.37 at -107 (projection 20.7)
- Brandon Miller (CHA) UNDER 2.5 3-pointers made: model 60% vs book 41%, EV +0.36 at +126 (projection 1.9)
- Keldon Johnson (SAS) UNDER 12.5 Points: model 71% vs book 50%, EV +0.34 at -113 (projection 10.0)
- Devin Vassell (SAS) UNDER 15.5 Points: model 69% vs book 49%, EV +0.33 at -107 (projection 12.9)
- Brandon Miller (CHA) UNDER 20.5 Points: model 72% vs book 52%, EV +0.31 at -122 (projection 14.2)
- Luke Kornet (SAS) UNDER 1.5 Assists: model 57% vs book 41%, EV +0.31 at +130 (projection 1.5)
- Sion James (CHA) OVER 2.5 Assists: model 56% vs book 40%, EV +0.30 at +132 (projection 3.0)
- Derik Queen (NOP) OVER 2.5 Assists: model 58% vs book 42%, EV +0.30 at +125 (projection 3.0)
- Mikel Brown Jr. (BKN) UNDER 3.5 Assists: model 68% vs book 49%, EV +0.30 at -111 (projection 2.8)

## WAS at CHA (game 401910061)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Trae Young (WAS) UNDER 1.5 Steals | -244 (DraftKings via ESPN) | 1.1 | 67% | 67% | -0.06 |
| Alex Sarr (WAS) UNDER 1.5 3-pointers made | -235 (DraftKings via ESPN) | 1.1 | 66% | 66% | -0.06 |
| AJ Dybantsa (WAS) UNDER 1.5 Steals | -222 (DraftKings via ESPN) | 1.0 | 65% | 65% | -0.06 |

Combined probability 28.3%; parlay pays 2.9x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Trae Young (WAS) UNDER 1.5 Steals: 67%, EV -0.06 at -244
- Alex Sarr (WAS) UNDER 1.5 3-pointers made: 66%, EV -0.06 at -235
- AJ Dybantsa (WAS) UNDER 1.5 Steals: 65%, EV -0.06 at -222
- Anthony Davis (WAS) UNDER 1.5 Steals: 64%, EV -0.06 at -213
- Christian Anderson (CHA) UNDER 1.5 3-pointers made: 62%, EV -0.06 at -199
- Trae Young (WAS) UNDER 2.5 3-pointers made: 62%, EV -0.06 at -192
- Coby White (CHA) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -189
- Moussa Diabate (CHA) OVER 1.5 Assists: 61%, EV -0.06 at -183

## DEN at DET (game 401910062)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Aaron Gordon (DEN) UNDER 1.5 3-pointers made | -221 (DraftKings via ESPN) | 1.0 | 65% | 65% | -0.06 |
| Trevon Brazile (DEN) UNDER 1.5 3-pointers made | -218 (DraftKings via ESPN) | 0.5 | 64% | 64% | -0.06 |
| Paul Reed (DET) UNDER 1.5 Steals | -218 (DraftKings via ESPN) | 1.0 | 64% | 64% | -0.06 |

Combined probability 26.8%; parlay pays 3.1x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Aaron Gordon (DEN) UNDER 1.5 3-pointers made: 65%, EV -0.06 at -221
- Trevon Brazile (DEN) UNDER 1.5 3-pointers made: 64%, EV -0.06 at -218
- Paul Reed (DET) UNDER 1.5 Steals: 64%, EV -0.06 at -218
- Paul Reed (DET) OVER 0.5 Blocks: 64%, EV -0.06 at -214
- John Collins (DET) UNDER 1.5 3-pointers made: 62%, EV -0.06 at -198
- Daniss Jenkins (DET) UNDER 1.5 Steals: 62%, EV -0.06 at -194
- Nikola Jokic (DEN) UNDER 1.5 3-pointers made: 61%, EV -0.06 at -189
- Daniss Jenkins (DET) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -189

## OKC at BKN (game 401910063)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Day'Ron Sharpe (BKN) UNDER 0.5 3-pointers made | -315 (DraftKings via ESPN) | 0.5 | 72% | 72% | -0.06 |
| Shai Gilgeous-Alexander (OKC) UNDER 1.5 Steals | -246 (DraftKings via ESPN) | 1.0 | 67% | 67% | -0.06 |
| Ajay Mitchell (OKC) UNDER 1.5 3-pointers made | -213 (DraftKings via ESPN) | 1.5 | 64% | 64% | -0.06 |

Combined probability 30.5%; parlay pays 2.7x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Day'Ron Sharpe (BKN) UNDER 0.5 3-pointers made: 72%, EV -0.06 at -315
- Shai Gilgeous-Alexander (OKC) UNDER 1.5 Steals: 67%, EV -0.06 at -246
- Ajay Mitchell (OKC) UNDER 1.5 3-pointers made: 64%, EV -0.06 at -213
- Ajay Mitchell (OKC) UNDER 1.5 Steals: 64%, EV -0.06 at -213
- Mikel Brown Jr. (BKN) UNDER 2.5 Rebounds: 62%, EV -0.06 at -192
- Egor Demin (BKN) UNDER 2.5 3-pointers made: 61%, EV -0.06 at -190
- Bennett Stirtz (OKC) UNDER 2.5 Rebounds: 61%, EV -0.06 at -188
- Mikel Brown Jr. (BKN) UNDER 2.5 3-pointers made: 60%, EV -0.06 at -177

## LAL at HOU (game 401910064)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Marcus Smart (HOU) OVER 0.5 3-pointers made | -227 (DraftKings via ESPN) | 1.2 | 65% | 65% | -0.06 |
| Tari Eason (HOU) OVER 0.5 3-pointers made | -212 (DraftKings via ESPN) | 0.9 | 64% | 64% | -0.06 |
| Fred VanVleet (HOU) OVER 0.5 Steals | -209 (DraftKings via ESPN) | 1.2 | 63% | 63% | -0.06 |

Combined probability 26.3%; parlay pays 3.1x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Marcus Smart (HOU) OVER 0.5 3-pointers made: 65%, EV -0.06 at -227
- Tari Eason (HOU) OVER 0.5 3-pointers made: 64%, EV -0.06 at -212
- Fred VanVleet (HOU) OVER 0.5 Steals: 63%, EV -0.06 at -209
- Amen Thompson (HOU) UNDER 1.5 Steals: 62%, EV -0.06 at -199
- Matisse Thybulle (LAL) UNDER 1.5 3-pointers made: 62%, EV -0.06 at -196
- Jake LaRavia (LAL) UNDER 1.5 Assists: 62%, EV -0.06 at -195
- Alperen Sengun (HOU) OVER 0.5 Steals: 62%, EV -0.06 at -196
- Tari Eason (HOU) UNDER 1.5 Assists: 62%, EV -0.06 at -194

## BOS at DAL (game 401910065)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Zaccharie Risacher (DAL) UNDER 1.5 3-pointers made | -235 (DraftKings via ESPN) | 1.3 | 66% | 66% | -0.06 |
| Jayson Tatum (BOS) UNDER 1.5 Steals | -230 (DraftKings via ESPN) | 1.0 | 65% | 65% | -0.06 |
| Derrick White (BOS) OVER 0.5 Steals | -213 (DraftKings via ESPN) | 0.9 | 64% | 64% | -0.06 |

Combined probability 27.4%; parlay pays 3.0x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Zaccharie Risacher (DAL) UNDER 1.5 3-pointers made: 66%, EV -0.06 at -235
- Jayson Tatum (BOS) UNDER 1.5 Steals: 65%, EV -0.06 at -230
- Derrick White (BOS) OVER 0.5 Steals: 64%, EV -0.06 at -213
- Kyrie Irving (DAL) UNDER 1.5 Steals: 64%, EV -0.06 at -211
- Zaccharie Risacher (DAL) UNDER 1.5 Assists: 63%, EV -0.06 at -209
- Neemias Queta (BOS) UNDER 1.5 Blocks: 62%, EV -0.06 at -195
- Cooper Flagg (DAL) UNDER 1.5 Steals: 59%, EV -0.06 at -172
- Kyrie Irving (DAL) OVER 2.5 3-pointers made: 59%, EV -0.06 at -169

## SAS at MIL (game 401910066)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Stephon Castle (SAS) UNDER 1.5 Steals | -237 (DraftKings via ESPN) | 1.1 | 66% | 66% | -0.06 |
| Nate Ament (MIL) UNDER 1.5 3-pointers made | -220 (DraftKings via ESPN) | 0.8 | 64% | 64% | -0.06 |
| Luke Kornet (SAS) UNDER 1.5 Blocks | -216 (DraftKings via ESPN) | 0.5 | 64% | 64% | -0.06 |

Combined probability 27.2%; parlay pays 3.0x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Stephon Castle (SAS) UNDER 1.5 Steals: 66%, EV -0.06 at -237
- Nate Ament (MIL) UNDER 1.5 3-pointers made: 64%, EV -0.06 at -220
- Luke Kornet (SAS) UNDER 1.5 Blocks: 64%, EV -0.06 at -216
- Kel'el Ware (MIL) UNDER 1.5 Blocks: 63%, EV -0.06 at -208
- Kel'el Ware (MIL) UNDER 1.5 3-pointers made: 61%, EV -0.06 at -184
- Luke Kornet (SAS) OVER 1.5 Assists: 59%, EV -0.06 at -171
- Keldon Johnson (SAS) OVER 0.5 3-pointers made: 59%, EV -0.06 at -171
- Brayden Burries (MIL) UNDER 3.5 Assists: 58%, EV -0.06 at -165

## NOP at SAC (game 401910067)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Saddiq Bey (NOP) OVER 1.5 3-pointers made | -172 (DraftKings via ESPN) | 2.7 | 59% | 59% | -0.06 |
| De'Andre Hunter (SAC) UNDER 2.5 3-pointers made | -168 (DraftKings via ESPN) | 2.2 | 59% | 59% | -0.06 |
| Jordan Poole (NOP) OVER 1.5 3-pointers made | -166 (DraftKings via ESPN) | 2.7 | 59% | 59% | -0.06 |

Combined probability 20.4%; parlay pays 4.0x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Saddiq Bey (NOP) OVER 1.5 3-pointers made: 59%, EV -0.06 at -172
- De'Andre Hunter (SAC) UNDER 2.5 3-pointers made: 59%, EV -0.06 at -168
- Jordan Poole (NOP) OVER 1.5 3-pointers made: 59%, EV -0.06 at -166
- Derik Queen (NOP) UNDER 2.5 Assists: 58%, EV -0.06 at -165
- Darius Acuff Jr. (SAC) UNDER 3.5 3-pointers made: 57%, EV -0.06 at -155
- Jordan Poole (NOP) OVER 2.5 Assists: 57%, EV -0.06 at -154
- Malik Monk (SAC) UNDER 1.5 3-pointers made: 56%, EV -0.06 at -149
- Jeremiah Fears (NOP) OVER 5.5 Assists: 56%, EV -0.06 at -146
