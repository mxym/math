"""Exact finite obstruction to the eight-column physical support parity."""
from collections import Counter
from itertools import combinations, product

labels=((1,0),(-1,0),(0,1),(0,-1),(2,2),(-2,-2),(2,-2),(-2,2))
FLOOR = {0:22,2:22,4:44}
def one_floor(c,r):
    for n in range(0,101,2):
        if (9*n-11*c*c-6*sum(a*a for a in r))%7:
            continue
        if n==0 and c==0 and not any(r):
            return 0  # permissive for genuine zero
        if n>=FLOOR[abs(c)] and not (abs(c)==2 and n==26):
            return n
    raise AssertionError((c,r))

def price(T):
    total=0
    for tail in product((-1,1),repeat=3):
        sign=(1,*tail)
        c=sum(sign)
        r=tuple((4*sum(s*labels[i][j] for i,s in zip(T,sign)))%7 for j in (0,1))
        total+=one_floor(c,r)
    return total

prices={sum(1<<i for i in S):price(S) for S in combinations(range(8),4)}
# Self-dual even codes contain the all-one vector. Extend by actual
# weight-four masks, enforcing self-orthogonality and distance each time.
C={frozenset((0,255))}
for _ in range(3):
    nxt=set()
    for code in C:
        for w in prices:
            if w in code or any((u&w).bit_count()%2 for u in code):
                continue
            f=code|frozenset(u^w for u in code)
            if all(v==0 or v.bit_count()>=4 for v in f):
                nxt.add(f)
    C=nxt
assert len(C)==30
bad=Counter(sum(prices.get(w,0)>256 for w in code) for code in C)
assert bad=={2:16,4:12,8:2}
print('All',len(C),'codes excluded. Forbidden weight-four word counts:',dict(sorted(bad.items())))
