"""Check the exact rank-38 four-family inequality. Only the Python standard library is used."""
from fractions import Fraction as F
from pathlib import Path
from math import comb, ceil
import gzip
import hashlib
import json

if not __debug__:
    raise RuntimeError("Run without -O")
base = Path(__file__).resolve().parent

def payload(name, digest):
    data = gzip.decompress((base / name).read_bytes())
    assert hashlib.sha256(data).hexdigest() == digest
    return json.loads(data)

chart = payload("atlas.json.gz", "a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459")
source = payload("unres.json.gz", "cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7")
cert = json.loads((base / "coefficients.json").read_text())
assert set(cert) == {"i","e","lower"}
assert len(cert["i"]) == 29 and len(cert["e"]) == 69
assert all(c["name"].startswith("GLOBAL-") for c in source)
rows = dict(chart["ie"])
assert len(rows) == len(chart["ie"])
native = chart["native"]
one = native["_o"]
assert list(map(F,one)) == [0]*137 + [1]
for code in ["016", "018", "337", "121"]:
    assert list(map(F,native["G"+code])) == [344*F(x) for x in native["U"+code]]

# Expand each published row to the original 138 coordinates.
def add(out, val, row):
    assert len(row) == len(out) == 138
    for j,t in enumerate(row):
        if t and t != "0":
            out[j] += val*F(t)

rhs = [F(0)] * 138
for side in ("i","e"):
    for tag, a in cert[side].items():
        a = F(a)
        if side == "i":
            assert a > 0
        if tag.startswith("c."):
            _, p, k, q = tag.split(".")
            assert k == side
            label, coeff, old_weight = source[int(p)][k][int(q)]
            assert label[0] == "color"
            assert side == "e" or F(old_weight)>0
            for atom, value in coeff.items():
                add(rhs, a*F(value), rows["atom"+atom])
        elif tag == "G121cap":
            assert side == "i" and a == F(21,16)
            add(rhs, 2772*a, one)
            add(rhs, -a, native["G121"])
        else:
            assert side == "i" and tag in rows
            add(rhs, a, rows[tag])
lhs = [F(0)]*138
for tag,a in [("G016",8),("G018",9),("U026",344),("G337",1)]:
    add(lhs, a, native[tag])
lower = F(cert["lower"])
assert lower == F(233703,4)
add(lhs,-lower,one)
assert lhs == rhs
print("PASS: 29 nonnegative rows and 69 equalities, all 138 coordinates exact.")
print("8 N016 + 9 N018 + N026 + N337 >=",ceil(lower))

# Verify the short arithmetic step in the combinatorial argument in README.md.
for e in range(5):
    for edge_zero in range(e+1):
        for edge_positive in range(e-edge_zero+1):
            assert 13-2*e-edge_positive-edge_zero >= 1
slots = 99*comb(7,4)*2**4
assert slots == 55440
assert ceil(lower)-slots == 2986
print("PASS: local loss arithmetic. The incidence argument gives excess >= 2986 + N337.")
