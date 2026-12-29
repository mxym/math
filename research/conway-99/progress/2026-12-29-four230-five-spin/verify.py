from itertools import combinations
from math import comb
A={s:{r for r in range(32) if (r^s).bit_count()>=4} for s in range(32)}
assert all(len(v)==6 and not any(x in A[y] for x,y in combinations(v,2)) for v in A.values())
g={0}
while True:
 G=g|{x^v for v in range(32) if v.bit_count()==4 for x in g}
 if G==g: break
 g=G
assert g=={x for x in range(32) if x.bit_count()%2==0}
assert [t for t in range(8) if t>=4 and t%2==0 and 5*(t-4)//2<=t]==[4,6]
assert all((a-b)%4 for a in range(3) for b in range(3) if a!=b)
assert all(6*a>2*comb(a,2) and 6*a-3>2*comb(a,2) for a in range(1,7))
assert 2*7*5>44
print('PASS 32 signatures/96 allowed edges, two parity classes, both population cases impossible')
