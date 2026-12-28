import itertools,collections
from pathlib import Path
R=(53,77,83,106,154,166,169,212)
def adj(i,j):return 0 if (i<8)==(j<8)else (R[min(i,j)]>>(max(i,j)-8))&1
def all8():
 P,N=range(8),range(8,16);ret=[set(),set(),set()];out=[()] + [(a,b)for a in P for b in N]
 du=lambda a,b,u:sum(adj(i,a)*adj(i,b)for i in u)==1
 for shore,other in [(P,N),(N,P)]:
  assert all(sum(adj(i,j)for j in other)==4 for i in shore)
  assert all(sum(adj(i,k)*adj(j,k)for k in other)in (1,2)for i,j in itertools.combinations(shore,2))
  assert not any(all(du(i,j,other)for i,j in itertools.combinations(q,2))for q in itertools.combinations(shore,3))
 out+=[(*a,*b)for a in itertools.combinations(P,2)if du(*a,N) for b in itertools.combinations(N,2)if du(*b,P)]
 assert len(out)==129
 menus=collections.defaultdict(set);patterns=collections.defaultdict(set)
 for p in P:
  for t in N:
   if not adj(p,t):continue
   for u in itertools.permutations(j for j in N if j!=t and adj(p,j)):
    for v in itertools.permutations(i for i in P if i!=p and adj(i,t)):
     k=sum(adj(i,j)for i in u for j in v)
     if any(adj(i,j)!=int(a==b and a<k)for a,i in enumerate(u) for b,j in enumerate(v)):continue
     z=tuple(u)+tuple(v);hidden=set((*P,*N))-{p,t,*z};assert len(hidden)==8
     masks=[sum(adj(i,j)<<a for a,i in enumerate(z))for j in hidden]
     pos=tuple(sorted(sum(adj(i,j)<<a for a,i in enumerate(z))for j in hidden if j<8));neg=tuple(sorted(sum(adj(i,j)<<a for a,i in enumerate(z))for j in hidden if j>=8))
     ex=tuple(sorted({sum((i in T)<<a for a,i in enumerate(z))for T in out if p not in T and t not in T}))
     menus[k].add((pos,neg,ex));patterns[k].add((pos,neg))
 return menus
