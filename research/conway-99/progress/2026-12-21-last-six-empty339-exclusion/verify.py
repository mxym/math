#!/usr/bin/env python3
"""Replay the native 042 stock contradiction on the rank-38 last-six L=0 face.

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

e = [('U018', '4/17545982965'), ('U121', '2/21640111913'), ('U228', '-1/15940127770'), ('U230', '-191952/2989'), ('L', '-8903/61'), ('T', '-77513361/41785'), ('_o', '42871797/2989')]
g = [("('comp', 1, (-7, 77, 1, 2))", '4785858/41785'), ("('u', (0, 26))", '663576/2989'), ("('u', (1, 21))", '16641732802/7239917'), ("('u', (2, 28))", '12563969149/5332930'), ("('u', (0, 18))", '57503664524/5870185'), ("('u', (0, 24))", '179740/2989'), ("nonneg('W', (-3, 33, 0))", '10141980/2989'), ("nonneg('W', (-3, 35, 1))", '102525588/50813'), ("nonneg('W', (0, 22, -1))", '31780440/2989'), ("nonneg('C', (-4, 46, -1))", '2086128/8357'), ('S', '6849900/2989'), ('atom329', '10777536/41785'), ('atom357', '5189184/41785'), ('atom684', '307692/41785'), ('atom2008', '2395008/41785'), ('atom2286', '2395008/41785'), ('atom2432', '2395008/41785'), ('atom2624', '5588352/41785'), ('atom2835', '6386688/41785'), ('atom3090', '798336/41785'), ('atom3277', '399168/41785'), ('atom3289', '3193344/41785'), ('atom3658', '33264/41785'), ('atom4025', '33264/41785'), ('Hlo', '76786/61'), ('G014cap', '46581/854'), ('StoR', '6'), ('G337lo', '22699/5978')]

assert len(e) == 7 and len(g) == 28
assert all(F(c)>0 for k,c in g)
left = sum((F(c)*eq[k] for k,c in e), ov) + sum((F(c)*ge[k] for k,c in g), ov)
right = 140*i - 6*r + 2310*h + 8316*o - c42
assert left == right, "138-coordinate certificate failed"
gap = sum(F(c) for k,c in e if k == "_o")
assert gap == F(42871797, 2989) > 0
print("138 exact residuals zero; 28 nonnegative + 7 signed terms; gap =", gap)
