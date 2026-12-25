from itertools import product,combinations
from collections import Counter
V=list(product(range(3),repeat=2));V0=range(3);X=[(i,j,0)for i,j in V];Y=[(i,j,1 if j else 0)for i,j in V];U=sorted(set(X+Y));A={u:set()for u in U}
for G in (X,Y):
 for a,b in combinations(G,2):
  if a[0]==b[0]or a[1]==b[1]:A[a].add(b);A[b].add(a)
assert len(U)==15
def lab(u):
 if u in U:return (u[0],u[0])
 return tuple(p[0]for p in u)
S={u:A[u]for u in U};P={u:1 for u in U}
for x,y in product(X,Y):
 if x==y: m=14-len(A[x])
 elif x not in Y and y not in X:m=2-int(y in A[x])-len(A[x]&A[y])
 else:continue
 assert m>=0
 if m:S[x,y]={x,y};P[x,y]=m
assert sum(P.values())==99
def direct(a,b):
 x,y=((s-r)%3 for r,s in zip(a,b))
 if not x and not y:return 0
 if not x:return 1
 if not y:return 2
 return 3 if x==y else 4
def nd(p,d):return p[0]*2 if d==0 else p[d]
N=Counter()
for s,n in P.items():N[lab(s)]+=n
assert all(N[i]==(17 if i[0]==i[1]else 8)for i in V)
F=[(a,b)for a in V for b in V if a[0]==a[1]and b[0]!=b[1]and a[0] not in b]
O=[(b,b)for b in V if b[0]!=b[1]]
def fee(s,p):
 d={w:nd(p,direct(s,w))for w in V}
 def m(v,w):return 2*d[v]*d[w]+(s==v)*d[w]+(s==w)*d[v]
 return sum(m(*o)for o in O)-sum(m(*o)for o in F)
groups=Counter();total=0
for s,n in P.items():
 l=lab(s)
 if s in A:
  d=Counter()
  for t,nt in P.items():
   if s in S[t]:d[lab(t)]+=nt
  p=tuple(sum(d[v]for v in V if direct(l,v)==i)//2 for i in range(5))
  assert all(d[v]==nd(p,direct(l,v))for v in V)
  ps=[p]
 else:
  eq=[u for u in S[s]if lab(u)==l];z=len(eq)-sum(b in A[a]for a,b in combinations(eq,2))
  ps=[(z,2-z,2-z,q,3+z-q)for q in range(4+z)]
 assert all(sum(q)==7 and min(q)>=0 for q in ps)
 mn=min(fee(l,p)for p in ps);groups[s in A,ps[0],mn]+=n;total+=mn*n
def target(a,b):return 4*N[a]*N[b]+24*(a==b)*N[a]
rhs=sum(target(*o)for o in O)-sum(target(*o)for o in F)
assert (len(O),len(F),total,rhs)==(6,6,-528,-576)
print('populations; min per-site price',sorted(groups.items()))
print('PASS 99-site exact required',rhs,'vs lower',total,'strict gap',total-rhs)
