import numpy as np,itertools,sys,hashlib,collections
from pathlib import Path
D=Path(__file__).resolve().parent
tr0=list(itertools.combinations(range(7),3));tt=[t for i,t in enumerate(tr0)if (2908840579>>i)&1];Z=np.array([[int(k in t)for t in tt]for k in range(7)],dtype=np.int64)
pairs=[next((i,j)for i,j in itertools.combinations(range(14),2)if len(set(tt[i])|set(tt[j]))==6 and s not in tt[i]and s not in tt[j])for s in range(7)]
F=np.array([[(i&j).bit_count()%2 for j in range(8)]for i in range(8)],np.int64);ptn=[[(0,1),(2,3)],[(0,2),(1,3)],[(0,3),(1,2)]]
def perms(S):
 if not S:yield ();return
 a,*other=S
 for i,b in enumerate(other):
  for rest in perms(other[:i]+other[i+1:]):yield ((a,b),)+rest
ts=set(tuple(t)for t in tt);H=[]
for w in itertools.permutations(range(7)):
 gs=[tuple(sorted(w[i]for i in t))for t in tt]
 if set(gs)==ts:H.append([tt.index(t)for t in gs])
assert len(H)==42
def canon(ar):return tuple(sorted(tuple(sorted(t))for t in ar))
keep=pairs[:2]
free=sorted(k for e in pairs[2:]for k in e)
L=[p for p in perms(free) if all(len(set(tt[i])&set(tt[j]))<=1 for i,j in p)]
maps=[]
for h in H:
 if set(canon([(h[a],h[b])for a,b in keep]))==set(canon(keep)):
  maps.append([L.index(canon([(h[x],h[y])for x,y in p])) for p in L])
assert len(maps)==2
S=[set(p)for p in L]
R=[]
for a,pp in enumerate(L):
 for b,ma in enumerate(L):
  if S[a]&S[b] or min((w[a],w[b])for w in maps)!=(a,b):continue
  orb=len(set((w[a],w[b])for w in maps));ordered=list(pp)+list(keep)
  im=list(range(14))
  for x,y in list(ma)+list(keep):im[x]=y;im[y]=x
  R.append([21*orb,*[v for e in ordered for v in e],*im])
with open(D/"fano35-mate-two-geometry.dat","w")as f:
 for r in R:print(*r,file=f)
print("single alignment fiber",len(L),"aligned pair stabilizer",len(maps),"geometry orbits",len(R),"total",sum(g[0]for g in R));assert len(R)==19039 and sum(g[0]for g in R)==793674


