"""Reconstruct the common physical L-pair capacities for the six three-centre hub templates."""
from common import Cases,add,combinations
from collections import Counter
want=[[(2,5),(3,4),(3,5)],[(0,5),(2,5),(3,4)],[(0,5),(2,5),(3,4)],[(0,4),(2,5),(3,5)],[(0,4),(2,5),(3,5)],[(0,4),(2,5),(3,5)]]
for (typ,A,stars),exp in zip(Cases,want):
 G=tuple(A)
 for m in stars:G=add(G,m)
 assert not any(A[i]>>j&1 for i,j in combinations(range(7),2))
 needs=[(i,j,k)for i,j in combinations(range(7),2)if(k:=2-(G[i]&G[j]).bit_count())]
 assert all(k==1 for i,j,k in needs)
 E=[(i,j)for i,j,k in needs];assert E==exp
 twice=[set(e)&set(f)for e,f in combinations(E,2)];twice=[next(iter(x))for x in twice if x]
 assert len(set(twice))==len(twice)==(2 if typ==5 else 1)and 6 not in twice
 print(typ,E,twice)
print('PASS: six physical missing-pair graphs')
