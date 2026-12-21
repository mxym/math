#!/usr/bin/env python3
"""Replay the rank-38 last-six native 339 and Hoffman population bounds.

    python3 verify.py PATH/TO/rank38-135040-transfer-reduced.json.gz [PATH/TO/atom-index.json.gz]

The optional second path defaults to atom-index.json.gz next to the reduced
matrix. Both files belong to the previously published station atlas.
No optimizer or third-party module is used.
"""
import gzip
import json
import sys
from fractions import Fraction as F
from pathlib import Path

class V(tuple):
    def __add__(self, other):
        assert len(self) == len(other)
        return V(a + b for a, b in zip(self, other))
    def __sub__(self, other):
        return self + (-1)*other
    def __rmul__(self, c):
        return V(c*a for a in self)

p = Path(sys.argv[1])
q = Path(sys.argv[2]) if len(sys.argv) > 2 else p.with_name("atom-index.json.gz")
with gzip.open(p, "rt") as f:
    a = json.load(f)
with gzip.open(q, "rt") as f:
    idx = json.load(f)
assert idx["raw"][486] == [1, "C", [-7, 91, 2, 2]]
n = {k: V(map(F, row)) for k, row in a["native"].items()}
raw = a["ie"]
ge = {k: V(map(F, row)) for k, row in (raw.items() if isinstance(raw, dict) else raw)}
o = n["_o"]
assert len(o) == len(idx["final"]) == 138
def C(a, t, k):
    return n["nonneg" + str(("C", (a, t, k)))]

# Per one fixed station; these are the canonical ordered lists of station
# bins for charge 0 / cost 42 (values -3,...,3) and charge 2 / cost 36
# (values -2,...,2). Repeated bins reflect different actual station values.
c42 = 2*C(-1,23,0) + 2*C(-1,37,-1) + 2*C(0,42,-1) + C(0,42,0)
c236 = C(-3,39,-1) + C(-2,36,1) + C(-2,36,0) + C(-2,36,-1) + C(-1,23,1)
h = n["C222"]
l = n["C339"] - 231*o - 22*h
t = n["C123"] - 99*o
i = n["C028"]
r = 693*ge["atom486"]
s = c236 - 693*o
ov = 0*o
eq = {k: n[k] for k in ("U018", "U024", "U026", "U121", "U228", "U230")}
eq.update(L=l, T=t, _o=o)
ge.update(Hlo=h-4*o, G014cap=4*o-n["G014"], StoR=3*s-r, G337lo=n["G337"]-97150*o)

E = 693*ge["atom770"]
I = i - 12*t + 2*E
eq = {k:n[k] for k in ("U018","U024","U026","U121","U228","U230","C014")}
for k in ("Hlo","StoR"):
    del ge[k]
ge.update(C123edge=E, I_floor=I-790*o,
          physX1=c42-140*I+18*s+18*l-608*t+88*E-2310*h-10214*o,
          physX2=c42-140*I+18*s-566*t+94*E-2310*h-10214*o)
cases={
    "L_all":(l,l,62),
    "H_cap":(l,(-1)*h,-3),
    "L_Hle2":(2*o-h,l,64),
    "L_Hge3":(h-3*o,l,85),
    "L_H0":((-1)*h,l,75),
    "L_Hle1":(o-h,l,69),
    "L_T0":((-1)*t,l,87),
    "L_Tle25":(25*o-t,l,65),
}
certs = json.loads(Path(__file__).with_name("certificate.json").read_text())
assert set(certs)==set(cases)
for key, (branch,target,integer_floor) in cases.items():
    cert=certs[key]
    b=F(cert["bound"])
    terms=cert["ineq"]
    signed=cert["eq"]
    assert all(F(c)>0 for _,c in terms)
    assert integer_floor-1<b<=integer_floor==cert["floor"]
    g={**ge,"branch":branch}
    assert b*o + sum((F(c)*g[k] for k,c in terms),ov) + sum(
        (F(c)*eq[k] for k,c in signed),ov) == target
    print(key,b,"verified",len(terms),len(signed),"exact 138-coordinate identity")
assert min(cases["L_Hle2"][2],cases["L_Hge3"][2])==64
