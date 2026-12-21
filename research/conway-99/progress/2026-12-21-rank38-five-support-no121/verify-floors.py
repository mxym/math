#!/usr/bin/env python3
"""Replay population floors for the nine rank-38 five-type supports without 121."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import gzip
import json

PATH = Path(__file__).with_name("floors.json.gz")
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
    verified = {}
    for label, (a, bound, terms) in p["duals"].items():
        face, name = label.split(";")
        s, target = tuple(map(int, face.split(","))), int(name)
        assert len(s) == 4 and set(s) <= POOL and target in set(s) | {337}
        a = set(a)
        assert GLOBAL_ABSENCE <= a <= GLOBAL_ABSENCE | (POOL - set(s))
        assert a == GLOBAL_ABSENCE | (POOL - set(s))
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
        right = combine((344, v[f"U{target:03}"]))
        assert left == right
        verified[(s, target)] = bound
    from math import ceil
    assert len(verified) == 33
    assert len({s for s, k in verified}) == 9
    expected = {
        (16,20,24,127): (106759,185115,26),
        (16,20,125,127): (139507,179748,34),
        (16,24,127,230): (76832,162304,19),
        (16,125,127,230): (76832,149740,19),
        (16,127,226,230): (59160,61184,15),
        (20,24,125,127): (123896,199983,30),
        (20,24,127,226): (160075,45593,39),
        (20,125,127,226): (102566,49869,25),
        (20,125,127,230): (118560,167540,29),
    }
    result = {s:(ceil(verified[s,337]),ceil(verified[s,127]),ceil(verified[s,337]/4158)) for s in expected}
    assert result == expected
    print("33 exact population floors; extra types, 337 floor, 127 floor, same-positive floor:")
    for s in sorted(result):
        print(s,*result[s])

if __name__ == "__main__":
    main()
