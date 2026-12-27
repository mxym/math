from itertools import combinations
import sys,json
D=json.loads([s for s in sys.stdin if s.startswith('[[')][-1]);assert len(D)==371
for n in (135,147):
 A=D[n];edges=[(a,b)for a,b in combinations(range(7),2)if A[a]>>b&1];assert edges==[(1,2),(3,5)]
 for a,b in edges:
  e=1<<a|1<<b;P=[i for i in range(25)if 3*(e>>i&1)-(A[i]&e).bit_count()-(1 if i<7 else -1)==1]
  E=[(k,m)for k,m in combinations(P,2)if A[k]>>m&1]
  assert (P,E)==(([1,2,11,12,16,23,24],[(1,2),(12,16)])if a==1 else([3,5,8,10,14,17,22],[(3,5)]))
print('PASS both residual tight types have exactly one one-positive-edge reflection')
