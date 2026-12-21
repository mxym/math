from itertools import product,permutations,combinations
from collections import Counter
from pathlib import Path
def get8():
 C={0:8}
 def go(i,C):
  if i==8:return tuple(sorted(v for v,n in C.items() for _ in range(n)))
  for h in product(*(range(n+1)for n in C.values())):
   if sum(h)!=4 or any(sum(z for z,c in zip(h,C)if c>>j&1)!=2-((i-j)%8 in(1,7))for j in range(i)):continue
   D={}
   for (w,k),t in zip(C.items(),h):
    if (w.bit_count()+7-i<4 and k!=t)or(w.bit_count()==4 and t):break
    if k-t:D[w]=k-t
    if t:D[w+(1<<i)]=t
   else:
    p=go(i+1,D)
    if p and all((x&y).bit_count()<=2 for x,y in combinations(p,2)):return p
 return go(0,C)
def templates(W):
 n=len(W);out=Counter()
 for a in permutations(range(n),3):
  N=[[j for j,c in enumerate(W)if tuple(c>>v&1 for v in a)==pat]for pat in [(1,1,1),(1,1,0),(1,0,1)]]
  for T in product(*N):
   b=[j for j in range(n)if j not in T];key=[]
   for P in permutations(j for j in range(n)if j not in a):
    vs=a+P
    C=[sum((W[j]>>k&1)<<i for i,k in enumerate(vs))for j in list(T)+b]
    key.append(tuple(C[:3]+sorted(C[3:])))
   out[min(key)]+=1
 return out

import itertools as it
def data():
 F0=[sum(((i&j).bit_count()%2)<<(i-1)for i in range(1,8))for j in range(1,8)]
 W8=(53,77,83,106,154,166,169,212)
 assert get8()==W8
 L,KW=templates(F0),templates(W8);assert list(L.values())==[168] and list(KW.values())==[8]*16
 W=list(L)+list(KW);F=W[0];P0=[0,1,2];N0=[3,4,5];pf=list(range(6,10));nf=list(range(10,14));pt=list(range(14,19));nt=list(range(19,24))
 def counts(w):return [[sum(y>>j&1 for y in w[:3]) for j in range(3,len(w))],[(x%8).bit_count() for x in w[3:]]]
 def mat(P,N,W):return [(x,y) for j,y in enumerate(N) for i,x in enumerate(P) if W[j]>>i&1]
 def mappings(Q,V,deg):
  return sorted(set(tuple(zip(p,V))for p in it.permutations(tuple(a for x,y in zip(Q,deg)for a in [x]*y))))
 c0=mat(P0+pf,N0+nf,F);c=[0]*4
 for j,t in enumerate(W[1:]):
  if not all(x==1 for side in counts(t) for x in side):continue
  c[0]+=1; edges=c0+mat(P0+pt,N0+nt,t)
  V=[0]*24
  for x,y in edges:V[x]|=1<<y;V[y]|=1<<x
  M=[mappings(Q,R,s) for Q,R,s in zip([pf,nf],[pt,nt],counts(F))]
  for es,fs in it.product(*M):
   c[1]+=1;Z=V.copy()
   for i,h in es+fs:Z[i]|=1<<h;Z[h]|=1<<i
   if any((a&b).bit_count()+(a>>k&1)>2 for i,a in enumerate(Z)for k,b in enumerate(Z[:i])):continue
   c[2]+=1;yield Z
 assert c[:3]==[2,7200,328];print('two templates; 7200 overlays; 328 local two-walk candidates')
