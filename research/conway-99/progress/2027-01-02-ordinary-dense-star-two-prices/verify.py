"""Zhang, Yongxian. Two integer prices on heavy ordinary stars."""
from pathlib import Path
from hashlib import sha256
from math import comb
import json
import argparse


def pinned(path, expected):
    b = path.read_bytes()
    assert sha256(b).hexdigest() == expected
    return b


def main():
    if not __debug__:
        raise RuntimeError("enable assertions")
    here = Path(__file__).resolve().parent
    par = argparse.ArgumentParser()
    par.add_argument("--base", type=Path, default=here.parent/"2027-01-02-ordinary-all-stars-cap-twenty-two")
    par.add_argument("--prior", type=Path, default=here.parent/"2027-01-02-ordinary-no-uniform-four-edge")
    a = par.parse_args()
    source = pinned(a.base/"verify.py", "b1c7ef8e9f2a870de202296d8957d4e979320fed66ffab4e1e836a6e3688302b")
    skip = b", (10, 3, 8)"
    assert source.count(skip) == 1
    ns = {"__file__": str(a.base/"verify.py"), "__name__": "previous"}
    exec(source.replace(skip, b""), ns)
    profiles = list(ns["get_profiles"](a.prior))
    assert len(profiles) == 1280
    assert sum((t,y,d) == (10,3,8) for t,y,d,c in profiles) == 2
    types = {ns["kind"](t,y,d) for t,y,d,c in profiles}
    A = list(ns["tips"](profiles))
    for row, (t,y,d,c) in zip(A,profiles):
        row["Z"] = sum(j*(j-4)*c[j] for j in range(1,6))
        assert row["Z"] == 2*sum(comb(j,2)*c[j] for j in range(1,6)) - 3*(3*t-y)
    B = list(ns["edges"](types))
    assert (len(types),len(A),len(B)) == (23,1280,1412)
    first = json.loads(pinned(a.base/"price.json", "1e1174045f26bea569f9cb7f34815abe847b1dd489a86aab8822506a2323877a"))
    second = json.loads((here/"collision.json").read_bytes())
    for prices, count, scale, coeff in [(first,62,24,(-190,-171,173,-11,0)),
                                        (second,64,20,(-47124,-80661,50295,-2947,4865))]:
        assert len(prices) == count and all(type(v) is int and v for v in prices.values())
        assert set(prices) <= {str(k) for row in A+B for k in row}
        value = lambda row: sum(prices.get(str(key),0)*v for key,v in row.items())
        low = min(map(value,A+B))
        assert low >= 0
        ledgers = [{"k":1}, {"t":4,"y":2,"Z":-30}, {"d":2}, {"sing":-1}, {"Z":4}]
        assert tuple(map(value,ledgers)) == tuple(scale*x for x in coeff)
        print(count,"nonzero prices, minimum",low,"coefficients",coeff)
    def ceil(x,y): return -((-x)//y)
    table = []
    for k in (12,13,14):
        out = []
        for m in (20,21,22):
            s = ceil(190*k+171*m,173)
            p = ceil(47124*k+80661*m-50295*s,4865)
            if k==12:
                assert 173*s-190*k-171*m < 22
            out.append((s,p))
        print("tips",k,"(s, P at s)",out)
        table.append(out)
    assert table == [[(33,107),(34,113),(35,120)],
                     [(35,96),(36,102),(37,109)],
                     [(36,96),(37,102),(38,108)]]
    print("PASS: both prices on 1280 tip and 1412 edge columns")


if __name__ == "__main__":
    main()

