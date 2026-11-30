"""Durable evidence of WHEN a verified NBA final score entered our pipeline.

Warehouse rebuilds naturally stamp all historical corrected box scores with
a NEW retrieval time. Retaining the immutable first-seen observation stops
rolling training from either forgetting previous source timing or silently
inventing point-in-time historical evidence.

One append-only event for each score revision. A newly revised final cannot
be used at a cutoff before the revision was first observed. This module
never changes source scores, tips, or the original forecast ledger.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from .contracts import iso,utc

VERSION="gpt-v2-final-observation-ledger-0.1"


def _check(event:dict)->None:
    if event.get("game_id") is None or not event.get("source_id"):
        raise ValueError("Final observation missing verified identity")
    if not all(isinstance(event.get(k),int) and
               not isinstance(event[k],bool) and 0<=event[k]<=250
               for k in ("home_score","away_score")):
        raise ValueError("Invalid source-backed NBA score")
    if event["home_score"]==event["away_score"]:
        raise ValueError("NBA final scores cannot be tied")
    if not (utc(event["tip_utc"])<utc(event["observed_at_utc"])):
        raise ValueError("Final-source observation must follow verified tip")
    if event.get("version")!=VERSION:
        raise ValueError("Unknown final observation evidence version")


def read_events(ledger:Path)->list[dict]:
    if not ledger.exists():
        return []
    events=[]
    previous={}
    for line in ledger.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        item=json.loads(line)
        _check(item)
        gid=item["game_id"]
        if gid in previous:
            old=previous[gid]
            if old["tip_utc"]!=item["tip_utc"]:
                raise ValueError("Final game original tip changed unexpectedly")
            if utc(item["observed_at_utc"])<utc(old["observed_at_utc"]):
                raise ValueError("Observation revisions go backwards in time")
            if (old["home_score"],old["away_score"])==(
                item["home_score"],item["away_score"]):
                raise ValueError("Duplicate score revision event")
        previous[gid]=item
        events.append(item)
    return events


def reconcile(finals:dict,ledger:Path,*,at_utc:str)->dict:
    """Append ONLY new verified final observations or actual revisions.

    Never backdate a past result to game tip, and never replace a previously
    recorded source observation. Revised score re-enters training only after
    its own first retrieval. The input final snapshot must already be
    independently source-validated upstream by market_results.
    """
    from .market_grade import _finals_index
    now=iso(at_utc)
    originals=_finals_index(finals)
    history=read_events(ledger)
    latest={}
    for event in history:
        latest[event["game_id"]]=event
    new=[]
    adjusted=[]
    for gid,g in sorted(originals.items()):
        old=latest.get(gid)
        if old is not None and iso(old["tip_utc"])!=iso(g["tip_utc"]):
            raise ValueError("Official tip mismatch to observation ledger")
        if old is None or (old["home_score"],old["away_score"])!=(
                g["home_score"],g["away_score"]):
            # Prefer the source's actual observed timestamp only if it is
            # from THIS retrieval and cannot be in the future.
            observed=iso(g["retrieved_at_utc"])
            if utc(observed)>utc(now):
                raise ValueError("Final observation future timestamp")
            if old and utc(observed)<=utc(old["observed_at_utc"]):
                raise ValueError("Cannot backdate a revised NBA final score")
            event={
                "version":VERSION,"game_id":gid,
                "tip_utc":iso(g["tip_utc"]),
                "source_id":g["source_id"],
                "home_score":g["home_score"],
                "away_score":g["away_score"],
                "observed_at_utc":observed,
                "prior_revision_observed_at_utc":(
                    old["observed_at_utc"] if old else None),
            }
            _check(event)
            new.append(event)
            latest[gid]=event
        stored=latest[gid]
        # Materialize a forecast-grading view of the most recent VERIFIED
        # score revision's *original* source-observation timestamp.
        # It is not a real final whistle claim.
        adjusted.append({
            **g,
            "final_at_utc":stored["observed_at_utc"],
            "retrieved_at_utc":stored["observed_at_utc"],
            "source_id":stored["source_id"],
            "evidence_kind":"immutable_first_seen_verified_final_revision",
        })
    if new:
        ledger.parent.mkdir(parents=True,exist_ok=True)
        with ledger.open("a",encoding="utf-8") as f:
            for item in new:
                f.write(json.dumps(item,sort_keys=True,allow_nan=False)+"\n")
    return {
        "version":VERSION,"games":adjusted,
        "source_evidence_events_appended":len(new),
        "known_prior_observation_events":len(history),
        "research_only":True,
        "note":"final_at_utc in this audit view is FIRST VERIFIED SCORE OBSERVATION, not the final whistle",
    }


def main(argv=None):
    p=argparse.ArgumentParser()
    p.add_argument("--finals",type=Path,required=True)
    p.add_argument("--ledger",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args(argv)
    from datetime import datetime,timezone
    data=json.loads(args.finals.read_text(encoding="utf-8"))
    output=reconcile(data,args.ledger,at_utc=iso(datetime.now(timezone.utc)))
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(output,indent=2,allow_nan=False)+"\n",
                           encoding="utf-8")
    print(json.dumps({"first_seen_events_appended":
                      output["source_evidence_events_appended"],
                      "verified_observed_finals":len(output["games"]),
                      "no_lookahead":True,"research_only":True}),flush=True)


if __name__=="__main__":
    main()
