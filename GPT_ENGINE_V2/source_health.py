"""Source schema probes, independent of a prediction or active tipoff window."""
from datetime import datetime,timezone
from zoneinfo import ZoneInfo
import json,sqlite3
from pathlib import Path
import argparse,duckdb
from GPT_ENGINE_V2.positions import capture as capture_positions
from GPT_ENGINE_V2.projected_lineups import capture as capture_lineups
from data_foundation.build import season_url
def run():
    now=datetime.now(timezone.utc);day=now.astimezone(ZoneInfo("America/New_York")).date();year=day.year+(day.month>=7)
    result={"checked_at":now.isoformat()}
    for label,fn in (("exact_positions",capture_positions),("lineup_priors",capture_lineups)):
        try:
            with sqlite3.connect(":memory:") as c:result[label]=fn(c)
        except Exception as e:result[label]={"status":"FAILED","error":type(e).__name__}
    try:
        with duckdb.connect() as c:
            url=season_url("injury_report",year)
            row=c.execute("SELECT count(*),max(report_time) FROM read_parquet(?)",[url]).fetchone()
            result["official_injury_source"]={"rows":row[0],"latest_report_time":str(row[1]),"source":url}
    except Exception as e:result["official_injury_source"]={"status":"FAILED","error":type(e).__name__}
    return result
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    r=run();a.output.write_text(json.dumps(r,indent=2));print(json.dumps(r),flush=True)
