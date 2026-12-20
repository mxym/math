from pathlib import Path
from itertools import permutations,combinations
import numpy as np,sys
sys.path.insert(0,sys.argv[1])
from export import rows
from det import read,build,split
P0=Path('.')
geom=list(rows());H=next(profile for profile in geom if len(profile[2])==3)
def vc(t,d):return [(t//(7**i))%7 for i in range(d)]
def prep(z):
 _,G,W,P=z;d=len(W);rx=[s for s in combinations(range(18),3)if len({j//6 for j in s})>=2 and all(P[i,j]for i,j in combinations(s,2))and all(int(i in s)+sum(G[i,j]for j in s)<=2 for i in range(18))]
 vals=np.array([vc(i,d)for i in range(7**d)])@W%7
 ids={tuple(v):i for i,v in enumerate(vals)};assert len(ids)==7**d
 group={}
 for p in permutations(range(3)):
  hh=[]
  for r in permutations(range(6)):
   a=[-1]*18;a[:6]=[6*p[0]+i for i in r]
   for s in (1,2):
    for i in range(6):a[6*s+i]=next(k for k in range(6*p[s],6*p[s]+6)if G[a[6*(s-1)+i],k])
   if np.array_equal(G[np.ix_(a,a)],G):hh.append([ids[tuple(w[a])]for w in vals])
  group[p]=hh
 return rx,group
X,L=prep(H);cat=read();hh=next(r for r in cat if r[6]=='3');d2=[C for C in geom if len(C[2])==2]
for j,C in enumerate(d2):
 cr=next(r for r in cat if r[:4]==tuple(C[0][:4]));rk,ds,sg=split(build(hh[8:],cr[8:]));assert rk==30 and (sg=='+')==(j==11)
 if j==11:continue
 with (P0/('input-%02d-ns.txt'%j)).open('w')as fp:
  print(*H[2].ravel(),file=fp);print(*H[3].ravel(),file=fp)
  print(*np.vstack([C[2],np.zeros((1,18),dtype=int)]).ravel(),file=fp);print(*C[3].ravel(),file=fp)
 Y,D=prep(C);g=[]
 for p in L:
  for a in L[p]:
   for b in D[p]:g.append(list(a)+list(b))
 g=sorted(set(tuple(x)for x in g))
 with (P0/('pair-%02d.grp'%j)).open('w')as f:
  print(len(g),file=f)
  for r in g:print(*r,file=f)
 with (P0/('pair-%02d.txt'%j)).open('w')as f:
  for (z,t)in ((H,X),(C,Y)):
   name,G,W,P=z;print(len(W),file=f);print(*W.ravel(),file=f);print(*P.ravel(),file=f);print(len(t),file=f)
   for x in t:print(*x,file=f)
   print(*G.ravel(),file=f)
 print(j,len(X),len(Y),len(g),C[0][:4],flush=True)
