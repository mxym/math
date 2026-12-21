#!/usr/bin/env python3
"""Compare exact certificate rows to a regenerated rank-38 station chart."""
import argparse,gzip,json,re
from pathlib import Path
from flint import fmpq,fmpq_mat
def read(p):
    with gzip.open(p,"rt") as f:return json.load(f)
def M(a):return fmpq_mat([[fmpq(t) for t in r]for r in a])
def key(x):return json.dumps(x,separators=(",",":"))

def check(new,ix,path):
    lookup=dict(new["ie"]);v=new["native"]
    raw={key(x):i for i,x in enumerate(ix["raw"])}
    change=M([v[x] if isinstance(x,str) else lookup["atom"+str(raw[key(x)])] for x in ix["final"]])
    assert change.nrows()==change.ncols()==138 and change.det()
    z=read(path)
    ns=sorted(z["native"])
    assert M([z["native"][k]for k in ns])*change==M([v[k]for k in ns])
    names=sorted(z["rows"].keys()&lookup.keys())
    assert M([z["rows"][k]for k in names])*change==M([lookup[k]for k in names])
    for k in z["rows"].keys()-lookup.keys():
        if k in v:assert M([z["rows"][k]])*change==M([v[k]])
        else:assert re.fullmatch(r"(no\d{3}|capN016-2310|capN121-6802|Fano-cap-(4|52|274|322))",k),k
    print(path.name,len(names),"chart rows match exactly")
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("chart",type=Path);p.add_argument("atom_index",type=Path)
    p.add_argument("archives",type=Path,nargs="*")
    a=p.parse_args()
    new=read(a.chart);ix=read(a.atom_index)
    for path in a.archives or [Path(__file__).with_name(n)for n in ("force127.json.gz","certificates-0.json.gz","certificates-1.json.gz")]:
        check(new,ix,path)
