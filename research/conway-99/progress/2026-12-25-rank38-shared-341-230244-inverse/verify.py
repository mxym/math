from itertools import combinations,product
def model(shared,c,pair):
 p,a,b,g=range(4); H1={4,5};H2={6,7}
 P1={p,a};P2={p,b}if shared else {b,g}; Q1=P1|H1;Q2=P2|H2
 E={frozenset(e)for e in [*product(P1,H1),*product(P2,H2),*pair]}
 def adj(i,j):return int(i!=j and frozenset((i,j))in E)
 def D(S,i):return 3*(i in S)-sum(adj(i,j)for j in S)
 def dot(S,T):return 21*len(S&T)+2*len(S)*len(T)-7*sum(adj(i,j)for i in S for j in T)
 assert dot(Q1,Q1)==dot(Q2,Q2)==60
 xx=dot(Q1,Q2);delta=120-2*xx;w=100-delta
 if shared:
  assert (xx,delta,w)==(25,70,30)
  assert D(Q1,g)==D(Q2,g)==0  # actual Y(g)=+1
 else:
  assert (xx,delta,w)==(32-7*c,56+14*c,44-14*c)
  if c<=1:
   hats=[i for i in H1|H2 if D(Q1,i)+D(Q2,i)>0]
   assert len(hats)==4-2*c
   assert all({j for j in range(4)if adj(i,j)}in (P1,P2)for i in hats)
 return w
assert model(True,0,[])==30
edges=list(product((4,5),(6,7)))
for j in range(3):
 for es in combinations(edges,j):
  if any(x[0]==y[0] or x[1]==y[1] for x,y in combinations(es,2)):continue
  model(False,j,es)
pairs=list(combinations(range(4),2))
assert all(any(set(a)&set(b)for a,b in combinations(trio,2))for trio in combinations(pairs,3))
assert 30+23-2*(14+4)==17<21 and 30+23+2*(-14+4)==33
assert 44-28<22
print('PASS: shared-root negative double; all 7 disjoint hat-matchings; physical root-pair inverse 230/244 and sharp multiplicity ceiling 2')
