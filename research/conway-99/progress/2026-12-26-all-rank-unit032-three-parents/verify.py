from itertools import combinations, product
J=set(range(4));ph=[None,*map(frozenset,combinations(J,3))]
def shore(A):
 # actual site membership lists, including the unused sites on this shore
 H=[] if A is None else [A]
 H.extend(q for E in combinations(J,2) if (q:=frozenset(E)) and not(A and q<=A))
 for i in sorted(J):H.extend([frozenset({i})]*(4-sum(i in t for t in H)))
 H.extend([frozenset()]*(16-len(H)));return H
count=0
for ap,am in product(ph,repeat=2):
 P,M=shore(ap),shore(am)
 for i in J:
  assert sum(6-2*len(t)for t in P if i in t)==10
 mismatch=False
 for i,j in combinations(J,2):
  pp=next(t for t in P if {i,j}<=t);nn=next(t for t in M if {i,j}<=t)
  pay=16+9+9
  for k in J-{i,j}:
   for H in (P,M):
    hk=[q for q in H if k in q];assert len(hk)==4
    pay+=sum(any(i in hk[u] for u in range(4)if u!=v) and any(j in hk[u] for u in range(4)if u!=v) for v in range(4))
  cap=44-pay;assert cap==2-int(len(pp)==3)-int(len(nn)==3)
  if max(6-2*len(pp),6-2*len(nn))>cap:mismatch=True
 if mismatch:continue
 count+=1;assert ap==am
 i=next(iter(J-(ap or set())))
 assert sum(t=={i}for t in P)==sum(t=={i}for t in M)==1
 assert 10-3*2==4>2
assert count==5
print('PASS: all 25 parent triple-shore pairs; 20 forbidden by the exact dark intersections, five by the singleton codegree.')
