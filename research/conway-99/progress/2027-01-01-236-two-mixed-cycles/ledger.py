from importlib.machinery import SourceFileLoader
g=SourceFileLoader('core','cycles.py').load_module()
from itertools import combinations as C,permutations as P
from collections import Counter
a=(1,2,3);b=(5,6,7);pa=list(C(a,2));pb=list(C(b,2));mask=lambda S:sum(1<<i for i in S)
def candidates():
 for lens,cy in g.domain():
  N={i:{u for u in range(8) if tuple(sorted((i,u))) in g.U} for i in range(8)}
  R={p:2-int(p in g.U)-len(N[p[0]]&N[p[1]])-int(p in cy) for p in g.V}
  for perm in P(b):
   for rev in P(a):
    T=[tuple(sorted(x+(j,))) for x,j in zip(pa,perm)]+[tuple(sorted(x+(j,))) for x,j in zip(pb,rev)]
    rest=R.copy()
    for t in T:
     for p in C(t,2):rest[p]-=1
    if min(rest.values())<0:continue
    D=[p for p in g.V for k in range(rest[p])]
    assert len(D)==15 and all(set(v)&g.X and set(v)&g.Y for v in D)
    N1=[14-len(N[i])-2-sum(i in v for v in D+T) for i in range(8)]
    assert sum(N1)==34 and min(N1)>=0
    yield lens,cy,T,D,N1
if __name__=='__main__':
 C0=Counter();C1=Counter()
 for l,cy,t,d,s in candidates():
  C0[l,(0,4) in cy]+=1;C1[l,(0,4) in cy,cy]+=1
 print('marked',C0,'total',sum(C0.values()));print('touched cycles',len(C1),'distribution',Counter(C1.values()))

