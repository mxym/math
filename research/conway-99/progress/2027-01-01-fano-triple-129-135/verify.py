"""Exact all-rank arithmetic for the four charge-one receipts."""
from itertools import combinations, product
from collections import Counter
if not __debug__:
    raise RuntimeError('run without -O')

# Fano design and its rooted blind sites, independent of any ordering.
V=range(1,8)
def linked(i,j):return (i&j).bit_count()%2==1
def misses(M):return {u for u in V if all(not linked(u,t) for t in M)}
squares=[]
for a,b in combinations(V,2):
    c,d=[j for j in V if linked(a,j) and linked(b,j)]
    assert misses((c,d))=={a^b} and misses((a,b))=={c^d}
    squares.append(({a,b},{c,d},a^b,c^d))
pairs=Counter()
for P,N,p,n in squares:
    for Q,M,q,m in squares:
        if P&Q or N&M:continue
        hit=(p in Q,n in M,q in P,m in N)
        assert hit in ((True,False,False,True),(False,True,True,False))
        pairs[hit]+=1
assert len(squares)==21 and sorted(pairs.values())==[84,84]
print('Opposite private signs:',sum(pairs.values()),'ordered disjoint square pairs')

T=range(3)
blue=list(combinations(T,2))
def ok(M,edges):
    for i,j in blue:
        shared=[k for k in T if M[i][k] and M[j][k]]
        if shared and (i,j) not in edges:return False
    # Two full columns would contain the same three distinct negative tips.
    return sum(all(M[i][k] for i in T) for k in T)<=1
for b in range(4):
    n=3*14+2*(3+b)
    assert n+23-2*21==29+2*b
    assert 9+b+20+b==29+2*b and (9+b)-(20+b)==-11
    assert n-21==27+2*b and n-28==20+2*b
    assert 4*4-4-2==10 < n-28
    hist=Counter()
    for row,col in product(combinations(blue,b),repeat=2):
        for M in product(product((0,1),repeat=3),repeat=3):
            if ok(M,row) and ok(list(zip(*M)),col):
                hist[sum(map(sum,M))]+=1
    k=max(hist)
    assert k==(3,5,5,7)[b] and 4*k+2*(9-k)<n-21
    print('blue',b,'maximum strong cells in relaxation',k,
          'cross sum at most',18+2*k,'required',n-21)

keys=set()
for ab,bc,ca in product((1,2),repeat=3):
    un=(4-ab-ca)+(4-ab-bc)+(4-bc-ca)
    if not 0<=un<=2:continue
    keys.add(tuple(sorted((ab,bc,ca))))
assert keys=={(1,2,2),(2,2,2)}
print('PASS all four unmarked maps injective; red keys',sorted(keys))

