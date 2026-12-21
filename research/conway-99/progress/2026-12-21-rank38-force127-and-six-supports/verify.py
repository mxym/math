#!/usr/bin/env python3
"""Verify the exact 126-face sweep for six selected marking types."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import gzip,json

TYPES={16,18,20,24,26,121,125,127,226,228,230,337}
POOL=TYPES-{18,26,121,337}
D=Path(__file__).parent
def I(*t):
    return [sum(c*r[j] for c,r in t) for j in range(138)]
def palette(S):
    return [a for a,ok in [(1,24 in S and (121 in S or 125 in S)),
                      (2,24 in S and (127 in S or 18 in S)),
                      (4,20 in S and 230 in S)] if ok]
def cap(L):
    if not L:return 4
    if len(L)==1:return 52
    if len(L)==2:return 274 if max(L)<=2 else 322
    return None
def load(i):
    with gzip.open(D/f"certificates-{i}.json.gz","rt") as stream:return json.load(stream)
def run(i):
    P=load(i)
    v={k:list(map(F,r)) for k,r in P["native"].items()}
    R={k:list(map(F,r)) for k,r in P["rows"].items()}
    O=v["_o"]; assert O==[0]*137+[1]
    A={18,26}|({121} if i==0 else set())
    C=set()
    for label,(missing,b,weights) in P["duals"].items():
        S=tuple(map(int,label.split(",")));q=set(S)
        assert len(S)==len(q)==6 and S not in C and q<=TYPES and 337 in q and (121 in q)==bool(i) and not A&q
        assert set(missing)==TYPES-q-A and missing
        b=F(b); assert b>0
        L=[]
        for k,c in weights.items():
            c=F(c); assert c>0 and len(R[k])==138
            if k.startswith("no") and k[2:].isdigit():
                z=int(k[2:]); assert z in A and R[k]==[-x for x in v[f"U{z:03}"]]
            elif k=="capN016-2310":
                assert R[k]==I((2310,O),(-344,v["U016"]))
            elif k=="capN121-6802":
                assert R[k]==I((6802,O),(-344,v["U121"]))
            elif k.startswith("Fano-cap-"):
                u=int(k.rsplit("-",1)[1]);assert u==cap(palette(q))
                assert R[k]==I((u,O),(-1,v["G014"]))
            L.append((c,R[k]))
        assert I((b,O),*L)==I(*[(344,v[f"U{k:03}"])for k in missing])
        C.add(S)
    candidates={tuple(sorted(set(x)|{337}|({121} if i else set())))for x in combinations(sorted(POOL),4 if i else 5)}
    tail=candidates-C
    assert len(C)==(53 if i else 38)
    assert tail==set(map(tuple,P["remaining"]))
    assert all(127 in q for q in tail)
    print(i, len(C),len(candidates),len(tail),"not closed, all 127")
    return tail

if __name__=="__main__":
    tail=run(0)|run(1)
    assert len(tail)==35
    print("91 of 126 six-family supports closed; 35 not closed")
