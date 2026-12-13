# Best over/under picks and parlays with sportsbook lines (injury-adjusted projections, run 2026-12-07T22:34:01Z UTC)

Lines and prices are the DraftKings prop lines on the board before tip-off (from ESPN's feed, no key). **Backtest verdict: the model has earned no weight against the book on any stat** (see props_backtest.md): its disagreements with DraftKings have not beaten the book on finished games, so picks are shrunk to the book and no leg shows value. Treat the lists below as the book's own most likely outcomes, which still lose to the vig.  For each prop the model's probability for each side is compared with the book: EV is the expected profit per 1 staked at the book's price, using the model's probability (corrected by the calibration bias measured so far). Only legs with EV above 0, a model probability between 52% and 75%, and a model projection within 35% of the line are kept. **The model has not been proven to beat the market** (the market's closing line beat it on team margins), so a positive EV here is the model disagreeing with the book, not a guaranteed edge. Every pick is logged and graded against results in `picks_grade.md`. Parlay probability multiplies the legs (players treated as independent; legs in one game are usually positively linked), and parlay odds multiply the legs' decimal prices.

## Best parlay across the whole slate (4 legs, one per game)

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Day'Ron Sharpe (BKN) UNDER 0.5 3-pointers made | -284 (DraftKings via ESPN) | 0.5 | 70% | 70% | -0.06 |
| Yaxel Lendeborg (GSW) OVER 0.5 Steals | -244 (DraftKings via ESPN) | 1.1 | 67% | 67% | -0.06 |
| Bam Adebayo (MIA) UNDER 1.5 3-pointers made | -202 (DraftKings via ESPN) | 1.4 | 63% | 63% | -0.06 |

**Combined probability 29.1%; parlay pays 2.8x; expected profit per 1 staked -0.17.**

Safest 3-leg slate parlay: Day'Ron Sharpe (BKN) UNDER 0.5 3-pointers made (70%); Yaxel Lendeborg (GSW) OVER 0.5 Steals (67%); Bam Adebayo (MIA) UNDER 1.5 3-pointers made (63%). Combined probability 29.1%; parlay pays 2.8x; expected profit per 1 staked -0.17.

## Our model's own picks (unshrunk model probabilities)

These use the simulator's probabilities as they are, not pulled toward the book, and rank legs by the model's expected profit at DraftKings' price. **The backtest says the model has not beaten the book, so treat this as the model's opinion, not a proven edge.** Every pick is logged and graded in `picks_grade.md`, so the track record builds up.

**Best 2-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Andrew Nembhard (IND) OVER 6.5 Assists | +106 (DraftKings via ESPN) | 7.9 | 67% | 45% | +0.38 |
| Mikel Brown Jr. (BKN) UNDER 15.5 Points | -119 (DraftKings via ESPN) | 12.9 | 69% | 51% | +0.26 |

Combined probability 45.9%; parlay pays 3.8x; expected profit per 1 staked +0.74.

**Best 3-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Andrew Nembhard (IND) OVER 6.5 Assists | +106 (DraftKings via ESPN) | 7.9 | 67% | 45% | +0.38 |
| Mikel Brown Jr. (BKN) UNDER 15.5 Points | -119 (DraftKings via ESPN) | 12.9 | 69% | 51% | +0.26 |
| Zion Williamson (NOP) UNDER 20.5 Points | -108 (DraftKings via ESPN) | 16.1 | 65% | 49% | +0.26 |

Combined probability 29.9%; parlay pays 7.3x; expected profit per 1 staked +1.18.

Top single picks by model edge:

- Andrew Nembhard (IND) OVER 6.5 Assists: model 67% vs book 45%, EV +0.38 at +106 (projection 7.9)
- Bam Adebayo (MIA) UNDER 22.5 Points: model 70% vs book 50%, EV +0.31 at -115 (projection 19.0)
- Mikel Brown Jr. (BKN) UNDER 15.5 Points: model 69% vs book 51%, EV +0.26 at -119 (projection 12.9)
- Zion Williamson (NOP) UNDER 20.5 Points: model 65% vs book 49%, EV +0.26 at -108 (projection 16.1)
- Jeremiah Fears (NOP) UNDER 6.5 Assists: model 73% vs book 56%, EV +0.22 at -150 (projection 5.0)
- Ivica Zubac (IND) UNDER 10.5 Rebounds: model 64% vs book 50%, EV +0.21 at -114 (projection 8.9)
- Brandin Podziemski (GSW) OVER 3.5 Assists: model 64% vs book 50%, EV +0.21 at -114 (projection 4.5)
- Brandin Podziemski (GSW) OVER 15.5 Points: model 65% vs book 51%, EV +0.20 at -118 (projection 19.1)
- Trey Murphy III (NOP) UNDER 17.5 Points: model 63% vs book 51%, EV +0.18 at -116 (projection 13.7)
- Egor Demin (BKN) UNDER 9.5 Points: model 60% vs book 48%, EV +0.17 at -104 (projection 8.8)
- Julius Randle (BKN) UNDER 22.5 Points: model 61% vs book 49%, EV +0.17 at -107 (projection 20.8)
- Saddiq Bey (NOP) OVER 4.5 Rebounds: model 54% vs book 43%, EV +0.17 at +116 (projection 4.8)

## MIA at IND (game 401937103)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Bam Adebayo (MIA) UNDER 1.5 3-pointers made | -202 (DraftKings via ESPN) | 1.4 | 63% | 63% | -0.06 |
| Obi Toppin (IND) UNDER 1.5 3-pointers made | -184 (DraftKings via ESPN) | 1.4 | 61% | 61% | -0.06 |
| Ivica Zubac (IND) OVER 1.5 Assists | -173 (DraftKings via ESPN) | 2.0 | 59% | 59% | -0.06 |

Combined probability 22.7%; parlay pays 3.6x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Bam Adebayo (MIA) UNDER 1.5 3-pointers made: 63%, EV -0.06 at -202
- Obi Toppin (IND) UNDER 1.5 3-pointers made: 61%, EV -0.06 at -184
- Ivica Zubac (IND) OVER 1.5 Assists: 59%, EV -0.06 at -173
- Andrew Nembhard (IND) OVER 1.5 3-pointers made: 58%, EV -0.06 at -165
- Aaron Nesmith (IND) OVER 1.5 Assists: 58%, EV -0.06 at -161
- Aaron Nesmith (IND) OVER 1.5 3-pointers made: 58%, EV -0.06 at -160
- Kelly Oubre Jr. (IND) OVER 3.5 Rebounds: 57%, EV -0.06 at -158
- Bam Adebayo (MIA) UNDER 4.5 Assists: 57%, EV -0.06 at -154

## BKN at CHI (game 401937105)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Day'Ron Sharpe (BKN) UNDER 0.5 3-pointers made | -284 (DraftKings via ESPN) | 0.5 | 70% | 70% | -0.06 |
| Isaac Okoro (CHI) UNDER 1.5 3-pointers made | -197 (DraftKings via ESPN) | 1.1 | 62% | 62% | -0.06 |
| Jalen Smith (CHI) UNDER 2.5 Assists | -175 (DraftKings via ESPN) | 2.0 | 60% | 60% | -0.06 |

Combined probability 25.8%; parlay pays 3.2x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Day'Ron Sharpe (BKN) UNDER 0.5 3-pointers made: 70%, EV -0.06 at -284
- Isaac Okoro (CHI) UNDER 1.5 3-pointers made: 62%, EV -0.06 at -197
- Day'Ron Sharpe (BKN) UNDER 1.5 Steals: 62%, EV -0.06 at -196
- Jalen Smith (CHI) UNDER 2.5 Assists: 60%, EV -0.06 at -175
- Buddy Hield (CHI) UNDER 3.5 3-pointers made: 59%, EV -0.06 at -172
- Matas Buzelis (CHI) OVER 1.5 Assists: 59%, EV -0.06 at -172
- Michael Porter Jr. (BKN) UNDER 3.5 3-pointers made: 59%, EV -0.06 at -169
- Danny Wolf (BKN) UNDER 1.5 3-pointers made: 59%, EV -0.06 at -167

## GSW at NOP (game 401937106)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Yaxel Lendeborg (GSW) OVER 0.5 Steals | -244 (DraftKings via ESPN) | 1.1 | 67% | 67% | -0.06 |
| Charles Bassey (GSW) UNDER 1.5 Blocks | -233 (DraftKings via ESPN) | 1.3 | 66% | 66% | -0.06 |
| Brandin Podziemski (GSW) UNDER 1.5 Steals | -228 (DraftKings via ESPN) | 1.0 | 65% | 65% | -0.06 |

Combined probability 28.4%; parlay pays 2.9x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Yaxel Lendeborg (GSW) OVER 0.5 Steals: 67%, EV -0.06 at -244
- Charles Bassey (GSW) UNDER 1.5 Blocks: 66%, EV -0.06 at -233
- Brandin Podziemski (GSW) UNDER 1.5 Steals: 65%, EV -0.06 at -228
- Saddiq Bey (NOP) UNDER 2.5 Assists: 61%, EV -0.06 at -190
- Saddiq Bey (NOP) OVER 1.5 3-pointers made: 60%, EV -0.06 at -176
- Zion Williamson (NOP) UNDER 3.5 Assists: 59%, EV -0.06 at -170
- De'Anthony Melton (GSW) OVER 2.5 Assists: 58%, EV -0.06 at -160
- De'Anthony Melton (GSW) UNDER 1.5 Steals: 57%, EV -0.06 at -156
