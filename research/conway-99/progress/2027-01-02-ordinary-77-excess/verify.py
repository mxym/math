"""Small arithmetic cross-check; proof of the graph reductions is in README.md."""
from math import comb

assert 77 * 16 - 12 * 99 == 44
assert 56 * 77 - 99 * 84 // 2 == 154
pairs = []
for k in range(81):
    for e in range(k+1):
        w = 4158 + 2*(k-e) - 56*77
        if w < 0:
            continue
        assert w % 2 == 0 and w + 2*e == 2*(k-77)
        assert k >= 79 or 4*w <= 8
        assert w <= 6
        pairs.append((w, e))
assert all(q-2 <= comb(q-1, 2) for q in range(2, 78))
assert all(7*(m-12) + w < 0 for w, _ in pairs for m in range(12))

def maximum(h):
    # Keep every possible total internal degree, including its parity.
    max_degree = min(h-1, 14)
    cap = [min(comb(a,2), h-1-a if h<22 else 14) for a in range(max_degree+1)]
    assert all(3*c <= 7*a for a,c in enumerate(cap))
    states = {0:0}
    for _ in range(h):
        new = {}
        for d,v in states.items():
            for a,c in enumerate(cap):
                if 9*(d+a) <= 27*h + h*h:
                    new[d+a] = max(new.get(d+a, -1), v+c)
        states = new
    return max(v for d,v in states.items() if d%2 == 0)

for h0,h1,upper in [(1,21,892*9),(22,22,8194)]:
    results = []
    for h in range(h0,h1+1):
        n = maximum(h)
        for w,e in pairs:
            loss = (6 if h<22 else 4)*w + 4*e
            coarse = 7*(27*h+h*h) + 27*loss
            assert 27*(n+loss) <= coarse <= upper < 27*308
            results.append((n+loss,h,w,e))
    print('h',h0,'through',h1,'max (upper,h,w,e)',max(results))
print('PASS: 77 ordinary axes; K >= 79, even loads K >= 81.')
