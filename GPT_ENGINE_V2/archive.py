"""Preserve the first verified-file research attempt and complete package separately."""
import argparse
import json
import shutil
from pathlib import Path
from GPT_ENGINE_V2.run import CATEGORIES, report_name, PROJECT
from gpt_engine.v2.contracts import utc

def archive(source, project=PROJECT):
    manifests=list((source/'Manifests').glob('*/*.json'))
    if len(manifests)!=1: raise ValueError('Expected exactly one daily manifest')
    m=json.loads(manifests[0].read_text(encoding='utf-8'))
    if m.get('preview'):raise ValueError('Early preview cannot enter canonical forecast archive')
    day=m['date']; month=day[:7]; good=m['complete'] is True
    suffix='' if good else '-incomplete'
    dest_manifest=project/'Manifests'/month/(day+suffix+'.json')
    if dest_manifest.exists(): return False
    files=[]
    for cat in CATEGORIES:
        name=report_name(cat,day)
        p=source/'Library'/cat/month/name
        if not p.is_file() or not p.stat().st_size: raise ValueError('Missing '+str(p))
        text=p.read_text(encoding='utf-8')
        if day+' PHT' not in text: raise ValueError('Incorrect report date')
        dst=project/'Library'/cat/month/(name[:-3]+suffix+'.md')
        if dst.exists(): raise ValueError('Refusing overwrite of '+str(dst))
        files.append((p,dst))
    docs=[]
    for p in (source/'Forecasts'/month).glob('*.json'):
        doc=json.loads(p.read_text(encoding='utf-8'))
        if doc['game_id'] not in m['games'] or utc(doc['cutoff_utc'])>=utc(doc['tip_utc']): raise ValueError('Invalid forecast')
        docs.append((p,project/'Forecasts'/month/(p.stem+suffix+'.json')))
    if len(docs)!=m['new_forecast_count']: raise ValueError('Forecast count mismatch')
    for p,dst in files+docs:
        if dst.exists(): raise ValueError('Refusing overwrite of '+str(dst))
    for p,dst in files+docs:
        dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dst)
    dest_manifest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(manifests[0],dest_manifest)
    # Move our earlier archive recovery out of the canonical library if fresh
    # research is now available. Legacy originals remain in their old folders.
    for cat in CATEGORIES:
        name=report_name(cat,day)
        old=project/'Library'/cat/month/(name[:-3]+'-recovery.md')
        if old.is_file():
            dest=project/'References'/month/day/old.name
            dest.parent.mkdir(parents=True,exist_ok=True)
            if not dest.exists(): old.rename(dest)
    print('Archived '+day+suffix+'; complete='+str(good))
    return True

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',required=True,type=Path);a=p.parse_args();archive(a.source)
