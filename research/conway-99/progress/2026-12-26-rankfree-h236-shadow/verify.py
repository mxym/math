from itertools import combinations
from math import comb
S=range(7);P=list(combinations(S,2))
H=set([(0,1),(0,2),(1,2),(0,3),(0,4),(3,4),(1,5),(3,5),(5,6),(2,6),(4,6)])
def adj(i,j):return tuple(sorted((i,j)))in H
R={v:2-adj(*v)-sum(adj(v[0],k) and adj(v[1],k)for k in S)for v in P}
D=[v for v in P if R[v]]
assert all(c in [0,1]for c in R.values())and D==[(1,4),(1,5),(2,3),(2,6),(3,5),(4,6),(5,6)]
assert all(not all(R[p]for p in combinations(v,2))for v in combinations(S,3))
assert [sum(i in e for e in H) for i in S]==[4,3,3,3,3,3,3]
assert all(sum(i in e for e in D)==sum(j!=0 and adj(i,j)for j in S)for i in range(1,7))
dbl=len(D);single=7*14-2*len(H)-2*dbl;blind=99-7-dbl-single
assert (dbl,single,blind)==(7,62,23)
assert (dbl+6+blind,dbl-(6+blind),single+1)==(36,-22,63)
assert 99*comb(7,2)*2==693*6==4158
assert all(k*(k-1)<=2*k and k*(k-1)<=6 for k in range(4))
assert 2+2*4158==8318
print('PASS true 236 / double-H shadow, actual negative theta component, two separate shore budgets, and seventh coefficient bound 8318.')
