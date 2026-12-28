#!/usr/bin/env python3
"""Whole-rank prices with no marker absences. Python 3.10+, standard library."""
import base64
import hashlib
import json
import runpy
from fractions import Fraction as Q
from pathlib import Path

HERE = Path(__file__).resolve().parent
P = HERE.parent


def certificate():
    old = P / '2026-12-26-rank38-three-stock-whole-rank' / 'check.py'
    assert hashlib.sha256(old.read_bytes()).hexdigest() == (
        '20229b035cdf14d8e3d265988a0b49a7ade88faafcbcc31817c00d705a8c8dca')
    prior = runpy.run_path(str(old))
    shards = P / '2026-12-23-rank38-four-family-overlap-2986'
    source = base64.b64decode(b''.join(
        (shards / f'rank38-four-families.zip.b64.{i:02d}').read_bytes()
        for i in range(13)))
    base = (P / '2026-12-24-rank38-global-small-shelf-prices' / 'verify.py').read_bytes()
    r, k, ar, d, n, _, _, _, _, lines, one = prior['replay'](source, base, None)
    assert len(one) == 221
    b, g = ar['G337'], ar['G121']
    t = lines[26] - 4*g
    u, v = 344*ar['U228'], 344*ar['U230']
    e = (238392*r['atom478'] - 12*g)/2
    r['FM'] = ar['G222'] - ar['G014']
    r['lim142'] = 142*one - d
    r['A'] = 344*ar['U125']
    r['cap55'] = 110*one - ar['G014']
    f = ar['G014']/2
    p, c, z = ar['G127'], ar['G444'], ar['G335']
    r['minor'] = p - 2*f + 56*one
    for tag, bound in [('CZ', c/2+z/4), ('L', lines[20]), ('V', v/2)]:
        r['pairs'+tag+'103'] = p/2 + 3*bound - 103*f + 4473*one
    r['viaL'] = r['A'] + p/2 + lines[20] - 54*f + 1485*one
    r['allUZ'] = lines[24] + u/2 + z/4 - 54*f + 1485*one
    r['allCZ'] = lines[24] + c/2 + z/4 - 54*f + 1485*one
    r['edgeCZ'] = e/3 + p/2 + c/2 + z/4 - 54*f + 1485*one
    r['Zext'] = z - 16*f + 864*one
    tests = {
        'base': (b + Q(485899261, 27171923)*n, Q(106232522352, 27171923)),
        'B': (b + 25*n, Q(114543981566, 27171923)),
        'sum': (b+t+50*n, Q(66482, 1)),
        'twoB': (2*b+t+50*n, Q(525822379, 5840)),
        'twoT': (b+2*t+100*n, Q(61476329, 716)),
        'gap': (b-ar['G335']+55*n, Q(14374839, 7822)),
        'U': (b+u+60*n, Q(74357128786088989631, 3747226385557033)),
        'V': (b+v+40*n, Q(9967488297851562844, 540846735679657)),
        'edge': (b+e/4+75*n, Q(878680199124658501, 90189745812070)),
        'axis': (t+g+10*n, Q(6242589, 5045)),
    }
    data = {}
    for i in range(4):
        part = json.loads((HERE/f'prices{i}.json').read_text())
        assert not set(part) & set(data)
        data.update(part)
    assert set(data) == set(tests)
    for name, (target, floor) in tests.items():
        acc = 0*one
        seen = set()
        positive = 0
        for kind, key, value in data[name]:
            q = Q(value)
            assert q and (kind, key) not in seen
            seen.add((kind, key))
            if kind == 'i':
                assert q > 0
                acc += q*r[key]
                positive += 1
            else:
                assert kind == 'e'
                acc += q*k[key]
        assert acc == target - floor*one and len(acc) == 221
        scale = 4 if name == 'edge' else 1
        lower = scale*floor
        print(name, positive, 'inequalities', len(seen)-positive, 'identities',
              'scale', scale, 'ceiling', -(-lower.numerator//lower.denominator))
    assert 106232522352 + 142*916040268 + 110*855253350 == 330388108908
    assert (106232522352 + 485899260)//485899261 == 219


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('assertions required')
    certificate()
