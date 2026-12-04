# GPT_ENGINE_V2 — 2026-12-05 PHT — archived recovery

This is a recovery from already committed original forecasts, **not** a new run, not the two-hour refresh, and not a completed 70/70/70 package. Earliest tip: 08:00 PHT; SAS @ DAL 10:30 PHT. Source Eastern date: 2026-12-04. Original simulator cutoff: 2026-12-03T12:47:38Z. Sources: [legacy simulation](https://github.com/christianvittorio/nba-engine/blob/main/gpt_engine/v2/artifacts/reports/daily_2026-12-04.md), [legacy market evidence](https://github.com/christianvittorio/nba-engine/blob/main/gpt_engine/v2/artifacts/reports/research_2026-12-04.md), [Claude archived forecast](https://github.com/christianvittorio/nba-engine/blob/main/nba_engine/artifacts/reports/forecasts_2026-12-04.md). Source timestamps are preserved below. No new live quote or outcome used.

# GPT v2 NBA daily simulation report — 2026-12-04 (US Eastern)

**Status:** RESEARCH / UNCALIBRATED — separate from Claude's engine.
**Report generated:** 2026-12-04T19:19:38Z UTC
**Model:** gpt-v2-research-0.1 | **Schedule:** 2 games, **first-issue forecasts:** 2; 0 not forecast (already tipped, insufficient history, or otherwise ineligible).

Experimental GPT v2 possession simulator. Win probabilities and player-stat estimates are NOT yet calibrated against the NBA market or approved for betting.
A forecast is logged once, before tip-off. Daily reruns never replace that prediction or silently use a newer injury report.

## Slate at a glance

| Matchup (away @ home) | Projected score (away–home) | Simulated winner | Expected total |
|---|---|---|---:|
| PHI @ ATL | 116–118 | **ATL 53.7%** | 234.7 |
| SAS @ DAL | 119–113 | **SAS 61.8%** | 232.1 |

## Game-by-game breakdown

Situational streaks and player-stat tables are included only when a valid pre-tip forecast exists; none is invented for games already underway or without sufficient evidence.

### PHI @ ATL

**Projected score:** PHI 116.3 — ATL 118.4 (ATL 53.7% simulated win probability)

- **Tip-off (Philippines):** 2026-12-05 08:00 AM PST
- **Pregame information cutoff:** 2026-12-03T12:47:38Z UTC
- **Monte Carlo:** 1,000 simulations; seed 20261121; win sampling SE ±1.58 percentage points
- **Expected total:** 234.7 points; central 80% interval 208–263
- **Expected home margin:** +2.1; 80% interval -19 to +23
- **Overtime chance:** 2.6%

**Overall form and audited situational records (context, not predictive adjustments):**

- **PHI** (last 5: 4–1; current overall streak (uninterrupted games): **W2** through 2026-12-02): Away, exactly 1 full rest day: **22–33** in 55 prior matching games (40.0% raw; 41.7% shrunk descriptive rate). **Last 2 qualifying games (Eastern dates):** 2026-11-27 (W), 2026-11-18 (W). **Conditional run:** last 3 qualifying games: WIN outcomes in a row among MATCHING games only (not an overall streak). NOT a calibrated probability
- **ATL** (last 5: 3–2; current overall streak (uninterrupted games): **L2** through 2026-12-02): Home, exactly 1 full rest day: **31–19** in 50 prior matching games (62.0% raw; 59.8% shrunk descriptive rate). **Last 2 qualifying games (Eastern dates):** 2026-11-22 (W), 2026-11-20 (W). **Conditional run:** last 2 qualifying games: WIN outcomes in a row among MATCHING games only (not an overall streak). NOT a calibrated probability

### PHI @ ATL — niche situational streaks

All records use only prior Eastern game dates. **Matching-condition runs skip other games**; overall streaks never do.

**PHI (away)**

- **Last five overall:** 4–1 (5 games); **true uninterrupted streak:** W2.
- **Venue + full rest days** (away, exactly 1 full rest day(s)): **22–33** (55 games); 3 consecutive wins among MATCHING-condition games only; latest matching results: 2026-11-27 (W), 2026-11-18 (W), 2026-11-08 (W).
- **Venue + previous game's result** (away after previous game's win): **21–17** (38 games); 1 consecutive losses among MATCHING-condition games only; latest matching results: 2026-11-28 (L), 2026-11-27 (W), 2026-11-18 (W).
- **Venue + opponent rest comparison** (away with equal rest than opponent): **20–27** (47 games); 1 consecutive wins among MATCHING-condition games only; latest matching results: 2026-11-18 (W), 2026-11-06 (L), 2026-11-04 (W).
- **Head-to-head versus ATL:** **0–7** (7 games; SMALL SAMPLE); 7 consecutive losses among MATCHING-condition games only; latest matching results: 2026-03-07 (L), 2026-02-19 (L), 2025-12-14 (L).
- **Scoring niche (overall games):** scored 110+ in 3/5 most recent; currently 1 uninterrupted games at 110+; allowed 115+ in 1/5 most recent, currently 0 uninterrupted games allowing 115+.

**ATL (home)**

- **Last five overall:** 3–2 (5 games); **true uninterrupted streak:** L2.
- **Venue + full rest days** (home, exactly 1 full rest day(s)): **31–19** (50 games); 2 consecutive wins among MATCHING-condition games only; latest matching results: 2026-11-22 (W), 2026-11-20 (W), 2026-11-09 (L).
- **Venue + previous game's result** (home after previous game's loss): **18–24** (42 games); 1 consecutive losses among MATCHING-condition games only; latest matching results: 2026-12-02 (L), 2026-10-29 (W), 2026-10-28 (L).
- **Venue + opponent rest comparison** (home with equal rest than opponent): **31–24** (55 games); 1 consecutive losses among MATCHING-condition games only; latest matching results: 2026-12-02 (L), 2026-11-22 (W), 2026-11-06 (W).
- **Head-to-head versus PHI:** **7–0** (7 games; SMALL SAMPLE); 7 consecutive wins among MATCHING-condition games only; latest matching results: 2026-03-07 (W), 2026-02-19 (W), 2025-12-14 (W).
- **Scoring niche (overall games):** scored 110+ in 2/5 most recent; currently 1 uninterrupted games at 110+; allowed 115+ in 1/5 most recent, currently 1 uninterrupted games allowing 115+.

**Limitations:** historical corrected archives, not proof of historical source timestamp; no game on or after the target Eastern date is counted. Conditions and thresholds are predeclared; small samples and multiple comparisons make these **descriptive patterns**, not calibrated win probabilities or verified sportsbook edges.

**Source-observed player availability:**

- **PHI:** Jaylen Brown: out (Out, observed 2026-12-03T11:02:46Z UTC); Dean Wade: out (Out, observed 2026-12-03T11:02:46Z UTC); Ariel Hukporti: out (Out, observed 2026-12-03T11:02:46Z UTC); NBA ID 1631230: unknown (Day-To-Day, observed 2026-12-03T11:02:46Z UTC); Joel Embiid: unknown (Day-To-Day, observed 2026-12-03T11:02:46Z UTC); LeBron James: unknown (Day-To-Day, observed 2026-12-03T11:02:46Z UTC)
- **ATL:** Mouhamed Gueye: out (Out, observed 2026-12-03T11:02:46Z UTC); Asa Newell: out (Out, observed 2026-12-03T11:02:46Z UTC); CJ McCollum: out (Out, observed 2026-12-03T11:02:46Z UTC)

**Projected player box-score means (conditional on playing):**

| Team | Player | Min | PTS | REB | AST | 3PM | TOV |
|---|---|---:|---:|---:|---:|---:|---:|
| PHI | Tyrese Maxey † | 39.5 | 25.6 | 3.8 | 4.7 | 2.4 | 2.6 |
| PHI | Joel Embiid † | 36.6 | 25.4 | 10.8 | 3.7 | 2.4 | 2.8 |
| PHI | LeBron James † | 37.6 | 19.8 | 8.5 | 5.8 | 1.9 | 2.1 |
| PHI | Anfernee Simons † | 26.4 | 11.5 | 2.4 | 1.4 | 1.2 | 1.2 |
| PHI | Jabari Walker † | 20.6 | 8.9 | 6.0 | 1.3 | 0.8 | 0.9 |
| ATL | Jalen Johnson † | 41.0 | 25.1 | 11.8 | 5.5 | 3.0 | 3.4 |
| ATL | Nickeil Alexander-Walker † | 37.6 | 23.8 | 4.5 | 2.8 | 3.1 | 2.9 |
| ATL | Onyeka Okongwu † | 38.0 | 17.2 | 9.9 | 2.5 | 1.9 | 2.0 |
| ATL | Luguentz Dort † | 29.8 | 12.6 | 4.5 | 1.5 | 1.7 | 1.6 |
| ATL | Dyson Daniels † | 39.2 | 12.5 | 10.9 | 5.7 | 1.5 | 1.8 |

† Unconfirmed playing time; treat this as a **conditional** projection, not a confident player prop.

**Data quality:** historical_corrected_archive_not_proof_of_original_asof, lineups_unconfirmed, espn_source_observed_at_2026-12-03T11:02:46Z, espn_unresolved_injury_ids_1, espn_source_observed_at_2026-12-03T11:02:46Z, espn_unresolved_injury_ids_1, UNVALIDATED_RESEARCH_MODEL, recent_participants_not_confirmed_lineup, unconfirmed_lineup_status_scenarios_needed

**Interpretation:** Rest/venue records are historical descriptions. An impressive record (such as 18–2) does **not** establish an 90% future win probability, and it does not modify this game's simulated win percentage.

---

### SAS @ DAL

**Projected score:** SAS 119.0 — DAL 113.1 (SAS 61.8% simulated win probability)

- **Tip-off (Philippines):** 2026-12-05 10:30 AM PST
- **Pregame information cutoff:** 2026-12-03T12:47:38Z UTC
- **Monte Carlo:** 1,000 simulations; seed 20261121; win sampling SE ±1.54 percentage points
- **Expected total:** 232.1 points; central 80% interval 204–261
- **Expected home margin:** -6.0; 80% interval -28 to +15
- **Overtime chance:** 2.7%

**Overall form and audited situational records (context, not predictive adjustments):**

- **SAS** (last 5: 3–2; current overall streak (uninterrupted games): **W1** through 2026-12-02): Away, exactly 1 full rest day: **24–27** in 51 prior matching games (47.1% raw; 49.1% shrunk descriptive rate). **Last 2 qualifying games (Eastern dates):** 2026-11-25 (L), 2026-11-23 (W). **Conditional run:** last 1 qualifying games: LOSS outcomes in a row among MATCHING games only (not an overall streak). NOT a calibrated probability
- **DAL** (last 5: 3–2; current overall streak (uninterrupted games): **L2** through 2026-12-02): Home, exactly 1 full rest day: **31–28** in 59 prior matching games (52.5% raw; 51.8% shrunk descriptive rate). **Last 2 qualifying games (Eastern dates):** 2026-12-02 (L), 2026-11-08 (W). **Conditional run:** last 1 qualifying games: LOSS outcomes in a row among MATCHING games only (not an overall streak). NOT a calibrated probability

### SAS @ DAL — niche situational streaks

All records use only prior Eastern game dates. **Matching-condition runs skip other games**; overall streaks never do.

**SAS (away)**

- **Last five overall:** 3–2 (5 games); **true uninterrupted streak:** W1.
- **Venue + full rest days** (away, exactly 1 full rest day(s)): **24–27** (51 games); 1 consecutive losses among MATCHING-condition games only; latest matching results: 2026-11-25 (L), 2026-11-23 (W), 2026-11-15 (W).
- **Venue + previous game's result** (away after previous game's win): **34–21** (55 games); 2 consecutive losses among MATCHING-condition games only; latest matching results: 2026-11-30 (L), 2026-11-25 (L), 2026-11-23 (W).
- **Venue + opponent rest comparison** (away with equal rest than opponent): **24–22** (46 games); 1 consecutive losses among MATCHING-condition games only; latest matching results: 2026-11-25 (L), 2026-11-23 (W), 2026-11-15 (W).
- **Head-to-head versus DAL:** **7–3** (10 games); 7 consecutive wins among MATCHING-condition games only; latest matching results: 2026-11-04 (W), 2026-10-24 (W), 2026-04-10 (W).
- **Scoring niche (overall games):** scored 110+ in 4/5 most recent; currently 3 uninterrupted games at 110+; allowed 115+ in 2/5 most recent, currently 0 uninterrupted games allowing 115+.

**DAL (home)**

- **Last five overall:** 3–2 (5 games); **true uninterrupted streak:** L2.
- **Venue + full rest days** (home, exactly 1 full rest day(s)): **31–28** (59 games); 1 consecutive losses among MATCHING-condition games only; latest matching results: 2026-12-02 (L), 2026-11-08 (W), 2026-11-06 (W).
- **Venue + previous game's result** (home after previous game's loss): **27–25** (52 games); 1 consecutive losses among MATCHING-condition games only; latest matching results: 2026-12-02 (L), 2026-11-18 (W), 2026-11-06 (W).
- **Venue + opponent rest comparison** (home with equal rest than opponent): **28–22** (50 games); 3 consecutive wins among MATCHING-condition games only; latest matching results: 2026-11-06 (W), 2026-10-30 (W), 2026-10-28 (W).
- **Head-to-head versus SAS:** **3–7** (10 games); 7 consecutive losses among MATCHING-condition games only; latest matching results: 2026-11-04 (L), 2026-10-24 (L), 2026-04-10 (L).
- **Scoring niche (overall games):** scored 110+ in 3/5 most recent; currently 0 uninterrupted games at 110+; allowed 115+ in 1/5 most recent, currently 0 uninterrupted games allowing 115+.

**Limitations:** historical corrected archives, not proof of historical source timestamp; no game on or after the target Eastern date is counted. Conditions and thresholds are predeclared; small samples and multiple comparisons make these **descriptive patterns**, not calibrated win probabilities or verified sportsbook edges.

**Source-observed player availability:**

- **SAS:** Stephon Castle: unknown (Day-To-Day, observed 2026-12-03T11:02:46Z UTC); Tobias Harris: out (Out, observed 2026-12-03T11:02:46Z UTC)
- **DAL:** Caleb Martin: unknown (Day-To-Day, observed 2026-12-03T11:02:46Z UTC); Marcus Sasser: unknown (Day-To-Day, observed 2026-12-03T11:02:46Z UTC); Dereck Lively II: out (Out, observed 2026-12-03T11:02:46Z UTC)

**Projected player box-score means (conditional on playing):**

| Team | Player | Min | PTS | REB | AST | 3PM | TOV |
|---|---|---:|---:|---:|---:|---:|---:|
| SAS | Stephon Castle † | 32.8 | 22.5 | 6.9 | 5.0 | 2.5 | 2.4 |
| SAS | Dylan Harper † | 30.1 | 18.8 | 6.9 | 2.8 | 1.9 | 2.1 |
| SAS | De'Aaron Fox † | 28.6 | 14.7 | 4.5 | 4.1 | 1.4 | 1.8 |
| SAS | NBA ID 1630577 † | 29.6 | 13.9 | 6.7 | 1.5 | 1.5 | 1.4 |
| SAS | NBA ID 1630170 † | 31.7 | 13.8 | 5.3 | 2.4 | 1.6 | 1.5 |
| DAL | Cooper Flagg † | 32.0 | 21.8 | 7.3 | 4.3 | 2.2 | 3.1 |
| DAL | Kyrie Irving † | 30.3 | 19.6 | 4.4 | 3.0 | 2.1 | 2.6 |
| DAL | Naji Marshall † | 23.3 | 11.3 | 3.3 | 2.5 | 1.1 | 1.7 |
| DAL | P.J. Washington † | 25.0 | 10.6 | 6.5 | 1.1 | 1.1 | 1.6 |
| DAL | Zaccharie Risacher † | 22.3 | 8.5 | 5.2 | 1.0 | 0.9 | 1.2 |

† Unconfirmed playing time; treat this as a **conditional** projection, not a confident player prop.

**Data quality:** historical_corrected_archive_not_proof_of_original_asof, lineups_unconfirmed, espn_source_observed_at_2026-12-03T11:02:46Z, espn_unresolved_injury_ids_4, espn_source_observed_at_2026-12-03T11:02:46Z, espn_unresolved_injury_ids_4, UNVALIDATED_RESEARCH_MODEL, recent_participants_not_confirmed_lineup, unconfirmed_lineup_status_scenarios_needed

**Interpretation:** Rest/venue records are historical descriptions. An impressive record (such as 18–2) does **not** establish an 90% future win probability, and it does not modify this game's simulated win percentage.

---

## Reproducibility and known limitations

- Model projections come from the GPT v2 Python possession simulator, not from an LLM-generated estimate or Claude's forecasts.
- Roster candidates are prior participants, not verified starting lineups.
- Injury data comes from timestamped ESPN observations when fresh; unlisted and unknown statuses are not proof of availability.
- Player-stat means and win probabilities are experimental and uncalibrated.
- Situation records exclude the current game and future dates. Three-season history may cover different rosters and coaches.
- This Markdown is a human-readable view of per-game JSON and an immutable forecast ledger; it is **not** a sportsbook betting recommendation.

## Moneyline and market research

| Game | Original GPT-v2 away/home probability | GPT-v2 total | Claude archived away/home model probability | Claude total |
|---|---|---:|---|---:|
| PHI @ ATL | 46.3% / 53.7% | 234.7 | 42.8% / 57.2% | 225.4 |
| SAS @ DAL | 61.8% / 38.2% | 232.1 | 70.9% / 29.1% | 224.1 |

Claude source refresh 2026-12-04T21:49:46Z, later than GPT cutoff. These are independent model estimates for matching team/date pairs, not a stable-ID validated cross-model join or a bookmaker price. Original GPT report had 8 quotes excluded after its frozen cutoff and 0 eligible original quotes; the two-way bookmaker prices and no-vig market probabilities cannot be recovered from that report. Claude's archived game-line context reports totals 227.5 and 223.5, but no direct timestamped named-book price available here. Do not infer executable odds, +EV, or a source-verified parlay. [GPT research](https://github.com/christianvittorio/nba-engine/blob/main/gpt_engine/v2/artifacts/reports/research_2026-12-04.md); [Claude forecast](https://github.com/christianvittorio/nba-engine/blob/main/nba_engine/artifacts/reports/forecasts_2026-12-04.md).

## 70/70/70 audit — incomplete evidence

| Matchup | Historical line | Season | L10 evidence | Favorable DvP split | Broad opponent rank | Exact quote | Status |
|---|---|---|---|---|---|---|---|
| PHI @ ATL | Tyrese Maxey O3.5 AST | 22/22 (100%) | 10/10 follows from 22/22 | Missing | G 9th most allowed | None | CONDITIONAL |
| SAS @ DAL | Stephon Castle O2.5 AST | 21/22 (95.5%) | At least 9/10; exact count unavailable | Missing | G 8th most allowed | None | CONDITIONAL |
| SAS @ DAL | Stephon Castle O9.5 PTS | 20/22 (90.9%) | At least 8/10; exact count unavailable | Missing | G 10th most allowed | None | CONDITIONAL |

The archived broad-position table is not an exhaustive 70/70/70 scan. The last-ten bounds are arithmetic implications of the archived season counts, not newly retrieved game logs. All three lack individual verified live odds and exact position-specific split; availability was unconfirmed. Neither game has a fully verified qualifying prop from this archive. Both overs and unders need to be screened afresh by the new engine. No new approved picks or invented failed lines. DvP evidence is broad G/F/C, not five-position data. [Source](https://github.com/christianvittorio/nba-engine/blob/main/gpt_engine/v2/artifacts/reports/research_2026-12-04.md), generated 2026-12-04T19:20:01Z.

## Parlay research worksheet

| Category | Game coverage | Verified individual prices | Same-book combination | Validated joint probability |
|---|---|---|---|---|
| 2-game moneyline | PHI–ATL, SAS–DAL | None recovered at original cutoff | Not established | Not established |
| 2- or 3-leg player props | Both games | None verified | Not established | Not established |

The historical Maxey and Castle lines are conditional, not placeable tickets. Castle's two stat lines are same-player correlated and cannot be multiplied as independent. The archive has no qualifying source-priced ticket, so no ticket is proposed. A future run must capture exact market and book timestamps and check whether legs can be combined; model probabilities are uncalibrated. No betting recommendation.

# NBA Engine — Niche situation and streaks — 2026-12-04 (US Eastern)

**Research-only:** factual pregame venue/rest/last-result/relative rest/head-to-head/scoring streaks, not calibrated predictions.

### PHI @ ATL — niche situational streaks

All records use only prior Eastern game dates. **Matching-condition runs skip other games**; overall streaks never do.

**PHI (away)**

- **Last five overall:** 4–1 (5 games); **true uninterrupted streak:** W2.
- **Venue + full rest days** (away, exactly 1 full rest day(s)): **22–33** (55 games); 3 consecutive wins among MATCHING-condition games only; latest matching results: 2026-11-27 (W), 2026-11-18 (W), 2026-11-08 (W).
- **Venue + previous game's result** (away after previous game's win): **21–17** (38 games); 1 consecutive losses among MATCHING-condition games only; latest matching results: 2026-11-28 (L), 2026-11-27 (W), 2026-11-18 (W).
- **Venue + opponent rest comparison** (away with equal rest than opponent): **20–27** (47 games); 1 consecutive wins among MATCHING-condition games only; latest matching results: 2026-11-18 (W), 2026-11-06 (L), 2026-11-04 (W).
- **Head-to-head versus ATL:** **0–7** (7 games; SMALL SAMPLE); 7 consecutive losses among MATCHING-condition games only; latest matching results: 2026-03-07 (L), 2026-02-19 (L), 2025-12-14 (L).
- **Scoring niche (overall games):** scored 110+ in 3/5 most recent; currently 1 uninterrupted games at 110+; allowed 115+ in 1/5 most recent, currently 0 uninterrupted games allowing 115+.

**ATL (home)**

- **Last five overall:** 3–2 (5 games); **true uninterrupted streak:** L2.
- **Venue + full rest days** (home, exactly 1 full rest day(s)): **31–19** (50 games); 2 consecutive wins among MATCHING-condition games only; latest matching results: 2026-11-22 (W), 2026-11-20 (W), 2026-11-09 (L).
- **Venue + previous game's result** (home after previous game's loss): **18–24** (42 games); 1 consecutive losses among MATCHING-condition games only; latest matching results: 2026-12-02 (L), 2026-10-29 (W), 2026-10-28 (L).
- **Venue + opponent rest comparison** (home with equal rest than opponent): **31–24** (55 games); 1 consecutive losses among MATCHING-condition games only; latest matching results: 2026-12-02 (L), 2026-11-22 (W), 2026-11-06 (W).
- **Head-to-head versus PHI:** **7–0** (7 games; SMALL SAMPLE); 7 consecutive wins among MATCHING-condition games only; latest matching results: 2026-03-07 (W), 2026-02-19 (W), 2025-12-14 (W).
- **Scoring niche (overall games):** scored 110+ in 2/5 most recent; currently 1 uninterrupted games at 110+; allowed 115+ in 1/5 most recent, currently 1 uninterrupted games allowing 115+.

**Limitations:** historical corrected archives, not proof of historical source timestamp; no game on or after the target Eastern date is counted. Conditions and thresholds are predeclared; small samples and multiple comparisons make these **descriptive patterns**, not calibrated win probabilities or verified sportsbook edges.

### SAS @ DAL — niche situational streaks

All records use only prior Eastern game dates. **Matching-condition runs skip other games**; overall streaks never do.

**SAS (away)**

- **Last five overall:** 3–2 (5 games); **true uninterrupted streak:** W1.
- **Venue + full rest days** (away, exactly 1 full rest day(s)): **24–27** (51 games); 1 consecutive losses among MATCHING-condition games only; latest matching results: 2026-11-25 (L), 2026-11-23 (W), 2026-11-15 (W).
- **Venue + previous game's result** (away after previous game's win): **34–21** (55 games); 2 consecutive losses among MATCHING-condition games only; latest matching results: 2026-11-30 (L), 2026-11-25 (L), 2026-11-23 (W).
- **Venue + opponent rest comparison** (away with equal rest than opponent): **24–22** (46 games); 1 consecutive losses among MATCHING-condition games only; latest matching results: 2026-11-25 (L), 2026-11-23 (W), 2026-11-15 (W).
- **Head-to-head versus DAL:** **7–3** (10 games); 7 consecutive wins among MATCHING-condition games only; latest matching results: 2026-11-04 (W), 2026-10-24 (W), 2026-04-10 (W).
- **Scoring niche (overall games):** scored 110+ in 4/5 most recent; currently 3 uninterrupted games at 110+; allowed 115+ in 2/5 most recent, currently 0 uninterrupted games allowing 115+.

**DAL (home)**

- **Last five overall:** 3–2 (5 games); **true uninterrupted streak:** L2.
- **Venue + full rest days** (home, exactly 1 full rest day(s)): **31–28** (59 games); 1 consecutive losses among MATCHING-condition games only; latest matching results: 2026-12-02 (L), 2026-11-08 (W), 2026-11-06 (W).
- **Venue + previous game's result** (home after previous game's loss): **27–25** (52 games); 1 consecutive losses among MATCHING-condition games only; latest matching results: 2026-12-02 (L), 2026-11-18 (W), 2026-11-06 (W).
- **Venue + opponent rest comparison** (home with equal rest than opponent): **28–22** (50 games); 3 consecutive wins among MATCHING-condition games only; latest matching results: 2026-11-06 (W), 2026-10-30 (W), 2026-10-28 (W).
- **Head-to-head versus SAS:** **3–7** (10 games); 7 consecutive losses among MATCHING-condition games only; latest matching results: 2026-11-04 (L), 2026-10-24 (L), 2026-04-10 (L).
- **Scoring niche (overall games):** scored 110+ in 3/5 most recent; currently 0 uninterrupted games at 110+; allowed 115+ in 1/5 most recent, currently 0 uninterrupted games allowing 115+.

**Limitations:** historical corrected archives, not proof of historical source timestamp; no game on or after the target Eastern date is counted. Conditions and thresholds are predeclared; small samples and multiple comparisons make these **descriptive patterns**, not calibrated win probabilities or verified sportsbook edges.


## Independent comparison and weekly grading

## Moneyline and market research

| Game | Original GPT-v2 away/home probability | GPT-v2 total | Claude archived away/home model probability | Claude total |
|---|---|---:|---|---:|
| PHI @ ATL | 46.3% / 53.7% | 234.7 | 42.8% / 57.2% | 225.4 |
| SAS @ DAL | 61.8% / 38.2% | 232.1 | 70.9% / 29.1% | 224.1 |

Claude source refresh 2026-12-04T21:49:46Z, later than GPT cutoff. These are independent model estimates for matching team/date pairs, not a stable-ID validated cross-model join or a bookmaker price. Original GPT report had 8 quotes excluded after its frozen cutoff and 0 eligible original quotes; the two-way bookmaker prices and no-vig market probabilities cannot be recovered from that report. Claude's archived game-line context reports totals 227.5 and 223.5, but no direct timestamped named-book price available here. Do not infer executable odds, +EV, or a source-verified parlay. [GPT research](https://github.com/christianvittorio/nba-engine/blob/main/gpt_engine/v2/artifacts/reports/research_2026-12-04.md); [Claude forecast](https://github.com/christianvittorio/nba-engine/blob/main/nba_engine/artifacts/reports/forecasts_2026-12-04.md).


The archived legacy model remains uncalibrated. The new folder has not yet produced a scored live forecast; its own Brier/MAE are not available. These are separately labeled legacy metrics, not newly measured performance.

# NBA Engine — Rolling weekly forecast postmortem — 2026-11-27 to 2026-12-03 ET

**Generated (UTC):** 2026-12-04T19:20:01Z
**Method:** original immutable first-issue forecasts only, joined by NBA game ID to independently sourced verified finals.
**Missing results remain UNGRADED**, not losses or wins.
**Status:** research / not statistically validated.

## Weekly metrics

- **Graded games:** 52.
- **Correct winners:** 24/52 (46.2%).
- **Total MAE:** 17.249 points; **signed total bias (pred minus actual):** 13.099 points.
- **Margin MAE:** 10.878 points.
- **Brier:** 0.2581; **log loss:** 0.7088.
- **Actual minutes matched to earlier projected minutes:** 908; **minutes MAE:** 5.05.

## Biggest forecast misses

| Eastern date | Game ID | Favored winner confidence | Actual winner | Winner correct? | Pred total | Final total | Total error | Home margin error |
|---|---|---:|---|---|---:|---:|---:|---:|
| 2026-11-27 | game:nba:0022600068 | 68.7% | away | NO | 234.8 | 173 | +61.8 | +10.1 |
| 2026-12-02 | game:nba:0022600327 | 59.1% | home | NO | 232.5 | 186 | +46.5 | -11.8 |
| 2026-11-29 | game:nba:0022600302 | 57.9% | away | NO | 241.5 | 198 | +43.5 | +10.9 |
| 2026-11-27 | game:nba:0022600071 | 55.0% | home | YES | 236.6 | 195 | +41.6 | -1.5 |
| 2026-12-01 | game:nba:0022600320 | 59.8% | home | NO | 240.0 | 200 | +40.0 | -10.0 |
| 2026-11-27 | game:nba:0022600066 | 60.3% | away | YES | 234.8 | 198 | +36.8 | +19.6 |
| 2026-12-01 | game:nba:0022600321 | 60.4% | home | YES | 238.5 | 205 | +33.5 | -0.1 |
| 2026-12-01 | game:nba:0022600324 | 66.2% | away | NO | 227.2 | 198 | +29.2 | +17.1 |
| 2026-11-30 | game:nba:0022600317 | 70.6% | home | NO | 229.4 | 257 | -27.6 | -16.7 |
| 2026-11-27 | game:nba:0022600073 | 53.6% | away | NO | 234.2 | 209 | +25.2 | +2.9 |

## Evidence-driven error diagnosis

- Consistent positive total bias suggests inspecting the possession generator's pace, estimated shooting efficiency, free-throw trip rate, three-point mix and offensive-rebound chains. Which component caused each loss is NOT proven by final score alone.
- Large player-minute MAE and unconfirmed-lineup flags indicate uncertain rotations; compare to a separate pretip late forecast before claiming an injury effect.
- A one-point loss from a 70% favorite is a real error but does not by itself prove overconfidence. Use probability calibration.

## Guarded online scoring-bias experiment

- **Walk-forward games meeting the 12-prior-final gate:** 19.
- **Raw → shadow total MAE:** 16.253 → 14.296.
- **Improvement in MAE:** 1.957.
- **Positive dates:** 2/2.
- **Evidence gate:** PASSED (research only).
- No automatic release of corrections, odds, player props or winner probabilities. Candidate evaluated strictly against games after each of its actual training-time cutoffs.

## Data limitations

- Archive can contain corrected historical game data, which does not establish the original retrieval time for every feature.
- Game timestamps for original forecasts and first verified final retrievals are preserved; no hindsight revisions.
- Missing injury/lineup source is not proof that everyone played.
- No wagering or guaranteed accuracy.


## Legacy scoring shadow (unpromoted)

# NBA Engine — Continuously learned scoring shadow — 2026-12-04 ET

**Issued at:** 2026-12-04T19:20:01Z
**RESEARCH SHADOW ONLY:** original forecasts and win probabilities are unchanged. No betting or staking recommendation.
**Inputs:** original first-issue NBA model forecasts, source-verified final observations retrieved before issuance, and optional independent late pretip forecasts.

**Eligible prior verified games:** 87; raw historical residual (actual minus predicted): -12.30 total points.
**Shrunk, capped research correction:** -8.00 combined points, split evenly between teams and NEVER used to change win probabilities.
**Prequential accuracy evidence:** 19 validation games, 16.253 raw total MAE versus 14.296 shadow total MAE.
**Auto-release gate:** research test passed but still NOT PRODUCTION.

| Matchup IDs (away @ home) | Prediction version | Tip UTC | Source cutoff UTC | Raw away–home | Shadow away–home | Raw / shadow combined total | Model home win P |
|---|---|---|---|---|---|---|---:|
| team:nba:1610612755 @ team:nba:1610612737 | gpt-v2-research-0.1 | 2026-12-05T00:00:00Z | 2026-12-03T12:47:38Z | 116.3–118.4 | 112.3–114.4 | 234.7 / 226.7 | 53.7% (UNCHANGED) |
| team:nba:1610612759 @ team:nba:1610612742 | gpt-v2-research-0.1 | 2026-12-05T02:30:00Z | 2026-12-03T12:47:38Z | 119.0–113.1 | 115.0–109.1 | 232.1 / 224.1 | 38.2% (UNCHANGED) |

**Still-untipped original game forecasts:** 2.
**Already tipped at this run:** 0, not re-forecast.
**Important:** Learned totals are NOT source-priced betting lines. Player projections, margin and win odds are not modified.
The scoring adjustment must undergo larger prospective validation before any automatic promotion.



## Next experiments

Evaluate possession pace, efficiency and rotation error using identical cutoff-aligned games; compare Claude and GPT on the same stable game IDs and holdout outcomes, not whichever forecast appears more favorable. Preserve the original model and require prospective improvement before promoting a patch. [Weekly source](https://github.com/christianvittorio/nba-engine/blob/main/gpt_engine/v2/artifacts/reports/weekly_latest.md); [Shadow source](https://github.com/christianvittorio/nba-engine/blob/main/gpt_engine/v2/artifacts/reports/shadow_2026-12-04.md).
