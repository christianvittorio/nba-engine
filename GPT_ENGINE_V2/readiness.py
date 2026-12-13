"""Independent report integrity and evidence check. Never equate CI green with ready."""
import argparse,hashlib,json
from datetime import datetime,timezone,timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
from math import isfinite
from gpt_engine.v2.contracts import utc
ROOT=Path(__file__).resolve().parent
CATEGORIES={"Pregame":"pregame","Player-Props":"player-props","Moneyline":"moneyline","Parlays":"parlays","Niche":"niche","Model-Reviews":"model-review"}
LAYERS=("team_ensemble_shadow","advanced_stack_shadow")
REQUIRED=("forecast","moneyline_probability","fresh_moneyline","market_total_spread","prop_quotes","historical_dvp","official_both_teams","projected_both_teams","model_layers","prior_results")
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def name(cat,day):return ("nba-gpt-v2-" if cat=="Pregame" else "")+day+"-"+CATEGORIES[cat]+".md"
def market_context(g,quotes,now):
    groups={}
    for q in quotes:
        if q["game_id"]!=g["game_id"] or q["market_type"] not in ("total","spread"):continue
        if utc(q["tip_utc"])!=utc(g["tip_utc"]):continue
        stamp=q.get("retrieved_at_utc")
        if not stamp or not now-timedelta(minutes=90)<=utc(q["observed_at_utc"])<=utc(stamp)<=now:continue
        key=(q["book"],q["observed_at_utc"],stamp,q["market_type"],q["market_id"])
        groups.setdefault(key,{})[q["selection"]]=q
    totals={};spreads={}
    for (book,obs,stamp,kind,_),pair in groups.items():
        if kind=="total" and set(pair)=={"over","under"} and pair["over"]["line"]==pair["under"]["line"]:totals[(book,obs,stamp)]=pair["over"]["line"]
        if kind=="spread" and set(pair)=={"home","away"} and abs(pair["home"]["line"]+pair["away"]["line"])<1e-8:spreads[(book,obs,stamp)]=pair["home"]["line"]
    return [{"book":k[0],"observed_at_utc":k[1],"retrieved_at_utc":k[2],"game_total":totals[k],"home_spread":spreads[k],"implied_home":(totals[k]-spreads[k])/2,"implied_away":(totals[k]+spreads[k])/2} for k in sorted(totals.keys()&spreads.keys())]
def lineup_evidence(g,doc,now):
    observed={}
    all_ids=set()
    known={a["player_id"]:a["normalized_status"] for a in doc.get("availability_reports",[])}
    for tid in (g["home_team_id"],g["away_team_id"]):
        line=doc.get("projected_starting_five",{}).get(tid,{})
        ps=line.get("players",[])
        ids={p.get("player_id") for p in ps}
        status=line.get("status")
        try:
            fresh=now-timedelta(minutes=90)<=utc(line["retrieved_at"])<=now<utc(g["tip_utc"])
        except (KeyError,ValueError,TypeError):fresh=False
        rotation=line.get("rotation",[])
        rotation_ids={p.get("player_id") for p in rotation}
        if (fresh and len(ps)==len(ids)==5 and len(rotation)>=8
            and len(rotation_ids)==len(rotation) and None not in ids|rotation_ids
            and ids<=rotation_ids and not rotation_ids&all_ids
            and line.get("source") in ("rotowire_licensed_normalized","rotowire_public_html")
            and status in ("SOURCE_EXPECTED","CONFIRMED")
            and not any(known.get(p) in ("out","doubtful") for p in rotation_ids)):
            observed[tid]={"status":status,"source":line["source"],"retrieved_at":line["retrieved_at"],"observed_at":line.get("observed_at"),"rotation_players":len(rotation)}
            all_ids.update(rotation_ids)
    return {"both_teams":len(observed)==2,"both_confirmed":len(observed)==2 and all(x["status"]=="CONFIRMED" for x in observed.values()),"teams":observed}

def game_checks(g,doc,rows,coverage,market_count,context,now):
    d=doc or {};r=d.get("result",{})
    try:
        forecast=utc(d["cutoff_utc"])<=now<utc(g["tip_utc"]) and utc(d["tip_utc"])==utc(g["tip_utc"]) and r["simulation_count"]>0 and all(isfinite(float(r[k])) for k in ("expected_home_score","expected_away_score","home_win_probability","away_win_probability")) and abs(r["home_win_probability"]+r["away_win_probability"]-1)<1e-6
    except (KeyError,ValueError,TypeError):forecast=False
    teams={g["home_team_id"],g["away_team_id"]};observed=set()
    for a in d.get("availability_reports",[]):
        if a.get("source_id") not in ("nba_official_injury_report","official_nba_injury_report") or not a.get("report_utc"):continue
        if now-timedelta(hours=12)<=utc(a["report_utc"])<=now:observed.add(a.get("team_id"))
    layers={k:bool(d.get(k)) for k in LAYERS}
    for k in LAYERS:
        c=d.get(k) or {};stamp=c.get("feature_cutoff_utc")
        if stamp and not utc(stamp)<=now<utc(g["tip_utc"]):layers[k]=False
    quoted=[x for x in rows if x.get("quote_time") and now-timedelta(minutes=90)<=utc(x["quote_time"])<=now and "stale quote" not in x["reasons"]]
    exact=[x for x in quoted if x.get("position_source") and x.get("dvp_method")=="prior-date historical reconstruction" and x.get("rank") is not None]
    historical=coverage.get("historical",{})
    candidate=d.get("team_ensemble_shadow") or {}
    lineup=lineup_evidence(g,d,now)
    adjusted=r.get("injury_adjusted") or {}
    adjusted_probability=adjusted.get("home_win_probability")
    moneyline_probability=(
        adjusted_probability is not None
        and isfinite(float(adjusted_probability))
        and 0.0<=float(adjusted_probability)<=1.0
        and abs(float(adjusted.get("home_win_probability",0))+float(adjusted.get("away_win_probability",0))-1.0)<1e-6
        and adjusted.get("scenario_count",0)>0
    )
    checks={"forecast":bool(forecast),"moneyline_probability":bool(moneyline_probability),"fresh_moneyline":market_count>0,"market_total_spread":bool(context),"prop_quotes":bool(quoted),"historical_dvp":bool(exact) and len(exact)==len(quoted) and historical.get("target_rank_count",0)>0,"official_both_teams":teams<=observed,"projected_both_teams":lineup["both_teams"],"model_layers":all(layers.values()),"prior_results":candidate.get("missing_due_prior_games")==0 and not any("prior final/boxscore coverage incomplete" in x.get("reasons",[]) for x in rows)}
    return {"checks":checks,"lineups":lineup,"layers":layers,"quoted_rows":len(quoted),"historically_ranked_quoted_rows":len(exact),"screen_rows":len(rows),"official_teams":len(teams&observed),"note":"Observed coverage, not proof of every sportsbook offering or future accuracy."}
def inspect(project,day,expected=None):
    month=day[:7];base=project/"Manifests"/month
    mpath=base/(day+".json")
    suffix=""
    if not mpath.is_file():suffix="-incomplete";mpath=base/(day+suffix+".json")
    if not mpath.is_file():return {"date":day,"status":"NOT_PUBLISHED","issues":["No archived daily manifest"],"files":{}}
    m=json.loads(mpath.read_text());issues=list(m.get("failures",[]));files={}
    if m.get('preview'):issues.append('Early preview is not an official pregame report')
    for c in CATEGORIES:
        rel=f"Library/{c}/{month}/{name(c,day)[:-3]+suffix}.md";p=project/rel
        exists=p.is_file() and p.stat().st_size>0
        checksum=m.get("file_sha256",{}).get(c)
        valid=bool(exists and checksum and sha(p)==checksum)
        files[c]={"path":rel,"exists":bool(exists),"checksum_verified":valid}
        if not exists:issues.append("Missing report: "+c)
        elif not valid:issues.append("No matching verified checksum: "+c)
    cov=m.get("game_coverage",{});games=m.get("games",[])
    if expected is not None and set(games)!=set(expected):issues.append("Archived slate differs from current official schedule check")
    if not games or len(games)!=len(set(games)) or set(games)!=set(cov):issues.append("Per-game evidence missing or slate inconsistent")
    for gid in games:
        for k in REQUIRED:
            if cov.get(gid,{}).get("checks",{}).get(k) is not True:issues.append(gid+": "+k)
    if m.get("schema")!=1:issues.append("Legacy manifest; strict integrity schema not present")
    try:
        if utc(m["issued_at"])>=utc(m["first_tip_utc"]):issues.append("Issued after first tip")
    except (KeyError,ValueError,TypeError):issues.append("First-tip/issue comparison unavailable")
    if m.get("new_forecast_count")!=len(games):issues.append("Forecast count mismatch")
    # Verify frozen per-game artifact bytes and timing against manifest.
    found=set()
    for p in (project/"Forecasts"/month).glob("*.json"):
        if bool(p.stem.endswith("-incomplete"))!=bool(suffix):continue
        d=json.loads(p.read_text());gid=d.get("game_id")
        if gid not in games:continue
        if utc(d["tip_utc"]).astimezone(ZoneInfo("Asia/Manila")).date().isoformat()!=day:continue
        if gid in found:issues.append("Duplicate forecast "+gid)
        found.add(gid)
        if utc(d["cutoff_utc"])>=utc(d["tip_utc"]) or m.get("forecast_sha256",{}).get(gid)!=sha(p):issues.append("Unverified frozen forecast "+gid)
    if found!=set(games):issues.append("Frozen forecast coverage mismatch")
    if not m.get("complete"):issues.append("Builder did not mark complete")
    return {"date":day,"status":"READY" if not issues else "INCOMPLETE","issues":list(dict.fromkeys(issues)),"files":files,"game_coverage":cov,"games":games,"issued_at":m.get("issued_at"),"source_commit":m.get("source_commit"),"build_run":m.get("build_run"),"manifest":str(mpath.relative_to(project))}
def write_status(project,day,expected,workflow_result,gate):
    r=inspect(project,day,expected)
    if gate=="NO_GAMES" and r["status"]=="NOT_PUBLISHED":r["status"]="NO_GAMES";r["issues"]=[]
    r.update(checked_at=datetime.now(timezone.utc).isoformat(),workflow_result=workflow_result,gate=gate)
    folder=project/"Monitoring/Readiness";dest=folder/day[:7];dest.mkdir(parents=True,exist_ok=True)
    (dest/(day+".json")).write_text(json.dumps(r,indent=2)+"\n",encoding="utf-8")
    lines=["# Daily report readiness — "+day+" PHT","**"+r["status"]+"**","Checked UTC: "+r["checked_at"],"Production job result: "+workflow_result+"; gate: "+gate,"This verifies committed archives and documented evidence, not prediction accuracy.","## Reports"]
    for c,x in r["files"].items():lines.append(f"- [{c}](../../{x['path']}) — "+("checksum verified" if x["checksum_verified"] else "not checksum verified"))
    lines+=["## Missing evidence / integrity issues",*["- "+x for x in r["issues"]]]
    lines+=["## Per-game coverage"]
    for gid,c in r.get("game_coverage",{}).items():
        lines.append("- "+gid+": "+", ".join(k+"="+("PASS" if v else "MISSING") for k,v in c["checks"].items()))
        lines.append("Lineup evidence: "+json.dumps(c.get("lineups",{}),sort_keys=True)+"; confirmation is informational at initial report time.")
    if r.get("build_run"):lines.append("Build: https://github.com/christianvittorio/nba-engine/actions/runs/"+r["build_run"])
    (folder/"latest.md").write_text("\n\n".join(lines)+"\n",encoding="utf-8")
    return r
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--day",required=True);p.add_argument("--game-ids",default="");p.add_argument("--workflow-result",required=True);p.add_argument("--gate",default="UNKNOWN");a=p.parse_args()
    r=write_status(ROOT,a.day,a.game_ids.split(",") if a.game_ids else None,a.workflow_result,a.gate)
    print(json.dumps(r))
