#!/usr/bin/env python3
"""Exercised-vs-settled diff for an x402/API catalog.
Catalog JSON: {"endpoints":[{"path":"/a","price_usd":0.01},...]} or a bare list.
Usage JSONL: {"path":"/a","settled":true,"amount_usd":0.01,"agent":"optional-label"}
Prober exclusion: labels in --exclude-agents, or rows with "prober": true, are
counted separately and never treated as demand. Aggregate counts only."""
import argparse, collections, json, sys
def load_catalog(path):
    d=json.load(open(path)); eps=d["endpoints"] if isinstance(d,dict) else d
    return [e["path"] if isinstance(e,dict) else e for e in eps]
def load_usage(path):
    return [json.loads(l) for l in open(path) if l.strip()]
def diff(catalog,usage,exclude_agents=()):
    excl=set(exclude_agents); exercised=collections.Counter(); settled=collections.Counter()
    revenue=collections.Counter(); prober=0
    for r in usage:
        if r.get("prober") or r.get("agent") in excl: prober+=1; continue
        exercised[r["path"]]+=1
        if r.get("settled"): settled[r["path"]]+=1; revenue[r["path"]]+=r.get("amount_usd",0)
    cat=set(catalog)
    return {"catalog_endpoints":len(catalog),"exercised":sorted(exercised),
      "settled_endpoints":sorted(settled),"never_exercised":sorted(cat-set(exercised)),
      "exercised_never_settled":sorted(set(exercised)-set(settled)),
      "settled_counts":dict(settled),"revenue_usd":{k:round(v,4) for k,v in revenue.items()},
      "prober_rows_excluded":prober}
def main(argv=None):
    a=argparse.ArgumentParser(); a.add_argument("catalog"); a.add_argument("usage")
    a.add_argument("--exclude-agents",default=""); a.add_argument("--json",action="store_true")
    x=a.parse_args(argv)
    d=diff(load_catalog(x.catalog),load_usage(x.usage),[s for s in x.exclude_agents.split(",") if s])
    if x.json: print(json.dumps(d,indent=2)); return 0
    print(f"Catalog: {d['catalog_endpoints']} endpoints; exercised {len(d['exercised'])}; settled {len(d['settled_endpoints'])}; prober rows excluded {d['prober_rows_excluded']}")
    print("Settled (real demand):", ", ".join(f"{p} x{d['settled_counts'][p]} (${d['revenue_usd'].get(p,0)})" for p in d["settled_endpoints"]) or "none")
    print("Exercised, never settled (scan noise or friction):", ", ".join(d["exercised_never_settled"]) or "none")
    print(f"Never exercised: {len(d['never_exercised'])} endpoints")
    return 0
if __name__=="__main__": sys.exit(main())
