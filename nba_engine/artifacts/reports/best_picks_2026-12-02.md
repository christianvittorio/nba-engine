# Best over/under leans and parlays (injury-adjusted projections, run 2026-12-02T06:37:17Z UTC)

**Read this first.** I do not have sportsbook prop lines, so the line used for each leg is a stand-in: the player's last-10-game average rounded to the nearest half. Books price off recent form too, so a lean means the model, with the injuries and the opponent, disagrees with recent form. It does not mean there is a +EV bet: the real line and price may differ, and the model is not proven to beat the market (the market's closing line beat it on team margins). Check real lines with `python scripts/prop_price.py "<player>" <stat> <line>`. Probabilities are shifted by the calibration bias measured so far (the ladders ran high on overs). A parlay's probability multiplies its legs, treating players as independent; real legs in one game are usually positively linked, so treat it as approximate. Legs are skipped when the model and recent form differ by more than 30% (more likely a model miss), when the model is more than 75% sure, and for 0.5 steal/block lines. Legs void if the player does not play; only players with P(play) of at least 0.85 and 18+ projected minutes are used.

## Best parlay across the whole slate (4 legs, one per game)

| Leg | Model proj | Recent avg | Win prob |
|---|---|---|---|
| Brayden Burries (MIL) UNDER 14.5 Points | 11.1 | 14.3 | 75% |
| Collin Gillespie (PHX) UNDER 16.5 Pts+Reb | 12.9 | 16.5 | 75% |
| Cameron Johnson (DEN) UNDER 3.5 2-pointers made | 2.7 | 3.2 | 75% |
| Neemias Queta (BOS) UNDER 4.5 2-pointers made | 3.4 | 4.4 | 75% |

**Combined probability 31.6% (fair odds about 3.2 to 1; a book's payout must beat that for it to be worth anything).**

Safest 3-leg slate parlay: Brayden Burries (MIL) UNDER 14.5 Points (75%); Collin Gillespie (PHX) UNDER 16.5 Pts+Reb (75%); Cameron Johnson (DEN) UNDER 3.5 2-pointers made (75%). Combined probability 42.1% (fair odds about 2.4 to 1; a book's payout must beat that for it to be worth anything).

## MEM at DET (game 401910076)

**Best 3-leg parlay for this game:**

| Leg | Model proj | Recent avg | Win prob |
|---|---|---|---|
| Cam Spencer (MEM) UNDER 22.5 Pts+Ast | 18.2 | 22.2 | 74% |
| Isaiah Joe (DET) UNDER 1.5 Steals | 1.0 | 1.1 | 74% |
| Kris Murray (MEM) UNDER 2.5 2-pointers made | 1.9 | 2.0 | 73% |

Combined probability 39.5% (fair odds about 2.5 to 1; a book's payout must beat that for it to be worth anything).

Top single picks (over or under, whichever the model prefers):

- Cam Spencer (MEM) UNDER 22.5 Pts+Ast: 74% (model 18.2 vs recent 22.2)
- Isaiah Joe (DET) UNDER 1.5 Steals: 74% (model 1.0 vs recent 1.1)
- Cam Spencer (MEM) UNDER 15.5 Points: 73% (model 12.4 vs recent 15.6)
- Kris Murray (MEM) UNDER 2.5 2-pointers made: 73% (model 1.9 vs recent 2.0)
- Cedric Coward (MEM) UNDER 23.5 Pts+Ast: 72% (model 19.5 vs recent 23.1)
- Javon Small (MEM) UNDER 3.5 Rebounds: 71% (model 2.5 vs recent 3.2)
- Cam Spencer (MEM) UNDER 18.5 Pts+Reb: 71% (model 15.2 vs recent 18.2)
- Ty Jerome (MEM) UNDER 3.5 Turnovers: 71% (model 2.6 vs recent 3.0)

## DEN at PHI (game 401910077)

**Best 3-leg parlay for this game:**

| Leg | Model proj | Recent avg | Win prob |
|---|---|---|---|
| Cameron Johnson (DEN) UNDER 3.5 2-pointers made | 2.7 | 3.2 | 75% |
| VJ Edgecombe (PHI) UNDER 4.5 2-pointers made | 3.6 | 4.1 | 74% |
| Kentavious Caldwell-Pope (PHI) UNDER 3.5 Rebounds | 2.6 | 3.0 | 70% |

Combined probability 38.3% (fair odds about 2.6 to 1; a book's payout must beat that for it to be worth anything).

Top single picks (over or under, whichever the model prefers):

- Cameron Johnson (DEN) UNDER 3.5 2-pointers made: 75% (model 2.7 vs recent 3.2)
- VJ Edgecombe (PHI) UNDER 4.5 2-pointers made: 74% (model 3.6 vs recent 4.1)
- VJ Edgecombe (PHI) UNDER 12.5 Reb+Ast: 72% (model 10.3 vs recent 12.2)
- Kentavious Caldwell-Pope (PHI) UNDER 3.5 Rebounds: 70% (model 2.6 vs recent 3.0)
- Nikola Jokic (DEN) UNDER 8.5 2-pointers made: 69% (model 7.3 vs recent 8.1)
- VJ Edgecombe (PHI) UNDER 2.5 Free-throw attempts: 69% (model 1.9 vs recent 2.6)
- Tyrese Maxey (PHI) UNDER 2.5 Turnovers: 68% (model 1.9 vs recent 2.4)
- Cameron Johnson (DEN) UNDER 2.5 3-pointers made: 68% (model 1.9 vs recent 2.0)

## CHA at BOS (game 401910078)

**Best 3-leg parlay for this game:**

| Leg | Model proj | Recent avg | Win prob |
|---|---|---|---|
| Neemias Queta (BOS) UNDER 4.5 2-pointers made | 3.4 | 4.4 | 75% |
| Sion James (CHA) UNDER 3.5 Assists | 2.5 | 3.0 | 74% |
| Jayson Tatum (BOS) UNDER 1.5 Steals | 1.0 | 1.2 | 73% |

Combined probability 40.5% (fair odds about 2.5 to 1; a book's payout must beat that for it to be worth anything).

Top single picks (over or under, whichever the model prefers):

- Neemias Queta (BOS) UNDER 4.5 2-pointers made: 75% (model 3.4 vs recent 4.4)
- Sion James (CHA) UNDER 3.5 Assists: 74% (model 2.5 vs recent 3.0)
- Sion James (CHA) UNDER 1.5 2-pointers made: 74% (model 1.1 vs recent 1.0)
- Jayson Tatum (BOS) UNDER 1.5 Steals: 73% (model 1.0 vs recent 1.2)
- Neemias Queta (BOS) UNDER 20.5 Pts+Reb: 73% (model 16.7 vs recent 20.7)
- Sion James (CHA) UNDER 7.5 Reb+Ast: 73% (model 5.9 vs recent 7.3)
- Neemias Queta (BOS) UNDER 14.5 Pts+Ast: 72% (model 11.7 vs recent 14.0)
- Naz Reid (CHA) UNDER 4.5 Free-throw attempts: 72% (model 3.2 vs recent 4.3)

## ORL at DAL (game 401910079)

**Best 3-leg parlay for this game:**

| Leg | Model proj | Recent avg | Win prob |
|---|---|---|---|
| Franz Wagner (ORL) UNDER 7.5 Assists | 5.8 | 7.2 | 74% |
| Tristan da Silva (ORL) UNDER 18.5 Pts+Reb | 15.1 | 18.3 | 73% |
| Cooper Flagg (DAL) UNDER 1.5 Blocks | 1.0 | 1.0 | 72% |

Combined probability 38.9% (fair odds about 2.6 to 1; a book's payout must beat that for it to be worth anything).

Top single picks (over or under, whichever the model prefers):

- Franz Wagner (ORL) UNDER 7.5 Assists: 74% (model 5.8 vs recent 7.2)
- Franz Wagner (ORL) UNDER 14.5 Reb+Ast: 74% (model 12.0 vs recent 14.4)
- Tristan da Silva (ORL) UNDER 18.5 Pts+Reb: 73% (model 15.1 vs recent 18.3)
- Cooper Flagg (DAL) UNDER 1.5 Blocks: 72% (model 1.0 vs recent 1.0)
- Goga Bitadze (ORL) UNDER 2.5 2-pointers made: 72% (model 1.9 vs recent 2.3)
- Desmond Bane (ORL) UNDER 1.5 Steals: 72% (model 1.1 vs recent 1.2)
- Franz Wagner (ORL) UNDER 1.5 Steals: 71% (model 1.1 vs recent 1.0)
- Walter Clayton Jr. (DAL) UNDER 1.5 3-pointers made: 71% (model 1.0 vs recent 1.2)

## NYK at MIL (game 401910080)

**Best 3-leg parlay for this game:**

| Leg | Model proj | Recent avg | Win prob |
|---|---|---|---|
| Brayden Burries (MIL) UNDER 14.5 Points | 11.1 | 14.3 | 75% |
| Nate Ament (MIL) UNDER 4.5 Reb+Ast | 3.5 | 4.6 | 70% |
| Mikal Bridges (NYK) UNDER 4.5 2-pointers made | 3.7 | 4.2 | 70% |

Combined probability 37.2% (fair odds about 2.7 to 1; a book's payout must beat that for it to be worth anything).

Top single picks (over or under, whichever the model prefers):

- Brayden Burries (MIL) UNDER 14.5 Points: 75% (model 11.1 vs recent 14.3)
- Brayden Burries (MIL) UNDER 23.5 Pts+Reb+Ast: 75% (model 18.6 vs recent 23.5)
- Brayden Burries (MIL) UNDER 3.5 2-pointers made: 75% (model 2.7 vs recent 3.6)
- Brayden Burries (MIL) UNDER 20.5 Pts+Reb: 74% (model 16.2 vs recent 20.4)
- Brayden Burries (MIL) UNDER 9.5 Reb+Ast: 74% (model 7.4 vs recent 9.2)
- Brayden Burries (MIL) UNDER 6.5 Rebounds: 72% (model 5.0 vs recent 6.1)
- Nate Ament (MIL) UNDER 4.5 Reb+Ast: 70% (model 3.5 vs recent 4.6)
- Mikal Bridges (NYK) UNDER 4.5 2-pointers made: 70% (model 3.7 vs recent 4.2)

## LAL at NOP (game 401910081)

**Best 3-leg parlay for this game:**

| Leg | Model proj | Recent avg | Win prob |
|---|---|---|---|
| Matisse Thybulle (LAL) UNDER 1.5 Blocks | 0.9 | 1.1 | 72% |
| Quentin Grimes (LAL) UNDER 14.5 Points | 11.7 | 14.7 | 72% |
| Derik Queen (NOP) UNDER 20.5 Pts+Reb | 16.7 | 20.4 | 71% |

Combined probability 37.4% (fair odds about 2.7 to 1; a book's payout must beat that for it to be worth anything).

Top single picks (over or under, whichever the model prefers):

- Matisse Thybulle (LAL) UNDER 1.5 Blocks: 72% (model 0.9 vs recent 1.1)
- Quentin Grimes (LAL) UNDER 14.5 Points: 72% (model 11.7 vs recent 14.7)
- Matisse Thybulle (LAL) UNDER 1.5 Turnovers: 72% (model 1.0 vs recent 1.0)
- Matisse Thybulle (LAL) UNDER 1.5 2-pointers made: 72% (model 1.2 vs recent 1.3)
- Quentin Grimes (LAL) UNDER 17.5 Pts+Ast: 72% (model 14.5 vs recent 17.9)
- Derik Queen (NOP) UNDER 20.5 Pts+Reb: 71% (model 16.7 vs recent 20.4)
- Jeremiah Fears (NOP) UNDER 5.5 Free-throw attempts: 71% (model 4.1 vs recent 5.1)
- Jeremiah Fears (NOP) UNDER 11.5 Reb+Ast: 69% (model 9.7 vs recent 11.2)

## BKN at OKC (game 401910082)

**Best 3-leg parlay for this game:**

| Leg | Model proj | Recent avg | Win prob |
|---|---|---|---|
| Bennett Stirtz (OKC) UNDER 2.5 3-pointers made | 1.7 | 2.1 | 74% |
| Noah Clowney (BKN) UNDER 10.5 Points | 8.2 | 10.6 | 73% |
| Isaiah Hartenstein (OKC) UNDER 4.5 2-pointers made | 3.6 | 4.1 | 72% |

Combined probability 38.8% (fair odds about 2.6 to 1; a book's payout must beat that for it to be worth anything).

Top single picks (over or under, whichever the model prefers):

- Bennett Stirtz (OKC) UNDER 2.5 3-pointers made: 74% (model 1.7 vs recent 2.1)
- Bennett Stirtz (OKC) UNDER 1.5 Steals: 73% (model 1.0 vs recent 1.1)
- Noah Clowney (BKN) UNDER 10.5 Points: 73% (model 8.2 vs recent 10.6)
- Isaiah Hartenstein (OKC) UNDER 4.5 2-pointers made: 72% (model 3.6 vs recent 4.1)
- Day'Ron Sharpe (BKN) UNDER 1.5 Blocks: 71% (model 1.0 vs recent 1.3)
- Day'Ron Sharpe (BKN) UNDER 15.5 Pts+Ast: 71% (model 12.8 vs recent 15.5)
- Julius Randle (BKN) UNDER 29.5 Pts+Reb: 70% (model 25.1 vs recent 29.5)
- Noah Clowney (BKN) UNDER 14.5 Pts+Reb: 70% (model 11.9 vs recent 14.0)

## SAC at PHX (game 401910083)

**Best 3-leg parlay for this game:**

| Leg | Model proj | Recent avg | Win prob |
|---|---|---|---|
| Collin Gillespie (PHX) UNDER 16.5 Pts+Reb | 12.9 | 16.5 | 75% |
| Devin Booker (PHX) UNDER 1.5 Steals | 1.0 | 1.2 | 75% |
| Oso Ighodaro (PHX) UNDER 0.5 3-pointers made | 0.3 | 0.0 | 74% |

Combined probability 41.7% (fair odds about 2.4 to 1; a book's payout must beat that for it to be worth anything).

Top single picks (over or under, whichever the model prefers):

- Collin Gillespie (PHX) UNDER 16.5 Pts+Reb: 75% (model 12.9 vs recent 16.5)
- Devin Booker (PHX) UNDER 1.5 Steals: 75% (model 1.0 vs recent 1.2)
- Oso Ighodaro (PHX) UNDER 0.5 3-pointers made: 74% (model 0.3 vs recent 0.0)
- Collin Gillespie (PHX) UNDER 12.5 Points: 74% (model 9.7 vs recent 12.6)
- Miles Bridges (PHX) UNDER 1.5 Turnovers: 73% (model 0.9 vs recent 1.1)
- Domantas Sabonis (SAC) UNDER 26.5 Pts+Reb: 72% (model 21.9 vs recent 26.2)
- Oso Ighodaro (PHX) UNDER 3.5 Free-throw attempts: 72% (model 2.5 vs recent 3.2)
- Domantas Sabonis (SAC) UNDER 14.5 Points: 72% (model 11.7 vs recent 14.1)

## MIN at LAC (game 401910084)

**Best 3-leg parlay for this game:**

| Leg | Model proj | Recent avg | Win prob |
|---|---|---|---|
| Rudy Gobert (MIN) UNDER 0.5 3-pointers made | 0.3 | 0.0 | 75% |
| Brandon Ingram (LAC) UNDER 4.5 Assists | 3.2 | 4.6 | 75% |
| Rui Hachimura (LAC) UNDER 8.5 Reb+Ast | 6.7 | 8.6 | 74% |

Combined probability 41.6% (fair odds about 2.4 to 1; a book's payout must beat that for it to be worth anything).

Top single picks (over or under, whichever the model prefers):

- Rudy Gobert (MIN) UNDER 0.5 3-pointers made: 75% (model 0.3 vs recent 0.0)
- Brandon Ingram (LAC) UNDER 4.5 Assists: 75% (model 3.2 vs recent 4.6)
- Rui Hachimura (LAC) UNDER 8.5 Reb+Ast: 74% (model 6.7 vs recent 8.6)
- Terrence Shannon Jr. (MIN) UNDER 4.5 2-pointers made: 74% (model 3.5 vs recent 4.0)
- Jonathan Kuminga (MIN) UNDER 1.5 Steals: 73% (model 1.0 vs recent 1.0)
- Derrick Jones Jr. (LAC) UNDER 1.5 Turnovers: 72% (model 1.0 vs recent 1.1)
- Brook Lopez (LAC) UNDER 5.5 Rebounds: 72% (model 4.0 vs recent 5.0)
- Rui Hachimura (LAC) UNDER 23.5 Pts+Reb+Ast: 72% (model 19.6 vs recent 23.6)

## IND at ATL (game 401910085)

**Best 3-leg parlay for this game:**

| Leg | Model proj | Recent avg | Win prob |
|---|---|---|---|
| Luguentz Dort (ATL) UNDER 1.5 Turnovers | 0.9 | 1.2 | 74% |
| Jalen Johnson (ATL) UNDER 1.5 Steals | 1.0 | 1.0 | 74% |
| Onyeka Okongwu (ATL) UNDER 1.5 Blocks | 0.9 | 1.2 | 74% |

Combined probability 40.4% (fair odds about 2.5 to 1; a book's payout must beat that for it to be worth anything).

Top single picks (over or under, whichever the model prefers):

- Luguentz Dort (ATL) UNDER 1.5 Turnovers: 74% (model 0.9 vs recent 1.2)
- Jalen Johnson (ATL) UNDER 1.5 Steals: 74% (model 1.0 vs recent 1.0)
- Onyeka Okongwu (ATL) UNDER 1.5 Blocks: 74% (model 0.9 vs recent 1.2)
- Jalen Johnson (ATL) UNDER 7.5 2-pointers made: 72% (model 6.2 vs recent 7.3)
- Kelly Oubre Jr. (IND) UNDER 15.5 Points: 71% (model 12.7 vs recent 15.9)
- Kelly Oubre Jr. (IND) UNDER 20.5 Pts+Reb: 71% (model 16.9 vs recent 20.4)
- Onyeka Okongwu (ATL) UNDER 2.5 3-pointers made: 70% (model 1.8 vs recent 2.0)
- Kelly Oubre Jr. (IND) UNDER 1.5 Steals: 70% (model 1.1 vs recent 1.2)

## TOR at SAS (game 401910088)

**Best 3-leg parlay for this game:**

| Leg | Model proj | Recent avg | Win prob |
|---|---|---|---|
| Jakob Poeltl (TOR) UNDER 1.5 Steals | 1.0 | 1.2 | 75% |
| Scottie Barnes (TOR) UNDER 35.5 Pts+Reb | 30.0 | 35.7 | 74% |
| Immanuel Quickley (TOR) UNDER 8.5 Assists | 6.7 | 8.1 | 73% |

Combined probability 39.9% (fair odds about 2.5 to 1; a book's payout must beat that for it to be worth anything).

Top single picks (over or under, whichever the model prefers):

- Jakob Poeltl (TOR) UNDER 1.5 Steals: 75% (model 1.0 vs recent 1.2)
- Scottie Barnes (TOR) UNDER 35.5 Pts+Reb: 74% (model 30.0 vs recent 35.7)
- Immanuel Quickley (TOR) UNDER 8.5 Assists: 73% (model 6.7 vs recent 8.1)
- Scottie Barnes (TOR) UNDER 34.5 Pts+Ast: 72% (model 29.5 vs recent 34.8)
- Jamal Shead (TOR) UNDER 1.5 Free-throw attempts: 70% (model 1.1 vs recent 1.3)
- Scottie Barnes (TOR) UNDER 41.5 Pts+Reb+Ast: 70% (model 36.1 vs recent 41.3)
- Ja'Kobe Walter (TOR) UNDER 1.5 Steals: 69% (model 1.1 vs recent 1.2)
- Julian Champagnie (SAS) UNDER 3.5 3-pointers made: 68% (model 2.8 vs recent 3.0)
