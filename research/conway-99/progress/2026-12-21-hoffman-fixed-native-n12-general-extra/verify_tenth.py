"""Replay the tenth-share certificate after extracting the existing replay archive here."""
import gzip, hashlib, json, runpy
from fractions import Fraction as F
from pathlib import Path

root = Path(__file__).resolve().parent
ns = runpy.run_path(str(root / "verify.py"))
cols, eq, ub, idx, V, S, target = (ns[name] for name in ("cols","eq","ub","idx","V","S","target"))
orig = (root / "dual-tenth.json.gz").read_bytes()
assert hashlib.sha256(orig).hexdigest() == "ce6b1ad5523934afa29e19a121c2f1b1c1931d9e2bbaa80d2d0d9aab7bad70b5"
d = json.loads(gzip.decompress(orig))
assert len(d) == 147 and len({i for i,z in d}) == 147
assert sum(i < len(eq) for i,z in d) == 136
rr = [F(int(j == target)) for j in range(len(cols))]
for j, x in enumerate(V['C339'] - 22 * V['C222'] - 231 * V['_o']):
    rr[idx["x",j]] += 400*x - F(V["G337"][j], 10)
lb = F(0)
for i, z in d:
    assert 0 <= i < len(eq)+len(ub)
    z = F(z)
    assert z and (i < len(eq) or z < 0)
    row, b = (eq + ub)[i]
    lb += z*b
    for j, w in row.items():
        rr[j] -= z*w
assert lb == F(2663832,17275) and min(rr) >= 0
for j,t in enumerate(cols):
    if rr[j] and t[0] == "x":
        assert S["basis"][t[1]] in ("U016","U018","U026","U121","C014")
rhs = 10 * lb
assert -(-rhs.numerator // rhs.denominator) == 1543
print("Tenth-share certificate exact: 10M + 4000L - G337 >=", rhs, "so at least 1543")
