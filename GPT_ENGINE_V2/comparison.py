"""Cutoff-aware comparison of independent model outputs, no ensemble by fiat."""
from pathlib import Path
from datetime import datetime
import re,json
from gpt_engine.v2.contracts import utc
from gpt_engine.v2.odds_map import abbreviation
ROOT=Path(__file__).resolve().parents[1]
CLAUDE=ROOT/"nba_engine/artifacts/reports"
def comparison(game,doc,names,all_games):
    tip=utc(game["tip_utc"])
    base=doc["result"]
    rows=[{"model":"possession baseline","p_home":base["home_win_probability"],"cutoff":doc["cutoff_utc"]}]
    c=doc.get("team_ensemble_shadow")
    if c:rows.append({"model":"trained team ensemble","p_home":c["home_win_probability"],"cutoff":c["feature_cutoff_utc"]})
    e=doc.get("event_rate_shadow")
    if e:rows.append({"model":"fitted event-rate Monte Carlo","p_home":e["home_win_probability"],"cutoff":e["feature_cutoff_utc"]})
    old=ROOT/"gpt_engine/v2/artifacts/reports"/(game["game_date_eastern"]+"_"+game["game_id"].replace(":","-")+".json")
    if old.is_file():
        d=json.loads(old.read_text())
        if d["game_id"]==game["game_id"] and utc(d["cutoff_utc"])<tip:rows.append({"model":"legacy GPT","p_home":d["result"]["home_win_probability"],"cutoff":d["cutoff_utc"]})
    path=CLAUDE/("forecasts_"+game["game_date_eastern"]+".md")
    if path.is_file():
        txt=path.read_text()
        stamp=re.search(r"last successful run\s+(\S+)\s+UTC",txt)
        away=abbreviation(names[game["away_team_id"]]);home=abbreviation(names[game["home_team_id"]])
        same=[g for g in all_games if g["game_date_eastern"]==game["game_date_eastern"] and g["home_team_id"]==game["home_team_id"] and g["away_team_id"]==game["away_team_id"]]
        matches=re.findall(r"^- "+re.escape(str(away))+r" at "+re.escape(str(home))+r" \(game (\d+)\): P\(home\) sim ([0-9.]+)",txt,re.M)
        if stamp and len(same)==1 and len(matches)==1 and utc(stamp.group(1))<tip:
            eid,p=matches[0];v=float(p)
            if 0<=v<=1:rows.append({"model":"Claude archived simulator","p_home":v,"cutoff":stamp.group(1),"espn_id":eid,"mapping":"unique official team/date matchup; provider ID link not independently authenticated"})
    values=[r["p_home"] for r in rows]
    return {"models":rows,"probability_range":max(values)-min(values),"winner_disagreement":any(x>=.5 for x in values) and any(x<.5 for x in values),"note":"Separate original cutoffs, not a synchronized ensemble. Never train on other model forecasts as outcome labels."}
