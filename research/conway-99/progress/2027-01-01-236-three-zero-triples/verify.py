from itertools import combinations,permutations
from collections import Counter
def c(n,e):return 21*n+2*n*n-14*e
def sh(q,v,z):return z+23+2*(7*v+2*q)
for r,w in enumerate((3,2,1,0,0)):
 admissible=[]
 for j in range(26):
  n=c(7+r,3*r+j)+144-4*(77+4*r)
  assert n==81-9*r+2*r*r-14*j
  if n>=11*(3+r):admissible.append(j)
 assert max(admissible)==w
assert c(11,12)+144-4*93==77
assert 2*7>4*3
for overlap in (1,2):
 A={0,1,2};B=(set([0,3,4]) if overlap==1 else set([0,1,3]))
 assert len(A&B)==overlap
 V=A|B;t,u=max(V)+1,max(V)+2;K=V|{t,u};base={tuple(sorted((s,x))) for s,R in ((t,A),(u,B)) for x in R}
 opt=list((a,b) for a in A-B for b in B-A)
 if overlap==1:opt.append((t,u))
 for mask in range(1<<len(opt)):
  e=base|{tuple(sorted(o)) for i,o in enumerate(opt) if mask>>i&1};deg=Counter(v for edge in e for v in edge)
  cost=c(len(K),len(e))+36-2*(11*len(V)+8)
  mass=11*(len(K)-2);p=sum(3-deg[i]-int(i in V)>0 for i in K)
  allowed=(cost>=mass+2*p)
  assert allowed==(overlap==1 and mask==0)
allT=list(map(frozenset,combinations(range(7),3)))
forms=Counter()
for family in combinations(allT,3):
 a,b,d=family
 if max(len(a&b),len(b&d),len(a&d))>1:continue
 key=tuple(sorted((len(a&b),len(b&d),len(a&d))))+(len(a&b&d),)
 forms[key]+=1
want=[((0,1,1,0),[(0,1,2),(2,3,4),(4,5,6)]),((1,1,1,0),[(0,1,2),(0,3,4),(1,3,5)]),((1,1,1,1),[(0,1,2),(0,3,4),(0,5,6)])]
assert set(forms)==set(k for k,f in want)
for k,f in want:
 orbit={tuple(sorted(tuple(sorted(p[v] for v in T)) for T in f)) for p in permutations(range(7))}
 assert len(orbit)==forms[k]
assert -9+6==-3 and 99+2*(-66)+72==39 and sh(3,-2,39)==46 and 46==44+2
print('PASS: all 5 global budgets, 34 private-edge and center patterns combined; labeled linear triple families:',dict(sorted(forms.items())))
