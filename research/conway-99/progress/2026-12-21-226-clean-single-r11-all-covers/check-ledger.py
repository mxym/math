#!/usr/bin/env python3
"""Check the finite coverage accounting; this is not the graph verifier."""
import json
from pathlib import Path

p = Path(__file__).with_name("cover-ledger.json")
s = json.loads(p.read_text())
covers = s["covers"]
assert [r["part"] for r in covers] == list(range(4))
assert [r["cover"] for r in covers] == [[1,1,1,1],[2,1,1],[2,2],[3,1]]
assert [r["totals"][4] for r in covers] == [9,534,794,1459]
assert all(r["totals"][4] == r["totals"][5] for r in covers)
entries = s["part4"]["intervals"]
seen = []
count = 0
for z in entries:
    lo, hi = z["J"]
    assert lo <= hi
    seen.extend(range(lo, hi+1))
    if "totals" in z:
        n0,n1,n2,n3,n4,n5 = z["totals"]
        assert n0 == hi-lo+1 and n4 == n5
        count += n4
    else:
        assert (lo, hi, z["projectionCount"]) in {(1,710,578),(1361,1680,594)}
        count += z["projectionCount"]
assert seen == list(range(1, 1+s["part4"]["Jtotal"]))
assert s["part4"]["Jtotal"] == 1728
assert count == s["part4"]["projectionTotal"]
assert count + sum(r["totals"][4] for r in covers) == s["projectionTotal"]
assert s["terminalResiduals"] == 0
print(f"5 complete covers, {s['projectionTotal']} projected cores, no terminal residual")
