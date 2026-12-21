#!/usr/bin/env python3
"""Exact arithmetic for the three changed rows. Optional input is the public ZIP."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations_with_replacement
from pathlib import Path
from zipfile import ZipFile
import json
import sys

from finite import require

# Price numerators in units of 10^-14. Coefficients have denominator 10^7.
groups = ((0, 1, 2), (3, 4), (5, 6))
coarse = {(0, 1): (58387598, 66163932397034), (1, 1): (43869536, 8877389422637),
          (1, 2): (27821561, 26885810022747)}
fine = {
    (0, 3): 14232771554885, (1, 3): 9743937587277, (2, 3): 8836617210991,
    (0, 4): 14528573875997, (1, 4): 9936948060865, (2, 4): 8981142635221,
    (3, 3): 2197240862017, (3, 4): 4469395060591, (4, 4): 2237553332452,
    (3, 5): 6772430083468, (4, 5): 6819363221465,
    (3, 6): 6756574030353, (4, 6): 6674548649357,
}


def compare(path):
    def read(name, digest):
        raw = archive.read('work/below170/weights/'+name+'.json')
        require(sha256(raw).hexdigest() == digest, name)
        return json.loads(raw)

    with ZipFile(path) as archive:
        data = read('advance-actual-seed', '3d7f6d7694ae9622a7efa85e89905252d925d0d1d4862804a9b540b849496919')
        proof = read('proof-1700', 'd554e7af932435ff95db488c3bf94fff983566cd3e34af4732c1e215ae2987ca')
    require(data["denominator"] == 10**7, "denominator")
    rows = {tuple(k[1:]): (w, Q(c)) for k, w, c in data["weights"] if k[0] == 1}
    for (i, j), (w, n) in coarse.items():
        require(rows[100+i, 100+j] == (w, Q(n, 10**14)), "coarse row")
    updated = {tuple(r["marks"]): Q(r["after"]) for r in proof["rows"]}
    for k, n in fine.items():
        w, c = rows[k]
        require(w > 0 and updated.get(k, c) == Q(n, 10**14), k)
    require(proof['finite_fee'] == '1/25000', 'reserve')
    print("All three coarse rows and thirteen fine rows match the two public tables.")


def main():
    gain = Q()
    increase = Q()
    for (i, j), (w, old) in coarse.items():
        keys = [(r, s) for r, s in combinations_with_replacement(range(7), 2)
                if r in groups[i] and s in groups[j]]
        total = sum(fine[k] for k in keys)
        require(total > old, (i, j))
        print(i, j, len(keys), total, total-old)
        gain += Q(w*(total-old), 18*10**21)
        increase += Q(w*(len(keys)-1), 10**7)
    require(Q('0.00058882360') < gain < Q('0.00058882361'), gain)
    require(increase < 47, increase)
    reserve = Q(21, 10**6) + Q(3, 18*10**7)*(Q('739.3281823')+increase)
    require(reserve < Q(1, 25000), reserve)
    b0, b = Q(699998, 10**6), Q(699947, 10**6)
    # log(1+x) <= x
    margin = Q(3439258, 10**12) + gain - 8*(b0-b)/b
    print("gain", gain, "added coefficient mass", increase, "reserve", reserve)
    print("strict margin over the strip, trillionths", int(margin*10**12))
    require(margin > Q(9, 10**6), margin)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        compare(Path(sys.argv[1]))
    main()
