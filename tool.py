# Created and owned by Shoukhin.
"""Compute a deterministic non-destructive backup retention plan."""
import argparse
import datetime as dt
import json

def plan(snapshots, latest=2, daily=7, weekly=4, monthly=6):
    limits = {"latest":latest,"daily":daily,"weekly":weekly,"monthly":monthly}
    if any(type(x) is not int or x < 0 for x in limits.values()):
        raise ValueError("retention counts must be nonnegative integers")
    if not isinstance(snapshots,list):
        raise ValueError("snapshots must be an array")
    records = []
    ids = set()
    for item in snapshots:
        if not isinstance(item,dict):
            raise ValueError("snapshot must be an object")
        name, stamp = item.get("id"), item.get("utc")
        if not isinstance(name,str) or not name.strip() or name in ids:
            raise ValueError("snapshot IDs must be unique and nonempty")
        if not isinstance(stamp,str) or not (stamp.endswith("Z") or stamp.endswith("+00:00")) or "T" not in stamp:
            raise ValueError("UTC timestamp required")
        when = dt.datetime.fromisoformat(stamp[:-1] + "+00:00" if stamp.endswith("Z") else stamp)
        if when.utcoffset() != dt.timedelta(0):
            raise ValueError("UTC timestamp required")
        records.append((name,when))
        ids.add(name)
    records.sort(key=lambda x:x[0])
    records.sort(key=lambda x:x[1],reverse=True)
    keep = {}
    def add(name,reason):
        keep.setdefault(name,[]).append(reason)
    for name,_ in records[:latest]:
        add(name,"latest")
    keys = {"daily":lambda t:t.date(),
            "weekly":lambda t:(t.isocalendar().year,t.isocalendar().week),
            "monthly":lambda t:(t.year,t.month)}
    for reason,key in keys.items():
        seen=set()
        for name,when in records:
            bucket=key(when)
            if bucket in seen: continue
            if len(seen)>=limits[reason]: break
            seen.add(bucket)
            add(name,reason)
    return {"keep":[{"id":name,"reasons":keep[name]} for name,_ in records if name in keep],
            "prune_candidates":[name for name,_ in records if name not in keep]}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    for name,value in (("latest",2),("daily",7),("weekly",4),("monthly",6)):
        p.add_argument("--"+name,type=int,default=value)
    a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:
            r=plan(json.load(f),a.latest,a.daily,a.weekly,a.monthly)
        print(json.dumps(r,indent=2))
    except (OSError,ValueError,OverflowError):
        p.error("invalid snapshot inventory or retention counts")
if __name__=="__main__":
    main()
