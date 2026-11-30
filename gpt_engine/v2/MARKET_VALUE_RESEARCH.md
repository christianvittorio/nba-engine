## December 1 2026 — top-10 defense-versus-position high-hit research

The original high-usage 90% season-hit scanner checked only the **five**
defenses allowing the most position-group production. The Nov 30 Eastern /
Dec 1 Philippines review requested widening this to the **ten** most permissive
defenses, while retaining the five worst as a separately labeled priority tier.
The live daily workflow now defaults to `max_defense_rank=10`; the CLI flag
`--max-defense-rank 5` reproduces the former stricter screen. Each row labels
`TOP_5_MOST_ALLOWED` or `RANKS_6_TO_10`, with its exact 30-team stat-specific
rank, sourced usage, 90%+ current-season historical hit frequency, last five
and minutes/availability source limitations.

This uses only published broad **G / F / C** role labels and source-backed
defense allowed per-48 ranks. It does **not** invent PG/SG/SF/PF/C rankings,
nor does it scrape/republish Hashtag Basketball's five-position data.
The precise same-book, before-cutoff, TWO independent alt-prop-leg
requirements remain unchanged. When exact sportsbook alternate lines and
source prices cannot be verified, there is **NO SOURCE-VERIFIED PARLAY**.
If any required prior finalized game box is missing, players on affected
teams are excluded; a perfect-looking 18/18 earlier snapshot cannot be
silently treated as complete after the next run detects missing prior finals.
No money wagered, automated wagering or stake sizing.

# GPT v2 — sportsbook market value research lane


## November 29 internal reliability audit and patches

The daily pipeline was audited after an actual GitHub scheduled failure on
November 26, 2026 (U.S. Eastern Thanksgiving, **zero NBA games**):
the early no-game branch of the high-usage DvP alt-prop scanner returned
a partial JSON schema without `actionable`. The next workflow audit
accessed `alt["actionable"]` and raised `KeyError: actionable`, although
the original day's game forecasts and unified Markdown had rendered.
That was a **pipeline bug**, not a defective sports prediction.

The scanner now returns the same fail-closed output contract for game and
no-game slates: `research_only=true`, `actionable=false`,
`betting_recommendation=null`, full metadata, empty candidate/price/parlay
arrays, and `NO_UPCOMING_PRETIP_GAMES`. Regression tests exercise the
NBA holiday date and offseason as well as Markdown rendering. A legitimate
no-game day remains a successful run, not a forced parlay.

The live ESPN capture has also demonstrated a different state:
**24 source bookmaker quotes captured, zero quote observations available
before the immutable forecast cutoff**, and no priced parlay. The
point-in-time rule is deliberate: provider prices observed *after*
a frozen prediction must never be silently retroactive inputs.
Rather than weaken this check, the daily audit log and each public
unified Markdown now distinguish the following source coverage states:

- `NO_PROVIDER_QUOTES_CAPTURED`: genuinely no quotes returned.
- `ZERO_QUOTES_ELIGIBLE_AT_IMMUTABLE_FORECAST_CUTOFF`: some real
  quotes were captured but cannot be paired with original frozen forecasts.
- `CUTOFF_ELIGIBLE_QUOTES_EXIST`: as-of quotes exist, even if there
  are no positively screened selections.

The private workflow prints only **counts and exclusion-reason categories**
such as `QUOTE_NOT_AVAILABLE_AT_FORECAST_CUTOFF`, never the original
bookmaker line/price feed. The public dated Markdown reports source
coverage and per-day reason counts as transparency. Historical snapshots
are never rewritten to solve missing odds, and zero qualified market
prices are not confused with zero actual sportsbook products.

**Model quality is already independently graded on verified completed
games** (latest inspected run: 46 source-backed finals), but was not
exposed in the unified Markdown. We now display cumulative frozen
home-win probability Brier score and log loss from that existing
outcome audit whether or not sportsbook quotes are available, always
stating the sample count and minimum 200-game review gate.
These numbers are research evaluation only and should be compared with
a contemporaneous bookmaker baseline before any claim of model
superiority or profitability. No automatic retraining/promotion.

---

## Archived unified daily Markdown (new default)

The daily V2 workflow already writes a dated detailed game-simulation Markdown:

- **gpt_engine/v2/artifacts/reports/daily_YYYY-MM-DD.md** (Eastern date)

After sportsbook comparisons, highest-hit singles, game parlay research,
usage/DvP 90%-hit player alt screening, and outcome validation, the workflow
now ALSO generates and automatically commits:

- **gpt_engine/v2/artifacts/reports/research_YYYY-MM-DD.md**

This consolidated report includes source and timestamp health, historical
final-boxscore coverage, named-book market availability, the best model-ranked
priced singles, the highest independent modeled hit-chance parlay specific to
that day's slate, high-usage vs bottom-five G/F/C defensive player-alt
candidates with exact past hit counts, confirmed vs missing alternate prices,
independent outcome grading and the complete original game-by-game
simulation report with its injury/lineup and situational information.

A two-Eastern-day pipeline makes TWO separate research Markdown reports.
The top parlay for one date is never recycled into the other date.
**No raw provider prices or sportsbook vendor payloads are published**;
derived probabilities and EVs remain research-only and uncalibrated.
Missing alt-prop prices are reported as NO SOURCE-VERIFIED
ALTERNATE-PROP PARLAY, not fabricated. Missing original daily forecast
Markdown makes the consolidated run fail safely.

The original per-game JSON snapshots and forecast ledger remain immutable.
Scheduled/non-PR GitHub runs commit both dated Markdown views; PR CI
attaches the reports as a temporary verification artifact.

CLI: python -m gpt_engine.v2.daily_master_report --db /tmp/gpt-v2-daily.sqlite
--report-dir gpt_engine/v2/artifacts/reports --asof-report
/tmp/gpt-v2-market-asof-latest.json --parlay-json
/tmp/gpt-v2-parlay-research-latest.json --alt-prop-json
/tmp/gpt-v2-usage-dvp-alt-prop.json --evaluation-json
/tmp/gpt-v2-market-evaluation-latest.json

### Hashtag Basketball DvP: five-position source-readiness

The supplied page is https://hashtagbasketball.com/nba-defense-vs-position.
Its publicly discoverable material describes PG/SG/SF/PF/C defensive
stats allowed per 48 minutes, including PTS, REB and AST. This is
more granular than our current independently archived G/F/C role groups.

**It is an external research cross-check, NOT an input to the engine.**
Direct page access has returned HTTP 403. No documented permission or
licensed automatic API/export or commercial data reuse has been verified,
and the source does not furnish a verifiable point-in-time snapshot
through our existing free pipeline. We do not bypass access controls,
republish its table, mislabel historical numbers as pretip sourced or
guess players' PG/SG/SF/PF identities.

Future authorized integration needs: permitted source data access,
timestamped immutable snapshots, unambiguous per-player five-position
mappings, complete 30-team x 5-position defense coverage by each stat,
clear per-48 metric semantics, as-of cutoffs, and source provenance.
Until then the engine conservatively uses observed G/F/C data.

---

## Usage-led 90% season-hit alternate player prop watchlist

New experimental, **research-only** scanner:
`python -m gpt_engine.v2.alt_prop_research`. It reads the existing NBA
SQLite warehouse, original pregame stat samples and (when available) actual
independently captured alternate player prop odds.

**Hard qualification requirements**

- Current season: at least **12 completed prior games** for this player on
  the actual team in today's game, with a credible recent minutes record;
  no after-tip or same-day box scores. Crucially, when any prior scheduled
  team game has an original tip at least four hours in the past but is
  still missing its finished box score in the source archive, that team's
  season hit-rate candidate is **excluded**. A stale corrected archive
  cannot turn 11/13 into a false 12/12 result.
- High usage: at least **24% weighted observed/estimated usage**, and
  top **two** of the team's qualified rotation players by season usage.
  Published `usg_pct` is used when present; otherwise a documented
  box-score FGA + .44 FTA + TOV and team denominator approximation is used.
  Neither is a future usage guarantee.
- Position matchup: opponent must rank **bottom five defensively for
  this statistic** among all 30 teams, defined as the five teams
  allowing the *most* PTS / AST / REB per 48 group minutes. Only unambiguous
  published **G / F / C** roster labels are currently supported.
  Missing or ambiguous PG/SG/SF/PF labels are **never guessed**. The
  defensive metric is opposing players' box-score productivity by broad
  position, **not attribution to a specific defender**.
- Alternate OVER stat line: highest meaningful half-point PTS / AST /
  REB threshold historically beaten in **at least 90%** of observed
  current-season games, with last-five observed hit rate >=80%.
  Defaults prevent trivial `over 0.5` ladders. Displays exact hit counts,
  not just percentages, and a descriptive Wilson confidence bound.
- Player flagged **out, doubtful or questionable** in a sourced pregame
  injury snapshot is omitted. Unknown/no snapshot means *unconfirmed*
  and must not be presented as a confirmed starter.
- Same-opponent hit counts are reported separately. One or two historical
  games versus tonight's opponent are **not** described as 90% H2H proof.

**Odds and parlay treatment**

The threshold derived from historical stats is explicitly an
**UNPRICED statistical alt line**, not a guarantee a bookmaker offers
it. The anonymous ESPN feed previously used for the daily run only
demonstrated regular game moneyline/spread coverage. It has not
demonstrated free reliable alternate player prop coverage.

The optional event-scoped The Odds API normalizer now recognizes
`player_points_alternate`, `player_assists_alternate` and
`player_rebounds_alternate` **if** an original provider response is
separately available; this does not require users to register or buy
anything for ordinary daily scans. It does not magically make those
alt odds available for free. Standard and alternate contracts use
separate market identities.

For an actual **source-priced** two-leg parlay, we additionally
require two opposing side prices at the exact alternate threshold
from one named sportsbook, a player-ID and NBA game-ID match,
retrieval BEFORE the immutable model cutoff, supported player
statistic simulation histograms, positive raw model EV, two different
games, and the same Eastern slate date. We never combine two player
props from the same game using independence arithmetic.

If the exact odds or valid defense rankings cannot be verified,
the scanner outputs a watchlist (or no verified candidates),
**not** made-up odds or a forced parlay. This can legitimately output
`STATISTICAL_WATCHLIST_ONLY` or `NO_VERIFIED_90_PERCENT_MATCHUP`.

Do not read observed 90% season hits as a 90% probability next game.
Choosing the highest line *after viewing the same game logs*
creates selection bias, and 12/12 has a Wilson 95% lower descriptive
bound well below 90%. The opponent's defense role label and expected
minutes introduce further uncertainty. Research outputs are never
approved wagering advice and cannot demonstrate profitable ROI.

Files generated within each scheduled daily run, not published:
`/tmp/gpt-v2-usage-dvp-alt-prop.json` and
`/tmp/gpt-v2-usage-dvp-alt-prop.md`. The GitHub CI log shows a
redacted count and candidate overview with actual source quality flags.

```bash
python -m gpt_engine.v2.alt_prop_research \
  --db /tmp/gpt-v2-daily.sqlite \
  --forecast-ledger gpt_engine/v2/artifacts/forecast_log.jsonl \
  --odds-ledger /tmp/gpt-v2-odds-log.jsonl \
  --root . \
  --output-json /tmp/gpt-v2-usage-dvp-alt-prop.json \
  --output-md /tmp/gpt-v2-usage-dvp-alt-prop.md
```

---

## Daily high-hit singles + small-positive-EV parlay research

The no-key daily engine outputs **two separate rankings**, both using only
original bookmaker prices captured and reconciled before the frozen model
forecast cutoff:

1. **Best single-game markets by modeled winning probability.** Requires a
   recorded two-sided bookmaker line, minimum **55% raw simulator win/cover
   probability**, minimum **+0.1% model-estimated net ROI**, and one selected
   market per game so the shortlist never repeats the same matchup. Shows the
   probability of winning, bookmaker break-even probability, handicap, source
   bookmaker and raw model EV. Ties use modeled EV; the top metric is the
   win/cover probability, not payout.
2. **Best 2–3-leg same-sportsbook parlay by modeled joint winning
   probability.** Every leg must clear the same small positive EV floor.
   This includes 0.1%–1% hypothetical EV outcomes previously excluded by
   our higher threshold. ROI breaks ties; it is never the main target.

The engine can return **NO_QUALIFYING_SINGLE** and
**NO_QUALIFYING_PARLAY** rather than manufacture a selection.

Safety and correctness checks: one actual named sportsbook per ticket,
all legs from the same Eastern slate date and different NBA games, at most
a 10-minute gap between their bookmaker snapshots, prices retrieved by the
frozen forecast cutoff, original quote at most 30 minutes old, complete
no-vig pairing, no player props and no same-game correlation assumptions.
Default individual decimal odds <=5.0 and minimum joint parlay win probability
10% are screening rules, not recommended wagering thresholds.

For distinct games under a simplifying independence assumption:

```
P(all legs win) = product(P_i(win))
Decimal payout if all win = product(decimal_odds_i)
Push-aware estimated net ROI = product(P_i(win)*odds_i + P_i(push)) - 1
```

Whole-line pushes refund the affected leg rather than counting as a loss.
The individual and joint probabilities are **UNCALIBRATED simulation
frequencies**; positive apparent EV does not demonstrate a real advantage.
Player-availability conflicts, lineup assumptions and totals calibration
remain open research limitations.

Outputs remain private: `/tmp/gpt-v2-parlay-research-latest.json` and
`/tmp/gpt-v2-parlay-research-latest.md`. The workflow logs only a
redacted summary of matchup names, market types, selections, handicaps,
model probabilities, break-even thresholds and research EV estimates.
Raw provider prices are not published to the GitHub repo. No money is
wagered, no staking advice is generated, and returned candidates always
have `actionable:false` and `betting_recommendation:null`.

```bash
python -m gpt_engine.v2.parlay_research \
  --asof-report /tmp/gpt-v2-market-asof-latest.json \
  --date 2026-11-21 \
  --output-json /tmp/gpt-v2-parlay-research-latest.json \
  --output-md /tmp/gpt-v2-parlay-research-latest.md
```

---

## ZERO-SETUP automatic odds research — current default

**No account, no payment, no API key, no manual pasted odds.**

`public_espn_odds.py` captures NBA odds from ESPN's publicly accessible
NBA scoreboard JSON, with **at most two date-scoped HTTP requests per
scheduled run**. The existing GitHub Actions daily workflow:
1. Builds our NBA research warehouse;
2. Tries the public scoreboard for the current and next Eastern dates;
3. Records only *actually observed*, named-book, pretip prices with
   their real retrieval timestamps and verified official NBA IDs;
4. Freezes new GPT v2 model forecasts;
5. Compares available odds with those forecasts, calculates **research**
   moneyline/spread/total EV where exact probabilities exist, and grades
   independently sourced final game scores.

It runs without secrets or user actions **after the draft PR has passed
tests and been merged**. The normal daily forecast schedule remains
unchanged. Failed public data retrieval reports an explicit error and
continues with zero quotes; it never fabricates bookmaker prices.

### Critical limitations of no-signup prices

ESPN's public odds fields are undocumented, can change or disappear, and
typically contain one named sportsbook (often DraftKings) rather than
all five originally requested (FanDuel, Stake, MelBet, 1xBet, bet365).
**We cannot promise five named books for zero cost and zero user setup**.
We select only the verified books actually returned, which may be zero,
rather than inventing prices or bypassing access restrictions.
Market odds are only eligible when observed and retrieved *before* the
immutable model forecast cutoff.

The public scoreboard endpoint does not always provide source quote
`lastModified`. When it does not, the record states
`source_modified_unknown`, uses our **actual retrieval instant** as the
price observation time, and never claims it was the source's publication
time. Only explicit full-game market prices are recorded. Unquoted
spread or total sides are omitted.

**This is internal/noncommercial research only.** Public web access is
not a commercial reuse license. No raw odds or keys are stored in the
public GitHub repo, and provider commercial rights must be reviewed
before future product distribution.

An unattended scheduled run cannot guarantee a free third-party feed
will always be reachable, and it cannot retroactively capture odds
that were never available when an original model prediction was frozen.

### No-setup run commands (for maintainers / CI, NOT required of the user)

```bash
python -m gpt_engine.v2.public_espn_odds \
  --nba-db /tmp/gpt-v2-daily.sqlite \
  --ledger /tmp/gpt-v2-odds-log.jsonl \
  --report /tmp/gpt-v2-odds-capture.json

python -m gpt_engine.v2.five_book_board \
  --asof-report /tmp/gpt-v2-market-asof-latest.json \
  --book-set observed \
  --output-json /tmp/gpt-v2-observed-books.json \
  --output-md /tmp/gpt-v2-observed-books.md
```

An offline JSON fixture with an accurate recorded retrieval timestamp is
also supported for deterministic tests. The older `hoopsapi_free.py`
and paid-provider adapters remain **optional inactive research
prototypes**; they are not part of the automatic zero-setup workflow.

ESPN source: https://www.espn.com/nba/scoreboard
Reference endpoint:
https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard

---

This component compares **actual timestamped bookmaker quotes** with
**separately supplied line-specific probability estimates**. It computes
break-even probabilities, a two-sided proportional no-vig benchmark, raw
expected return per unit wager, and conservative expected return where
a lower uncertainty bound was provided. It does **not** scrape prices,
automatically choose a sportsbook, place bets, or claim that the current
GPT v2 possession simulator has been calibrated for betting.

## How this connects to the NBA engine

1. Existing `daily_publish.py` writes immutable pre-tip per-game forecasts
   and `forecast_log.jsonl` entries. **Do not replace or rewrite these.**
2. A separate market-odds adapter (future work) captures licensed/live
   pre-tip prices with sportsbook, market identity, both sides where
   available, observed UTC timestamp and source provenance.
3. A probability adapter (future work) produces probabilities for each
   exact market/outcome/line from a calibrated and independently tested model.
   It must not silently treat research-only Monte Carlo frequencies as
   forward-validated probabilities.
4. `market_value.py` joins snapshots by game, market ID, selection,
   exact handicap/total line and player ID, then evaluates matched prices.
5. An independent follow-up evaluator must retain opening/closing odds,
   timestamped availability, final outcomes, closing-line value (CLV),
   Brier/log loss, calibration by market and time, slippage and realized
   settlement results. Never backfill historical prices with current lines.

**Why a separate file?** Initial game forecasts are immutable. Market
quotes can change many times before tip, so store them in a separate
append-only market snapshot ledger and tie each snapshot to the original
prediction ID and timestamps. Do not mix source cutoffs.

## Input contracts

A quote JSON file has `{"quotes":[...]}`; a probability file has
`{"predictions":[...]}`. Every row must include:
- `game_id`, `market_id`, `market_type`, `selection`, `tip_utc`;
- quote: `book`, `observed_at_utc`, `decimal_odds`;
- prediction: `asof_utc`, `model_version`, `probability`,
  `calibration_status`.

For handicaps/totals/props also include the **exact numeric line**.
For player props, include stable `player_id`. Use identical
`market_id` for both sides of the exact two-way contract. The
`spread` market records selection `home` at its signed line and
`away` at the opposite signed line; the `total` and `player_prop`
markets use selections `over`/`under` at the same line.
A multi-outcome or odds-boost contract must not masquerade as a
two-way moneyline contract.

Model statuses:
- `uncalibrated`: current possession simulation and other unvalidated outputs.
- `research_calibrated`: calibrated historical research challenger only.
- `forward_validated`: externally demonstrated prospective validation,
  documented with `validation_reference`. This module does not verify
  the evidence independently. Also provide `probability_lower`, a
  defensible uncertainty bound, to obtain a REVIEW signal.

### Synthetic example (NOT REAL ODDS OR PREDICTIONS)

```json
{
  "quotes": [
    {
      "game_id": "game:nba:EXAMPLE", "market_id": "example:moneyline",
      "market_type": "moneyline", "selection": "home", "line": null,
      "book": "DEMO-BOOK", "decimal_odds": 2.00,
      "tip_utc": "2026-12-01T01:00:00Z",
      "observed_at_utc": "2026-11-30T21:05:00Z"
    },
    {
      "game_id": "game:nba:EXAMPLE", "market_id": "example:moneyline",
      "market_type": "moneyline", "selection": "away", "line": null,
      "book": "DEMO-BOOK", "decimal_odds": 1.80,
      "tip_utc": "2026-12-01T01:00:00Z",
      "observed_at_utc": "2026-11-30T21:05:00Z"
    }
  ]
}
```

```json
{
  "predictions": [
    {
      "game_id": "game:nba:EXAMPLE", "market_id": "example:moneyline",
      "market_type": "moneyline", "selection": "home", "line": null,
      "model_version": "DEMO-UNVALIDATED",
      "asof_utc": "2026-11-30T21:00:00Z",
      "tip_utc": "2026-12-01T01:00:00Z",
      "probability": 0.58, "probability_lower": null,
      "calibration_status": "uncalibrated"
    }
  ]
}
```

Run with prepared JSON inputs:

```bash
python -m gpt_engine.v2.market_value --quotes /tmp/odds.json --predictions /tmp/probabilities.json --output /tmp/value.json
python -m pytest -q gpt_engine/v2/tests/test_market_value.py
```

## Interpretation and safeguards

- Decimal odds `O` imply a break-even chance of `1/O`.
- Without pushes, estimated ROI is `p_win * O - 1`. For whole-number
  spreads, totals or props that can settle as pushes (stake returned),
  **explicitly supply** `push_probability` from the same scenario model;
  estimated ROI becomes `p_win * O + p_push - 1`. If missing, an integer
  line is flagged `MISSING_PUSH_PROBABILITY` and cannot produce a review
  signal. The raw `1/O` break-even rate is **conditional on no push**;
  the unconditional win-probability threshold is `(1-p_push)/O`.
  These figures are **before** costs, slippage, tax or limit constraints.
- Two opposing quotes from **the same book, observed time, and exact
  market line** produce no-vig probabilities `(1/O_side) / sum(1/O)`.
  The no-vig baseline is not itself the true underlying probability;
  proportional de-vig is only one possible method.
- A positive raw ROI estimate is **never** promoted directly into a
  validated betting recommendation. Today's live simulator is
  uncalibrated and will show `RESEARCH_ONLY`.
- Conservative lower-bound EV credits no pushes unless uncertainty
  in push probability has itself been validated, preventing optimistic
  edge labeling.
- `REVIEW_POSITIVE_EV` requires externally documented forward validation,
  a probability lower bound, snapshot proximity and a lower-bound ROI of
  at least 2% (a research screening parameter, not a profitable strategy).
- Market quotes and predictions more than 30 minutes apart are
  `STALE_COMPARISON`; even within this window, new injury or roster news
  may invalidate comparison and needs human review.
- Do not use outcomes, closing odds or post-tip information to construct
  a pre-tip model probability. Do not grade bookmaker value performance
  until the source and time-stamped odds history are sufficient.

## Next production gates

- Select a licensed odds provider and document its sports-data rights,
  permitted caching and distribution conditions for the Philippines and
  any intended future markets.
- Map bookmaker team/player IDs, spread orientation, regulation vs OT,
  prop settlement/void rules, opening/current/closing price identity,
  and injury announcement times to canonical contracts.
- Independently validate win/spread/total/prop probability calibration,
  scoring distributions and posterior/empirical uncertainty by market.
- Record what prices were *actually available* at the forecast cutoff,
  compare CLV and outcomes, and log both paper-tracked and executable-price
  discrepancies across a meaningful prospective sample.
- Add measured net returns and risk limits only after external prospective
  validation. No automatic wagering.

## New v0.2 pipeline implementation — November 21, 2026

The research implementation now includes:
- `odds_map.py`: strict NBA team+tip canonical mapping using the existing
  `games`/`teams` warehouse tables. All 30 NBA teams are recognized by
  approved full-name/abbreviation aliases; ambiguous or swapped games are
  skipped. No player ID is guessed.
- `odds_ingest.py`: opt-in The Odds API v4 live client, source- and
  retrieval-timestamp verification, known market normalization and a
  quote-ID-keyed append-only JSONL ledger. Default markets are featured
  `h2h`, `spreads`, `totals`. Props (`player_points`,
  `player_rebounds`, `player_assists`, `player_threes`) require the
  event-specific API and an explicit provider-player-to-NBA-ID map.
- `market_run.py`: pre-cutoff quote selection, strict frozen prediction
  joining, experimental moneyline implied-return comparison, separate
  projected spread/total/player-stat point differences. **No EV is inferred
  from point means without a line-specific probability distribution.**
- `market_results.py`: source-backed, postgame warehouse outcome export.
  Only reconciled team boxscores are eligible; unresolved player
  appearances are never treated as verified DNPs.
- `market_grade.py`: after-game settlement, hypothetical paper ROI,
  per-game Brier/log loss, optional pre-specified reference-book no-vig
  comparison, and same-book same-line *actually captured pretip* CLV.
- `forward_calibration.py`: chronological Platt probability research with
  explicit artifact-issuance vs holdout-forecast chronology. Results remain
  research-only even if the historical error improves.
- A GitHub Actions CI regression suite and optional integration into the
  independent GPT v2 daily GitHub workflow.

**These new steps have not been promoted to production**, and do not
retroactively create prices or calibration that were never captured.

### INACTIVE OPTIONAL PAID ADAPTER: credentials and API costs

Set the GitHub repository Actions secret `THE_ODDS_API_KEY` or export the
same environment variable to use live ingestion. **Never commit the key**.
Without it, no request is made. The API uses quota-based billing; the
scheduled feature only requests NBA h2h/spreads/totals in `us` region.
Event-level prop queries require a separate explicit run and may cost more.

Official provider documentation:
- https://the-odds-api.com/liveapi/guides/v4/
- https://the-odds-api.com/terms-and-conditions.html

Provider terms presently permit derived research and analytic products
under conditions, but not resale as a competing raw odds feed. Confirm
current service terms and local legal requirements before distributing
a commercial version. Do not claim all bookmakers are available to
people in a particular country.

### End-to-end manual run

Run from repository root after building an NBA SQLite warehouse as
documented in `DAILY_REPORTS.md`. For a real API run, supply the key
through the environment and use:

```bash
python -m gpt_engine.v2.odds_ingest \
  --nba-db /tmp/gpt-v2-daily.sqlite \
  --ledger /tmp/gpt-v2-odds-log.jsonl \
  --report /tmp/odds_ingest_report.json \
  --markets h2h,spreads,totals --region us

python -m gpt_engine.v2.daily_publish \
  --db /tmp/gpt-v2-daily.sqlite --n 1000

python -m gpt_engine.v2.market_run \
  --forecast-ledger gpt_engine/v2/artifacts/forecast_log.jsonl \
  --root . \
  --odds-ledger /tmp/gpt-v2-odds-log.jsonl \
  --output-json /tmp/nba_market_asof.json \
  --output-md /tmp/nba_market_asof.md

python -m gpt_engine.v2.market_results \
  --db /tmp/gpt-v2-daily.sqlite --output /tmp/nba_verified_finals.json

python -m gpt_engine.v2.market_grade \
  --asof-report /tmp/nba_market_asof.json \
  --odds-ledger /tmp/gpt-v2-odds-log.jsonl \
  --finals-json /tmp/nba_verified_finals.json \
  --output /tmp/nba_market_grades.json
```

**Order is essential**: the odds must be fetched and locally captured
before the forecast cutoff. Historical quotes merely timestamped before
a forecast but first retrieved afterwards are ineligible at that
forecast cutoff. On repeat runs, new odds snapshots can become useful
for a later new model version, or closing-line analysis, but cannot
overwrite the original forecast or be injected into its as-of EV report.

### Offline / no-key source replay

Save a **genuinely captured** The Odds API JSON response to
`/tmp/provider_saved.json`. In offline mode, explicitly provide the
timestamp when it was actually retrieved; do not invent a capture time.

```bash
python -m gpt_engine.v2.odds_ingest \
  --source-json /tmp/provider_saved.json \
  --retrieved-at-utc 2026-11-21T20:05:00Z \
  --nba-db /tmp/gpt-v2-daily.sqlite \
  --ledger /tmp/nba_odds_test_ledger.jsonl \
  --report /tmp/nba_odds_test_report.json
```

For a stable fixture/mapped-player experiment, supply `--event-map`
with `{"events":{"<provider_event_id>":{...}}}`. Required mapped
fields: `game_id`, `home_team`, `away_team`, `tip_utc`, and
`settlement_scope:"full_game_including_ot"`. Optional `players`
maps exact provider player names to preverified canonical NBA player IDs.

### Forward model-calibration evaluation

Once there are **80 or more** independently recorded frozen forecast
outcomes with both home wins and away wins in the calibration window,
and a separate later holdout, run:

```bash
python -m gpt_engine.v2.forward_calibration \
  --forecast-ledger gpt_engine/v2/artifacts/forecast_log.jsonl \
  --root . --finals-json /tmp/nba_verified_finals.json \
  --calibration-before 2027-02-01T00:00:00Z \
  --holdout-from 2027-02-15T00:00:00Z \
  --holdout-before 2027-06-01T00:00:00Z \
  --output /tmp/nba_forward_calibration_research.json
```

Those dates illustrate the *format only*. Do not choose or change
cutoffs after seeing holdout results. A calibrator fitted retrospectively
after those holdout predictions were issued is marked **NOT
PROSPECTIVELY TRAINED**, regardless of score improvements. No automatic
deployment follows a successful historical test.

### Daily GitHub Actions behavior

The existing `gpt-v2-daily-report.yml` workflow now:
1. Builds the NBA source warehouse as before;
2. Fetches ESPN's public pretip NBA odds without an account or secret;
   if the public feed is unavailable, records the failure and zero prices;
3. Generates immutable first-issue pretip forecasts as before;
4. Publishes a *separate* model-vs-market Markdown/JSON with no EV on
   markets where the exact-line probabilities are unavailable;
5. Exports verified finals and grades captured market records for the
   **same workflow run**, writing paper-only grading output in /tmp; and
6. Pushes only the original forecast artifacts, **never** raw sportsbook
   snapshots or complete bookmaker tables to our public GitHub repository.

Scheduled runs only execute this workflow after the PR is reviewed and
merged to the default branch. Default simulation, separate Claude
reports and core model parameters are unchanged.

### Release gates still missing

- Reliable permitted public odds access and independently documented
  commercial redistribution rights (not assumed).
- Forward sample sizes, locked holdout dates and reproducible evaluation
  showing calibrated probabilities outperform a market baseline after costs.
- Live exact-line spread/total/prop probabilities and their push mass;
  means or central prediction intervals alone cannot provide these.
- Timestamped lineup/availability changes and a model reforecast
  ledger that never overwrites the first issued forecast.
- Independently verified settlement/scoring, including any historical
  score-identity failures and special bookmaker prop void rules.
- Market access, country-level availability, product terms and legal review.
- GitHub Actions CI/polling smoke run verification. No success is
  claimed until actual runs are inspected.

### CRITICAL: public-repository and provider-license safeguard

`christianvittorio/nba-engine` is a **public repository**. The daily
GitHub workflow therefore keeps provider raw quotes, full per-book
comparisons and grading details in the *ephemeral runner filesystem*
(`/tmp`) and **does not commit or upload them**. Only a small
non-price summary is printed to workflow logs. A standalone user may
use a secure private local ledger, but must not `git add` that raw
provider file to the public repository.

This safety-first behavior means later scheduled runs **do not currently
share one durable odds history**. Multi-run opening/closing snapshots,
paper results and full CLV require a separately approved access-
controlled storage target and appropriate terms review. Do not
describe cross-run CLV as operating automatically yet.

If we later choose a persistent destination (e.g. a private database),
the same ingestion/compare/grade modules support reuse of the
append-only JSONL ledger without altering immutable forecasts.

### Line-specific research probabilities (new)

The default simulator's RNG and physical possession mechanics remain
unchanged. Newly issued GPT v2 forecast JSON can optionally preserve
histograms of **actual sampled score margins, full-game totals, and
individual PTS/REB/AST/3PM**; this is enabled only for new first-issue
forecasts in `research.run_day`.

`market_probabilities.py` counts win, loss and (for whole-number
lines) push outcomes at each bookmaker's **exact offered line**. The
probability is an empirical Monte Carlo frequency, **not a calibrated
market edge**. Uncertain player minutes remain conditional research.

Older immutable forecasts without these histograms are not rerun or
backfilled. The new `market_run` computes research-only EV for all
supported markets when a histogram exists; otherwise it displays point
differences only, explicitly reporting that a line-specific probability
is unavailable. `market_grade` evaluates categorical WIN/PUSH/LOSS
probability scoring without counting multiple bookmakers as
independent model predictions.


## Five named sportsbooks: FanDuel, Stake, MelBet, 1xbet, Bet365

An additional provider adapter, `odds_api_io.py`, targets Odds-API.io
v3 because its November 2026 coverage list explicitly includes all five
books in a single API. This is a **separate provider** from
`odds_ingest.py` (The Odds API). We do not blend bookmaker prices
without preserved provider provenance and timestamps.

Current requested books (case-sensitive API names):
`FanDuel,Stake,MelBet,1xbet,Bet365`.

The official /v3/events + /v3/odds/multi workflow uses up to 10
events per request, with `ML,Spread,Totals` markets. Player props
are currently supported only when explicitly mapped and available;
the v3 five-book adapter deliberately does not infer generic "Player
Props" into player/market identities.

The adapter:
- Restricts to pending NBA league events and verifies the NBA warehouse
  home/away teams and UTC tipoff, never guessing from city/date alone;
- Excludes already-live events, three-way regulation-only ML, invalid
  prices, incomplete 2-sided spread/total pairs and missing quote
  source timestamps;
- Maps source home handicap (`hdp`) and total line (`max`) into
  exact signed handicaps and totals;
- Records every named sportsbook independently, leaving absent books
  empty instead of inventing odds;
- Reuses the immutable quote ledger, frozen forecast comparison and
  research EV evaluator;
- Produces `five_book_board.py` reports with one column per sportsbook
  plus actual best available price, without mixing different markets
  or point lines.

### Live five-book data

The API key **must be supplied externally**, and is never written into
source code or GitHub commits. For local or securely deployed runs:

```bash
export ODDS_API_IO_KEY="KEY_FROM_PROVIDER"
python -m gpt_engine.v2.odds_api_io \
  --nba-db /tmp/gpt-v2-daily.sqlite \
  --ledger /tmp/gpt-v2-odds-log.jsonl \
  --report /tmp/gpt-v2-five-book-capture.json

python -m gpt_engine.v2.market_run \
  --forecast-ledger gpt_engine/v2/artifacts/forecast_log.jsonl \
  --root . \
  --odds-ledger /tmp/gpt-v2-odds-log.jsonl \
  --output-json /tmp/gpt-v2-market-asof-latest.json \
  --output-md /tmp/gpt-v2-market-asof-latest.md

python -m gpt_engine.v2.five_book_board \
  --asof-report /tmp/gpt-v2-market-asof-latest.json \
  --output-json /tmp/gpt-v2-five-book-board.json \
  --output-md /tmp/gpt-v2-five-book-board.md
```

**Historical note:** The paid five-book `odds_api_io.py` adapter
remains available as an inactive research option, but the scheduled
workflow no longer uses it or requests its key. The scheduled collector
now uses `public_espn_odds.py` with no API key or signup. Price data and
details stay in /tmp, never uploaded to this public repository.

Pricing and terms, which may change, must be reviewed before subscribing:
https://docs.odds-api.io/ (5-bookmaker Starter currently advertised as
£99/month). There is no new free API key plan presently advertised.
Check each book and basketball NBA league market availability against
actual authenticated API responses; listed provider support is not
proof that every book quotes every game.

The official source references:
- https://docs.odds-api.io/quickstart
- https://docs.odds-api.io/guides/fetching-odds
- https://odds-api.io/sportsbooks/fanduel
- https://odds-api.io/sportsbooks/stake
- https://odds-api.io/sportsbooks/melbet
- https://odds-api.io/sportsbooks/1xbet
- https://odds-api.io/sportsbooks/bet365

### Offline five-book test

For a genuine saved provider response, create a JSON file containing
`{"events":[...],"odds":[...]}`, preserving the original
time of retrieval. Provide a correct, verified NBA warehouse and run:

```bash
python -m gpt_engine.v2.odds_api_io \
  --nba-db /tmp/gpt-v2-daily.sqlite \
  --fixture-json /tmp/saved_five_book_api.json \
  --retrieved-at-utc 2026-11-21T20:05:00Z \
  --ledger /tmp/five_book_offline.jsonl \
  --report /tmp/five_book_offline_report.json

python -m pytest -q \
  gpt_engine/v2/tests/test_odds_api_io.py \
  gpt_engine/v2/tests/test_five_book_board.py
```

The offline tests use **synthetic NBA game and price fixtures**. They
prove normalization and safeguards only, not that a live authenticated
five-book request succeeded, or that the model's EV is profitable.
