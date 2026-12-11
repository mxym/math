#!/usr/bin/env python3
"""Exact bookkeeping for the Class19 proof replay, with native source binding."""
import ast
from hashlib import sha256
from pathlib import Path
import re

P="2026-12-11-pg63-N123-"
S="J9-K19-Class19-double45-joint-"
assert __debug__
H1="fd7129562dc31a80e14541df02467c06426f7b3a623b501f2b65275283e59be6"
H3="cba98cd30ab3cab35de81f855950be5db1e2ba3704bab8f8359720f8c63dc997"
M=[(0,3000,18,50937452,46315914),
   (21528,39528,23,305652706,280864475),
   (43057,46057,19,50909899,47713668),
   (64586,67586,20,52141943,49204399),
   (86114,89114,20,51466387,48179521),
   (107643,125643,23,304852314,285259520)]

def read_actual(filename):
    return (Path(__file__).resolve().parent/(P+filename)).read_bytes()

def verify(read=read_actual):
    v1=read(S+"v1-verify.py")
    v3=read(S+"fast-resume-v3-verify.py")
    assert sha256(v1).hexdigest()==H1
    assert sha256(v3).hexdigest()==H3
    assert b"lose++" not in v1+v3
    for v in (18,19,20,23):
        log=read(S+"v1-verify-observed"+str(v)+"-private.txt").decode()
        assert log.startswith(f"source={H1}\nsession=54038\n")
        for a,b,t,n,d in M:
            if t==v:
                assert f"N123 class19 double45 physical progress {a} {b} {n} 0 {d}" in log.splitlines()
    log=read(S+"fast-resume-v3-verify-runlog-private.txt").decode()
    assert log.startswith(f"source={H3}\n") and log.endswith("exit=0\nsession=47403")
    assert "ARGV " in log and "--memfd 19 resume" in log
    cat="N123 class19 double45 physical covered charts 17893 129172 4 "
    assert sum(x.startswith(cat) for x in log.splitlines())==1
    R={}
    total=qc=exact=0
    for x in log.splitlines():
        m=re.fullmatch(r"N123 exact class19 double45 physical tail (\d+) (\d+) (\d+) 17893 (\[.*\])",x)
        if not m:
            continue
        i,a,b=map(int,m.groups()[:3])
        cnt,ind,full,wl,wr,df,qp=ast.literal_eval(m.group(4))
        assert i not in R and 0<=a<b<=129172 and not(ind or full or wl or wr)
        assert cnt>0 and df>0 and qp>0
        R[i]=(a,b)
        total+=cnt;qc+=qp;exact+=df
    assert set(R)==set(range(22))
    cover=sorted([(a,b) for a,b,*_ in M]+list(R.values()))
    assert cover[0][0]==0 and cover[-1][1]==129172
    assert all(b==a for (_,b),(a,_) in zip(cover,cover[1:]))
    assert sum(b-a for a,b,*_ in M)==48000
    assert sum(b-a for a,b in R.values())==81172
    ends=[x for x in log.splitlines() if x.startswith("N123 exact class19 double45 tail coverage terminal ")]
    assert len(ends)==1
    assert ends[0]=="N123 exact class19 double45 tail coverage terminal 129172 22 81172 "+str([0]*22)
    dx=sum(q[4] for q in M)
    raw1=sum(q[3] for q in M)
    print("Class19 double45 replay coverage:",len(cover),129172,17893,"v1 raw/exact",raw1,dx,
          "v3 raw/actual-conflict drops/exact",total,qc,exact,"independent/joint",0,0)

if __name__=="__main__":
    verify()
