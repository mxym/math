"""Zhang, Yongxian. Full pair balances at a 23-axis star with 14 active tips."""
from pathlib import Path
from hashlib import sha256
from itertools import combinations_with_replacement
import json
import sys

here = Path(__file__).resolve().parent


def get_profiles(prior):
    source = (prior / "port.py").read_bytes()
    assert sha256(source).hexdigest() == "e5b07cf5ad055694371e0641ca1c7395dc1271922f20cdb8b9fc45daa1a05fe4"
    assert source.count(b"key=(t,y)") == 1
    ns = {}
    exec(source.replace(b"key=(t,y)", b"key=(t,y,s,c)"), ns)
    stock = ns["port"]()
    assert len(stock) == 1632
    for (t, y, d, c), (delta, _) in stock.items():
        if t >= 12 or (t, y, d) in ((10, 2, 8), (10, 3, 8), (10, 0, 9)):
            continue
        if (t + y > 14 and (t, y) != (8, 7)) or (y == 1 and d == 11):
            continue
        if delta < 9 and (t, y) != (1, 1):
            continue
        if t == 11:
            if c[5] or y >= 3 or delta < (23, 20, 19)[y]:
                continue
            if (y == 0 and d < 11) or (y != 0 and d != 10):
                continue
        yield t, y, d, c


def kind(t, y, d):
    # 5 is the maximum occupancy; only record whether each role is possible.
    return (d, 5 if t > y else 0, 5 if y else 0)


def tips(profiles):
    for t, y, d, c in profiles:
        T = kind(t, y, d)
        row = {"k": 1, "t": t, "y": y, "d": d,
               "sing": d - 1 if t == 1 else -c[1],
               (T, "P"): 2 * y, (T, "C"): t - y}
        for j in range(1, 6):
            row[T, j] = c[j]
        yield row


def edges(types):
    for T, U in combinations_with_replacement(sorted(types), 2):
        for j in range(1, 6):
            def counts(K):
                d, central, peripheral = K
                return range(max(0, 2*j+1-d, j-central), min(j, peripheral)+1)
            for u in counts(T):
                for v in counts(U):
                    if u + v > j:
                        continue
                    row = {}
                    for K, x in ((T, u), (U, v)):
                        for key, val in ((j, 1), ("P", x), ("C", j-u-v)):
                            row[K, key] = row.get((K, key), 0) - val
                    yield row


def verify():
    if not __debug__:
        raise RuntimeError("enable assertions")
    prior = Path(sys.argv[1]) if len(sys.argv)>1 else here.parent/"2027-01-02-ordinary-no-uniform-four-edge"
    profiles = list(get_profiles(prior))
    types = {kind(t, y, d) for t, y, d, c in profiles}
    A, B = list(tips(profiles)), list(edges(types))
    data = json.loads((here / "price.json").read_text())
    assert set(data) <= {str(k) for row in A+B for k in row}
    assert all(type(w) is int and w != 0 for w in data.values())
    assert data["d"] >= 0 and data["sing"] >= 0
    target = {"k": 14, "t": 92, "y": 46, "d": 76, "sing": 0}

    def value(row):
        return sum(data.get(str(key), 0)*n for key, n in row.items())

    assert min(map(value, A+B)) >= 0
    assert value(target) == -456
    assert (len(A), len(types), len(B), len(data)) == (1278, 23, 1412, 62)
    print("PASS:", len(A), "tips,", len(types), "classes,", len(B), "edges,",
          len(data), "prices, target", value(target))


if __name__ == "__main__":
    verify()

