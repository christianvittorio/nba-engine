# Best over/under picks and parlays with sportsbook lines (injury-adjusted projections, run 2026-12-04T17:46:56Z UTC)

Lines and prices are the DraftKings prop lines on the board before tip-off (from ESPN's feed, no key). **Backtest verdict: the model has earned no weight against the book on any stat** (see props_backtest.md): its disagreements with DraftKings have not beaten the book on finished games, so picks are shrunk to the book and no leg shows value. Treat the lists below as the book's own most likely outcomes, which still lose to the vig.  For each prop the model's probability for each side is compared with the book: EV is the expected profit per 1 staked at the book's price, using the model's probability (corrected by the calibration bias measured so far). Only legs with EV above 0, a model probability between 52% and 75%, and a model projection within 35% of the line are kept. **The model has not been proven to beat the market** (the market's closing line beat it on team margins), so a positive EV here is the model disagreeing with the book, not a guaranteed edge. Every pick is logged and graded against results in `picks_grade.md`. Parlay probability multiplies the legs (players treated as independent; legs in one game are usually positively linked), and parlay odds multiply the legs' decimal prices.

## Best parlay across the whole slate (4 legs, one per game)

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Kyrie Irving (DAL) UNDER 1.5 Steals | -238 (DraftKings via ESPN) | 0.9 | 66% | 66% | -0.06 |
| Jalen Johnson (ATL) OVER 0.5 Steals | -227 (DraftKings via ESPN) | 0.8 | 65% | 65% | -0.06 |

**Combined probability 42.9%; parlay pays 2.0x; expected profit per 1 staked -0.12.**

Safest 3-leg slate parlay: Kyrie Irving (DAL) UNDER 1.5 Steals (66%); Jalen Johnson (ATL) OVER 0.5 Steals (65%). Combined probability 42.9%; parlay pays 2.0x; expected profit per 1 staked -0.12.

## Our model's own picks (unshrunk model probabilities)

These use the simulator's probabilities as they are, not pulled toward the book, and rank legs by the model's expected profit at DraftKings' price. **The backtest says the model has not beaten the book, so treat this as the model's opinion, not a proven edge.** Every pick is logged and graded in `picks_grade.md`, so the track record builds up.

**Best 2-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Jalen Johnson (ATL) UNDER 22.5 Points | -104 (DraftKings via ESPN) | 19.3 | 69% | 48% | +0.36 |
| Stephon Castle (SAS) OVER 5.5 Rebounds | +113 (DraftKings via ESPN) | 5.3 | 58% | 44% | +0.25 |

Combined probability 40.5%; parlay pays 4.2x; expected profit per 1 staked +0.69.

Top single picks by model edge:

- Jalen Johnson (ATL) UNDER 22.5 Points: model 69% vs book 48%, EV +0.36 at -104 (projection 19.3)
- Kentavious Caldwell-Pope (PHI) OVER 2.5 Rebounds: model 60% vs book 44%, EV +0.29 at +114 (projection 3.0)
- Stephon Castle (SAS) OVER 5.5 Rebounds: model 58% vs book 44%, EV +0.25 at +113 (projection 5.3)
- Nickeil Alexander-Walker (ATL) UNDER 20.5 Points: model 64% vs book 49%, EV +0.23 at -108 (projection 18.4)
- Kingston Flemings (ATL) UNDER 0.5 Steals: model 59% vs book 45%, EV +0.22 at +108 (projection 0.6)
- Victor Wembanyama (SAS) UNDER 30.5 Points: model 64% vs book 50%, EV +0.21 at -114 (projection 24.0)
- Julian Champagnie (SAS) OVER 4.5 Rebounds: model 64% vs book 50%, EV +0.21 at -113 (projection 5.3)
- Onyeka Okongwu (ATL) UNDER 14.5 Points: model 62% vs book 49%, EV +0.19 at -110 (projection 13.3)
- Kyrie Irving (DAL) UNDER 4.5 Assists: model 57% vs book 45%, EV +0.19 at +107 (projection 3.7)
- Max Christie (DAL) UNDER 1.5 3-pointers made: model 73% vs book 58%, EV +0.18 at -163 (projection 1.0)
- Kyrie Irving (DAL) UNDER 22.5 Points: model 63% vs book 51%, EV +0.15 at -119 (projection 17.9)
- Stephon Castle (SAS) OVER 6.5 Assists: model 55% vs book 45%, EV +0.15 at +108 (projection 6.1)

## PHI at ATL (game 401909450)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Jalen Johnson (ATL) OVER 0.5 Steals | -227 (DraftKings via ESPN) | 0.8 | 65% | 65% | -0.06 |
| Kentavious Caldwell-Pope (PHI) OVER 0.5 3-pointers made | -221 (DraftKings via ESPN) | 1.3 | 65% | 65% | -0.06 |
| Onyeka Okongwu (ATL) OVER 0.5 Blocks | -211 (DraftKings via ESPN) | 1.0 | 64% | 64% | -0.06 |

Combined probability 26.7%; parlay pays 3.1x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Jalen Johnson (ATL) OVER 0.5 Steals: 65%, EV -0.06 at -227
- Kentavious Caldwell-Pope (PHI) OVER 0.5 3-pointers made: 65%, EV -0.06 at -221
- Onyeka Okongwu (ATL) OVER 0.5 Blocks: 64%, EV -0.06 at -211
- Luguentz Dort (ATL) OVER 0.5 Steals: 61%, EV -0.06 at -190
- Nickeil Alexander-Walker (ATL) OVER 0.5 Steals: 61%, EV -0.06 at -189
- Jalen Johnson (ATL) UNDER 1.5 3-pointers made: 61%, EV -0.06 at -185
- Aaron Wiggins (ATL) OVER 1.5 3-pointers made: 61%, EV -0.06 at -185
- Onyeka Okongwu (ATL) OVER 0.5 Steals: 61%, EV -0.06 at -183

## SAS at DAL (game 401909451)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Kyrie Irving (DAL) UNDER 1.5 Steals | -238 (DraftKings via ESPN) | 0.9 | 66% | 66% | -0.06 |
| De'Aaron Fox (SAS) UNDER 1.5 3-pointers made | -224 (DraftKings via ESPN) | 1.0 | 65% | 65% | -0.06 |
| Zaccharie Risacher (DAL) OVER 0.5 3-pointers made | -209 (DraftKings via ESPN) | 1.1 | 63% | 63% | -0.06 |

Combined probability 27.2%; parlay pays 3.0x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Kyrie Irving (DAL) UNDER 1.5 Steals: 66%, EV -0.06 at -238
- De'Aaron Fox (SAS) UNDER 1.5 3-pointers made: 65%, EV -0.06 at -224
- Zaccharie Risacher (DAL) OVER 0.5 3-pointers made: 63%, EV -0.06 at -209
- Victor Wembanyama (SAS) OVER 1.5 3-pointers made: 61%, EV -0.06 at -188
- Victor Wembanyama (SAS) UNDER 1.5 Steals: 61%, EV -0.06 at -188
- Stephon Castle (SAS) OVER 1.5 3-pointers made: 60%, EV -0.06 at -179
- Kyrie Irving (DAL) UNDER 3.5 3-pointers made: 59%, EV -0.06 at -171
- Devin Vassell (SAS) OVER 3.5 Rebounds: 58%, EV -0.06 at -163
