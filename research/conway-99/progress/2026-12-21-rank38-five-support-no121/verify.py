#!/usr/bin/env python3
"""Replay the rank-38 five-type faces without 121 using exact rational sums."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import gzip
import json

PATH = Path(__file__).with_name("certificates.json.gz")
POOL = {16, 20, 24, 125, 127, 226, 228, 230}
GLOBAL_ABSENCE = {18, 26, 121}

def combine(*terms):
    return [sum(c * r[j] for c, r in terms) for j in range(138)]

def main():
    with gzip.open(PATH, "rt") as f:
        p = json.load(f)
    rows = {k: list(map(F, r)) for k, r in p["rows"].items()}
    v = {k: list(map(F, r)) for k, r in p["native"].items()}
    o = v["_o"]
    assert o == [0] * 137 + [1]
    raw = combine(*[(c, rows[k]) for k, c in p["raw234-terms"].items()]) if "234independent" in rows else None
    closed = set()
    for label, (a, target, bound, terms) in p["duals"].items():
        s = tuple(map(int, label.split(",")))
        assert len(s) == 4 and set(s) <= POOL and s not in closed
        a = set(a)
        assert GLOBAL_ABSENCE <= a <= GLOBAL_ABSENCE | (POOL - set(s))
        assert set(target) == POOL - set(s) - a and target
        coeffs = []
        for k, weight in terms.items():
            weight = F(weight)
            assert weight > 0 and len(rows[k]) == 138
            if k.startswith("no") and k[2:].isdigit():
                t = int(k[2:])
                assert t in a and rows[k] == [-z for z in v[f"U{t:03}"]]
            elif k == "capN016-3464":
                assert rows[k] == combine((3464, o), (-344, v["U016"]))
            elif k == "Fano-4":
                assert 24 in a and (20 in a or 230 in a)
                assert rows[k] == combine((4, o), (-1, v["G014"]))
            elif k == "Fano-198":
                assert 20 in a
                assert rows[k] == combine((198, o), (-1, v["G014"]))
            elif k == "234independent":
                assert 121 in a and 26 in a
                assert rows[k] == combine((1, raw), (-22, v["U121"]), (-2, v["U337"]))
            coeffs.append((weight, rows[k]))
        bound = F(bound)
        assert bound > 0
        left = combine((bound, o), *coeffs)
        right = combine(*[(344, v[f"U{k:03}"]) for k in target])
        assert left == right
        closed.add(s)
    remaining = set(combinations(sorted(POOL), 4)) - closed
    assert remaining == set(map(tuple, p["remaining"])) and len(closed) == p["closed-count"]
    print(f"{len(closed)}/70 exact exclusions without 121; remaining extra types: {sorted(remaining)}")

if __name__ == "__main__":
    main()
