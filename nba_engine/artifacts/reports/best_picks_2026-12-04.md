# Best over/under picks and parlays with sportsbook lines (injury-adjusted projections, run 2026-12-05T03:24:05Z UTC)

Lines and prices are the DraftKings prop lines on the board before tip-off (from ESPN's feed, no key). **Backtest verdict: the model has earned no weight against the book on any stat** (see props_backtest.md): its disagreements with DraftKings have not beaten the book on finished games, so picks are shrunk to the book and no leg shows value. Treat the lists below as the book's own most likely outcomes, which still lose to the vig.  For each prop the model's probability for each side is compared with the book: EV is the expected profit per 1 staked at the book's price, using the model's probability (corrected by the calibration bias measured so far). Only legs with EV above 0, a model probability between 52% and 75%, and a model projection within 35% of the line are kept. **The model has not been proven to beat the market** (the market's closing line beat it on team margins), so a positive EV here is the model disagreeing with the book, not a guaranteed edge. Every pick is logged and graded against results in `picks_grade.md`. Parlay probability multiplies the legs (players treated as independent; legs in one game are usually positively linked), and parlay odds multiply the legs' decimal prices.

## Best parlay across the whole slate (4 legs, one per game)

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Kyrie Irving (DAL) UNDER 1.5 Steals | -242 (DraftKings via ESPN) | 0.9 | 66% | 66% | -0.06 |
| Jalen Johnson (ATL) OVER 0.5 Steals | -235 (DraftKings via ESPN) | 0.8 | 66% | 66% | -0.06 |

**Combined probability 43.7%; parlay pays 2.0x; expected profit per 1 staked -0.12.**

Safest 3-leg slate parlay: Kyrie Irving (DAL) UNDER 1.5 Steals (66%); Jalen Johnson (ATL) OVER 0.5 Steals (66%). Combined probability 43.7%; parlay pays 2.0x; expected profit per 1 staked -0.12.

## Our model's own picks (unshrunk model probabilities)

These use the simulator's probabilities as they are, not pulled toward the book, and rank legs by the model's expected profit at DraftKings' price. **The backtest says the model has not beaten the book, so treat this as the model's opinion, not a proven edge.** Every pick is logged and graded in `picks_grade.md`, so the track record builds up.

**Best 2-leg slate parlay (one leg per game, ranked by model edge)**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Kentavious Caldwell-Pope (PHI) OVER 2.5 Rebounds | +113 (DraftKings via ESPN) | 3.0 | 60% | 44% | +0.28 |
| Julian Champagnie (SAS) OVER 4.5 Rebounds | -108 (DraftKings via ESPN) | 5.3 | 63% | 49% | +0.21 |

Combined probability 37.9%; parlay pays 4.1x; expected profit per 1 staked +0.55.

Top single picks by model edge:

- Kentavious Caldwell-Pope (PHI) OVER 2.5 Rebounds: model 60% vs book 44%, EV +0.28 at +113 (projection 3.0)
- Dyson Daniels (ATL) OVER 0.5 3-pointers made: model 52% vs book 39%, EV +0.25 at +139 (projection 0.8)
- Julian Champagnie (SAS) OVER 4.5 Rebounds: model 63% vs book 49%, EV +0.21 at -108 (projection 5.3)
- Daniel Gafford (DAL) OVER 7.5 Points: model 61% vs book 48%, EV +0.20 at -104 (projection 9.6)
- Kingston Flemings (ATL) UNDER 0.5 Steals: model 58% vs book 45%, EV +0.20 at +108 (projection 0.6)
- Jalen Johnson (ATL) UNDER 23.5 Points: model 64% vs book 52%, EV +0.17 at -121 (projection 21.1)
- Stephon Castle (SAS) OVER 5.5 Rebounds: model 58% vs book 47%, EV +0.15 at -103 (projection 5.3)
- Victor Wembanyama (SAS) UNDER 30.5 Points: model 63% vs book 52%, EV +0.15 at -122 (projection 24.1)
- Max Christie (DAL) UNDER 1.5 3-pointers made: model 70% vs book 57%, EV +0.15 at -159 (projection 1.1)
- Kyrie Irving (DAL) UNDER 4.5 Assists: model 55% vs book 45%, EV +0.14 at +108 (projection 3.9)
- Max Christie (DAL) UNDER 5.5 Points: model 54% vs book 46%, EV +0.11 at +105 (projection 5.9)
- Dyson Daniels (ATL) UNDER 2.5 Steals: model 64% vs book 55%, EV +0.10 at -141 (projection 2.1)

## PHI at ATL (game 401909450)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Jalen Johnson (ATL) OVER 0.5 Steals | -235 (DraftKings via ESPN) | 0.8 | 66% | 66% | -0.06 |
| Kentavious Caldwell-Pope (PHI) UNDER 1.5 3-pointers made | -233 (DraftKings via ESPN) | 1.3 | 66% | 66% | -0.06 |
| Onyeka Okongwu (ATL) OVER 0.5 Blocks | -211 (DraftKings via ESPN) | 1.0 | 64% | 64% | -0.06 |

Combined probability 27.5%; parlay pays 3.0x; expected profit per 1 staked -0.18.

Top single picks (over or under, whichever the model prefers):

- Jalen Johnson (ATL) OVER 0.5 Steals: 66%, EV -0.06 at -235
- Kentavious Caldwell-Pope (PHI) UNDER 1.5 3-pointers made: 66%, EV -0.06 at -233
- Onyeka Okongwu (ATL) OVER 0.5 Blocks: 64%, EV -0.06 at -211
- Nickeil Alexander-Walker (ATL) OVER 0.5 Steals: 62%, EV -0.06 at -197
- Aaron Wiggins (ATL) OVER 1.5 3-pointers made: 62%, EV -0.06 at -192
- Onyeka Okongwu (ATL) OVER 0.5 Steals: 61%, EV -0.06 at -190
- Anfernee Simons (PHI) OVER 1.5 3-pointers made: 61%, EV -0.06 at -188
- Dyson Daniels (ATL) UNDER 0.5 3-pointers made: 61%, EV -0.06 at -184

## SAS at DAL (game 401909451)

**Best 3-leg parlay for this game:**

| Leg | Book price | Model proj | Win prob | Book fair | EV per 1 |
|---|---|---|---|---|---|
| Kyrie Irving (DAL) UNDER 1.5 Steals | -242 (DraftKings via ESPN) | 0.9 | 66% | 66% | -0.06 |
| Zaccharie Risacher (DAL) UNDER 1.5 Assists | -229 (DraftKings via ESPN) | 1.1 | 65% | 65% | -0.06 |
| De'Aaron Fox (SAS) OVER 0.5 3-pointers made | -213 (DraftKings via ESPN) | 1.0 | 64% | 64% | -0.06 |

Combined probability 27.7%; parlay pays 3.0x; expected profit per 1 staked -0.17.

Top single picks (over or under, whichever the model prefers):

- Kyrie Irving (DAL) UNDER 1.5 Steals: 66%, EV -0.06 at -242
- Zaccharie Risacher (DAL) UNDER 1.5 Assists: 65%, EV -0.06 at -229
- De'Aaron Fox (SAS) OVER 0.5 3-pointers made: 64%, EV -0.06 at -213
- Zaccharie Risacher (DAL) OVER 0.5 3-pointers made: 63%, EV -0.06 at -209
- Victor Wembanyama (SAS) UNDER 1.5 Steals: 63%, EV -0.06 at -206
- Stephon Castle (SAS) OVER 1.5 3-pointers made: 62%, EV -0.06 at -194
- Victor Wembanyama (SAS) UNDER 2.5 3-pointers made: 62%, EV -0.06 at -192
- Daniel Gafford (DAL) OVER 1.5 Assists: 60%, EV -0.06 at -180
