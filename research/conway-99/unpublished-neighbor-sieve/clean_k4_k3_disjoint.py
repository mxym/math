"""No disjoint clean K4 and K3 at one root. Run next to clean_k4_k3_cross_edge.py."""
from collections import Counter
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O")

def face(Q, i):
    # e ranges over the 6 K4 edges. Keep its 3 edges not incident to i.
    blocks = [range(4*j,4*j+4) for j,e in enumerate(combinations(range(4),2)) if i not in e]
    assert len(blocks) == 3
    pairs = [(x,y) for X,Y in combinations(blocks,2) for x in X for y in Y]
    assert all((Q[x] >> y) & 1 == 0 for x,y in pairs)
    left = {(x,y): 2-(Q[x]&Q[y]).bit_count() for x,y in pairs}
    assert min(left.values()) >= 0
    for X,Y in combinations(blocks,2):
        assert all(sum(left[x,y] for x in X) == 3 for y in Y)
        assert all(sum(left[x,y] for y in Y) == 3 for x in X)

    # Distinct still-needed common neighbors of x and y must be
    # distinguished by their neighbor in the third packet.
    for X,Y in combinations(blocks,2):
        Z, = [T for T in blocks if T!=X and T!=Y]
        for x,y in product(X,Y):
            need = left[x,y]
            ok = sum((Q[x]&Q[z]).bit_count() < 2 and
                     (Q[y]&Q[z]).bit_count() < 2 for z in Z)
            if ok < need:
                return False
    return True

counts = Counter()
def visit(Q, n):
    assert len(Q) == 51
    bad = sum(not face(Q,i) for i in range(4))
    assert bad >= 1
    counts[n,bad] += 1

def run():
    source = Path(__file__).with_name("clean_k4_k3_cross_edge.py").read_bytes().replace(b"\r\n",b"\n")
    assert sha256(source).hexdigest() == "b81982ecd6be0e68ebcae25852da49dc1484212c00cdbf3c3b9bb4e41e2ce5bc"
    hook = b"  assert len(L)<=1,(D,R,P,L)\n"
    assert source.count(hook)==1
    code = source.replace(hook,hook+b"  visit(Q,len(L))\n")
    exec(compile(code, "clean_k4_k3_cross_edge.py", "exec"), {"visit": visit})
    assert sum(counts.values())==768
    assert {b:sum(c for (u,k),c in counts.items() if k==b) for b in (1,2)}=={1:384,2:384}
    print("eligible cross edges, faces failing support, chart count")
    for (n,bad),total in sorted(counts.items()):
        print(n,bad,total)

if __name__ == "__main__":
    run()
