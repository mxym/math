from itertools import combinations,product,permutations
from collections import Counter
def cost(k,e):return 21*k+2*k*k-14*e
def shift(z,q,v):return z+23+2*(7*v+2*q)
assert cost(4,3)==74 and 74+36-2*(3*11+4)==36
assert [36+cost(2,e)+2*(-10-10) for e in [0,1]]==[46,32]
assert shift(36,2,-2)==39 and shift(39,3,-2)==46
def graph(edges,n):
 g=[set() for _ in range(n)]
 for i,j in edges:g[i].add(j);g[j].add(i)
 return g
J=graph([(0,i) for i in (1,2,3)],4)
two=[]
for a,b in combinations(range(4),2):
 n=2-int(b in J[a])-len(J[a]&J[b]);assert n==1
 two.append({a,b})
one=4*14-2*3-2*len(two);none=99-4-one-len(two)
assert [none,one,len(two)]==[51,38,6]
for m in range(16):
 S={i for i in range(4) if m>>i&1}
 if 0 in S and len(S-{0})>1:continue
 if 0 not in S and len(S)>2:continue
 assert len(S)<=2
 # no third neighbor is possible and all six two-subsets above are the only candidates
 if len(S)==2:assert S in two
 assert (1-len(S))>=-1
# Unit involution's signed cross inventory
n=Counter({(1,1):3,(-1,-1):6,(0,-1):19,(-1,0):19,(1,-1):4,(-1,1):4,(0,0):44})
for j in (0,1):
 assert sum(q[j]*v for q,v in n.items())==-22 and sum(q[j]**2*v for q,v in n.items())==36
assert sum(n.values())==99 and sum(q[0]*q[1]*v for q,v in n.items())==1
for p in permutations(range(5)):
 t,x,y,z,w=p
 for a in (True,False):
  K=graph([(t,x),(t,y),(t,z)]+([(w,t),(w,x)] if a else [(w,x),(w,y)]),5)
  Y={t:0,x:1,y:1,z:1,w:0};P=[3-len(K[i])-Y[i] for i in range(5)]
  assert P[w]==P[z]==1
  if a:
   assert P[y]==1 and P[t]==-1 and P[x]==0
   assert K[w]&K[y]&K[z]=={t}
   assert K[w]&K[t]=={x} and not K[t]&K[y] and not K[t]&K[z]
   assert all(t in K[i]&K[j] for i,j in combinations((w,y,z),2))
  else:
   assert P[t]==P[x]==P[y]==0 and K[t]&K[w]=={x,y} and not K[w]&K[z]
   W={i for i in K[w] if not P[i]};U={i for i in K[z] if not P[i]}
   assert W=={x,y} and U=={t}
   # Every possible exterior P-zero can touch at most one mark; it cannot join the star.
   for bits in range(32):
    S={i for i in range(5) if bits>>i&1}
    if len(S)>1:continue
    if w in S:assert not S&U
    if z in S:assert not S&W
  assert cost(5,5)+39-2*(30+7*sum(P))==36
# Number of disjoint components of sizes (1,2) and (2,1), allowing both source orientations.
for s,want in [(4,2),(5,3)]:
 arr=[(a,b) for a,b in product(range(s+1),repeat=2) if a+2*b<=s and 2*a+b<=s]
 assert max(a+b for a,b in arr)==want
assert 2*3+1==7
print('PASS: all contact degrees, cost 36/39/46, 120 x 2 signed five-vertex patterns and component caps 2/3.')
