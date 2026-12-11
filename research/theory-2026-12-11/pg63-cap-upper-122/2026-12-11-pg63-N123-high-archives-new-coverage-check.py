#!/usr/bin/env python3
"""Check the source-bound fresh cover for unchanged high (5,8) and (6,7)."""
import ast
from hashlib import sha256
from pathlib import Path
from math import comb
import re
assert __debug__
P="2026-12-11-pg63-N123-"
S="high-large-negative-allow-raw-verify.py"
H="70f20c8e9ff039f551bf0e3391c4e23eb9d049565da3828790130eb768a10d4e"
M={(5,8):[(0,600),(600,2544)],
   (6,7):[(0,1500),(1500,12475),(12475,12653)]}

def read_actual(f):
    return (Path(__file__).resolve().parent/(P+f)).read_bytes()

def verify(read=read_actual):
    src=read(S)
    assert sha256(src).hexdigest()==H
    assert b"lose++" not in src and b"edgereq" not in src
    all_sessions=set()
    for (r,s), rows in M.items():
        n,w=0,0
        c=[0]*6;first=0;rawline=[]
        for a,b in rows:
            assert a==first<b
            first=b
            args=f"{r} {s} {a} {b}"
            name="high-archives-new-replay-"+args.replace(" ","-")+"-runlog-private.txt"
            t=read(name).decode()
            assert t.startswith(f"source={H}\nARGV {S} --memfd {args}\n")
            m=re.search(r"\nexit=0\nsession=(\d+)\Z",t)
            assert m and m.group(1) not in all_sessions
            all_sessions.add(m.group(1))
            f=f"N123 large negative-first finished {args} "
            ends=[l[len(f):] for l in t.splitlines() if l.startswith(f)]
            assert len(ends)==1
            nodes,weight,stat=ends[0].split(" ",2)
            assert int(nodes)==b-a and int(weight)>0
            stat=ast.literal_eval(stat)
            assert len(stat)==6 and all(isinstance(x,int) and x>=0 for x in stat)
            assert not stat[4] and not stat[5]
            n+=int(nodes);w+=int(weight)
            c=[a+b for a,b in zip(c,stat)]
            rawline.extend(x for x in t.splitlines() if x.startswith("N123 raw reaching row "))
        assert n==first=={5:2544,6:12653}[r] and w==comb(36,r)
        assert c[3]==(r==6)
        if r==5:
            assert not rawline and c[2]==215218885
        else:
            assert len(rawline)==1
            assert rawline[0].startswith("N123 raw reaching row 6 7 12475 (0, 16, 23, 31, 33, 34) ")
        print("Fresh historic high replay:",r,s,"target",31+r+s,"orbits/weight",n,w,
              "nodes/marks/decoded/raw/independent/joint",c,flush=True)
    assert len(all_sessions)==5

if __name__=="__main__":
    verify()
