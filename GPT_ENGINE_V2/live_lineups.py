"""Authorized lineup JSON source with stable NBA IDs and pretip validation."""
import argparse,json,os,re,sqlite3
from pathlib import Path
from datetime import datetime,timezone,timedelta
from urllib.request import Request,urlopen
from gpt_engine.v2.contracts import utc,iso
URL="https://api.prop-line.com/v1/sports/basketball_nba/lineups"
def import_feed(con,payload,now,source):
    con.execute("CREATE TABLE IF NOT EXISTS gpt_v2_live_lineups(game_id TEXT,team_id TEXT,observed_at TEXT,retrieved_at TEXT,source TEXT,status TEXT,players_json TEXT,PRIMARY KEY(game_id,team_id,retrieved_at,source))")
    accepted=rejected=0
    for game in payload.get("games",[]):
        raw=str(game.get("source_game_id",""))
        if not raw.isdigit():rejected+=1;continue
        gid="game:nba:"+raw.zfill(10)
        g=con.execute("SELECT game_date_eastern,tip_utc,home_team_id,away_team_id,status FROM games WHERE game_id=?",(gid,)).fetchone()
        if not g or g[4]!="scheduled" or now>=utc(g[1]):continue
        if game.get("game_date")!=g[0]:rejected+=1;continue
        sides=set();pending=[]
        for team in game.get("teams",[]):
            try:
                if type(team.get("home")) is not bool:raise ValueError("home")
                tid=g[2] if team["home"] else g[3]
                abbrev=con.execute("SELECT current_name FROM teams WHERE team_id=?",(tid,)).fetchone()
                aliases={"GS":"GSW","NO":"NOP","NY":"NYK","SA":"SAS","UTAH":"UTA","WSH":"WAS","PHO":"PHX","BRK":"BKN"}
                def code(x):return aliases.get(str(x).upper(),str(x).upper())
                if not abbrev or code(abbrev[0])!=code(team.get("team_abbr")) or tid in sides:raise ValueError("team mismatch")
                status=team["status"]
                if status not in ("expected","confirmed"):raise ValueError("status")
                stamp=utc(team["updated_at"])
                if not now-timedelta(hours=36)<=stamp<=now:raise ValueError("stale or future")
                players=[]
                for p in team["players"]:
                    if p.get("role")!="starter":continue
                    if p.get("status")!=status or utc(p["since"])>now:raise ValueError("invalid starter status")
                    pid=str(p.get("player_id",""))
                    if not re.fullmatch(r"nba:[0-9]+",pid):raise ValueError("non NBA ID")
                    pid="player:"+pid
                    if not con.execute("SELECT 1 FROM players WHERE player_id=?",(pid,)).fetchone():raise ValueError("unknown player")
                    players.append({"player_id":pid,"position":p.get("position"),"source_status":status,"since":p["since"]})
                if len(players)!=5 or len({p["player_id"] for p in players})!=5:raise ValueError("not five distinct starters")
                sides.add(tid);pending.append((gid,tid,iso(stamp),iso(now),source,status,json.dumps(players)))
            except (ValueError,KeyError,TypeError):rejected+=1
        if len({p["player_id"] for r in pending for p in json.loads(r[-1])})!=5*len(pending):rejected+=len(pending);continue
        for row in pending:
            con.execute("INSERT OR IGNORE INTO gpt_v2_live_lineups VALUES(?,?,?,?,?,?,?)",row);accepted+=1
    con.commit()
    return {"source":source,"team_lineups":accepted,"rejected":rejected,"retrieved_at":iso(now)}
def lookup(con,g,doc,now):
    if not con.execute("SELECT 1 FROM sqlite_master WHERE name='gpt_v2_live_lineups'").fetchone():return {}
    known={a["player_id"]:a["normalized_status"] for a in doc.get("availability_reports",[])}
    result={};seen=set()
    rows=con.execute("SELECT team_id,observed_at,retrieved_at,source,status,players_json FROM gpt_v2_live_lineups WHERE game_id=? ORDER BY retrieved_at DESC,observed_at DESC",(g["game_id"],)).fetchall()
    for tid,stamp,retrieved,source,status,raw in rows:
        if tid in seen or tid not in (g["home_team_id"],g["away_team_id"]):continue
        if not now-timedelta(minutes=90)<=utc(retrieved)<=now<utc(g["tip_utc"]):continue
        seen.add(tid)
        if not now-timedelta(hours=36)<=utc(stamp)<=utc(retrieved):continue
        ps=json.loads(raw)
        if any(known.get(p["player_id"]) in ("out","doubtful") for p in ps):continue
        result[tid]={"status":"CONFIRMED" if status=="confirmed" else "SOURCE_EXPECTED","source":source,"observed_at":stamp,"retrieved_at":retrieved,"players":ps}
    return result
def main():
    p=argparse.ArgumentParser();p.add_argument("--db",type=Path,required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    r={"status":"NOT_CONFIGURED","team_lineups":0}
    try:
        raw=os.environ.get("GPT_V2_LICENSED_LINEUPS_JSON")
        key=os.environ.get("PROPLINE_API_KEY")
        if raw or key:
            with sqlite3.connect(a.db) as con:
                if raw:r=import_feed(con,json.loads(raw),datetime.now(timezone.utc),"licensed_normalized_input")
                else:
                    req=Request(URL,headers={"X-API-Key":key,"Accept":"application/json"})
                    with urlopen(req,timeout=20) as resp:payload=json.load(resp)
                    r=import_feed(con,payload,datetime.now(timezone.utc),"propline")
    except Exception as e:r={"status":"SOURCE_ERROR","team_lineups":0,"error":type(e).__name__}
    a.output.write_text(json.dumps(r,indent=2));print(json.dumps(r))
if __name__=="__main__":main()
