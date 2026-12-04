# GPT_ENGINE_V2
Canonical new project. The legacy GPT engine (gpt_engine/) and Claude engine (nba_engine/) remain unchanged. Reuse their audited simulation/data primitives and read-only source observations; do not treat other model predictions as truth or merge ledgers.

## Library
All reports use Asia/Manila date and YYYY-MM folders:
- [Pregame](Library/Pregame/)
- [Player Props](Library/Player-Props/)
- [Moneyline](Library/Moneyline/)
- [Parlays](Library/Parlays/)
- [Niche](Library/Niche/)
- [Model Reviews](Library/Model-Reviews/)

The Actions workflow checks every hour, including after midnight Philippine time. Official UTC schedule is converted to Manila date; eligibility is first tip minus 2 hours until first tip. Actual GitHub cron starts may be delayed. A completed pretip package is immutable. Failed or incomplete attempts are attached as Actions artifacts, not marked complete. Manual recovery archives are explicitly labeled and never treated as frozen new predictions.

## Model / data boundaries
New pipeline uses existing possession simulator and source warehouse, but writes new forecasts and reports only inside GPT_ENGINE_V2. This is a new publication version, not evidence of improved model accuracy. Record commit, source cutoff, number of simulations and earlier model output separately. Claude's availability data may be reused by the existing source adapter; cross-model comparisons must use identical NBA game ID and pretip timestamp. No automatic promotion of experimental corrections.
 
## 70/70/70
Both over and under; exact line; current season >=70%, last 10 appearances >=7, >=70% against 10 favorable positional defenses, today's opponent in those 10, quote >=1.50, confirmed availability/lineup, minimum 5 DvP games. Missing evidence is CONDITIONAL, failures REJECTED. The existing NBA warehouse supports broad G/F/C only, so broad G/F rankings are clearly conditional rather than pretending PG/SG/SF/PF. Historical splits using current rankings are retrospective, not walk-forward. No 90% screen or minimum usage filter.
 
## Sources
Official NBA schedule via https://basketball-data.billmill.org/nba/stats/schedule ; NBA archive box scores and sportsdataverse roster labels via existing ingest; ESPN public scoreboard (https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard) offers game markets, not a complete player-prop feed. No provider prices are committed to public GitHub unless permission is established. A normalized licensed prop quote ledger can be provided through the GitHub secret GPT_V2_PROP_QUOTES_JSONL as a temporary input; stale or mismatched lines fail closed. This is an input bridge, not automated live player odds acquisition. Official injury and exact confirmed starting lineup feeds, fully granular DvP and licensed live player markets remain coverage blockers. No betting actions or validated edges are claimed.
 
## Run
Actions: .github/workflows/gpt-engine-v2-manila.yml. Locally from repo root: install gpt_engine/v2/requirements-test.txt; python -m GPT_ENGINE_V2.run gate; python -m GPT_ENGINE_V2.run build --db /tmp/nba-v2.sqlite --odds /tmp/odds.jsonl --output /tmp/gpt-v2-package. The workflow owns ingestion. Tests: python -m pytest -q GPT_ENGINE_V2/tests.
 
ChatGPT Library folders are separate from GitHub. GitHub Actions cannot write to a personal ChatGPT Library through an established connector; the GitHub Library is canonical independently of Plus.
