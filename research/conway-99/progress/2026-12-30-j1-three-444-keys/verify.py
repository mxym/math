from itertools import combinations,product
V=range(6);pairs=list(combinations(V,2));maxedges=0;passed=0
for m in range(1<<15):
 es=[e for i,e in enumerate(pairs)if m>>i&1];ends=set()
 for v in V:
  N=[b if a==v else a for a,b in es if v in(a,b)]
  ends.update(tuple(sorted(t))for t in combinations(N,2))
 if len(ends)<=1:
  maxedges=max(maxedges,len(es));passed+=1
assert maxedges==3
sp=(0,1,-1,2,-2,3,-3,4,-4,7,-7)
assert {tuple(sorted(q))for q in product(sp,repeat=4)if sum(q)==19 and all(k!=7 for k in q[1:])}=={(4,4,4,7)}
assert 2*40-42==2*19 and 42+28-56==14
print('32768 six-site graphs;',passed,'passing, largest',maxedges,'; only cross tariff 7,4,4,4 PASS')
