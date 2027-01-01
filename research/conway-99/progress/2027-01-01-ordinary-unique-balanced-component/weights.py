"""Independent check of the local edge to square charge, in eighths."""
from itertools import combinations
from collections import Counter
rows=(43,86,89,101,149,172,178,202)
edges={(i,j) for i in range(8) for j in range(8) if rows[j]>>i&1}
squares=[]
for i,h in combinations(range(8),2):
    for j,k in combinations(range(8),2):
        q={(i,j),(i,k),(h,j),(h,k)}
        if q<=edges:squares.append(q)
roots={e for e in edges if sum(e in q for q in squares)==3}
assert len(edges)==32 and len(squares)==20 and len(roots)==16
n=[len(q&roots) for q in squares]
assert Counter(n)=={2:12,3:8}
types={e:sum(c==3 and e in q for c,q in zip(n,squares)) for e in roots}
assert Counter(types.values())=={1:8,2:8}
def price(e,j):
    if e not in roots or e not in squares[j]:return 0
    return 4 if n[j]==2 else 1+types[e]
for e in roots:
    assert sum(price(e,j) for j in range(20))==10
for j,q in enumerate(squares):
    assert sum(price(e,j) for e in q)==8
    assert all(price(e,j)>=2 for e in q&roots)

def beta(x):
    a,b=divmod(x,12)
    return 6*a*(a-1)+b*a
for k in (8,12,16):
    for m in range(19-k):
        internal=10*k*(k//4-1)
        guest_to_block=10*m*(k//4)
        block_to_guest=2*m*3*k//4
        guest_pairs=2*2*beta(3*m)
        assert internal+guest_to_block+block_to_guest+guest_pairs==4*(5*k*(k-4)//8+k*m+beta(3*m))
print("PASS 32 core edges, 16 eligible, 20 squares, weights and guest costs")

