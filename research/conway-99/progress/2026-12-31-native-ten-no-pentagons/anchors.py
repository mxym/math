from itertools import combinations as C,product,permutations
from collections import Counter
from functools import lru_cache
import json,sys
from pathlib import Path
D=Path(__file__).resolve().parent
es=list(C(range(5),2));dm=range(1,32)
swap=lambda a:(a>>3&1)|(a>>2&1)<<1|(a>>1&1)<<2|(a&1)<<3 # A1 A2 A3 A4
pg=[tuple((k+s*i)%5 for i in range(5))for s,k in product((1,-1),range(5))]
maps=[[sum((b>>i&1)<<p[i]for i in range(5))for b in range(32)]for p in pg]
R0=[3*int((j-i)%5 not in(1,4))for i,j in es];RR=[tuple(v+(b>>i&1)for i,v in enumerate(R0))for b in range(1024)]
def front():
 # explicit pin partition 1=both pins at same site,2=distinct; A2/A3 common high optional
 P=set()
 for pair in ((9,),(1,8)):
  for ab in product((0,2,4,6),repeat=len(pair)):
   z=list(a|b for a,b in zip(pair,ab));a=z.count(15)+z.count(7)+z.count(14)
   if a>1:continue
   for more in range(2-a):
    A=z+([6]if more else [])
    for bs in product(*[[m for m in dm if m.bit_count()==1+b.bit_count()]for b in A]):
     sig=tuple(sorted((p,m)for p,m in zip(A,bs)))
     if sig in P:continue
     orb={tuple(sorted(((swap(p)if f else p),v[m])for p,m in sig))for v,f in product(maps,(0,1))}
     if sig!=min(orb):continue
     P.add(sig)
 print('exceptional pins',len(P),flush=True)
 return sorted(P)
def spread(eq,T,target,hi,pos=2):
 # split T ordinary D-pair multiplicities between A2 and A3
 d0=[sum(m>>j&1 for p,m in eq if p&pos)for j in range(5)]
 other=6^pos;d1=[sum(int(m>>j&1)for p,m in eq if p&other)for j in range(5)]
 D=[sum(t for t,e in zip(T,es)if i in e)for i in range(5)]
 lo=[max(0,3-d0[i],D[i]+d1[i]-4)for i in range(5)]
 up=[min(D[i],4-d0[i],D[i]+d1[i]-3)for i in range(5)]
 if any(a>b for a,b in zip(lo,up))or not sum(lo)<=target*2<=sum(up):return
 # enumerate, low degree bounds as unprocessed edges expire
 l=[0]*5;r=D[:];curr=[]
 def go(k,t):
  if not t<=target or any(l[i]>up[i]or l[i]+r[i]<lo[i]for i in range(5)):return
  if k==10:
   if t==target:yield tuple(curr)
   return
  i,j=es[k];v=T[k];r[i]-=v;r[j]-=v
  for a in range(min(target-t,v,up[i]-l[i],up[j]-l[j])+1):
   l[i]+=a;l[j]+=a;curr.append(a);yield from go(k+1,t+a);curr.pop();l[i]-=a;l[j]-=a
  r[i]+=v;r[j]+=v
 yield from go(0,0)
def make():
 out=set();P=front();stage=[0]*4
 for u,hi in enumerate(P):
  stat2=8-sum(bool(p&2)for p,m in hi);stat3=8-sum(bool(p&4)for p,m in hi)
  hit=[sum(m>>i&1 for p,m in hi)for i in range(5)];coll=[sum(m>>i&m>>j&1 for p,m in hi)for i,j in es]
  G=[(f,v)for v,f in product(maps,(0,1))if tuple(sorted(((swap(p)if f else p),v[m])for p,m in hi))==hi]
  for R in RR:
   if sum(R)!=stat2+stat3+sum(coll):continue
   T=[a-b for a,b in zip(R,coll)]
   if min(T)<0:continue
   SI=[8-hit[i]-sum(t for t,e in zip(T,es)if i in e)for i in range(5)]
   if min(SI)<0:continue
   stage[0]+=1
   for vec in spread(hi,T,stat2,None):
    stage[1]+=1
    a=[p*32+m for p,m in hi]
    for i,c in enumerate(SI):a.extend([1<<i]*c)
    for (i,j),t,l in zip(es,T,vec):a.extend([64+(1<<i)+(1<<j)]*l);a.extend([128+(1<<i)+(1<<j)]*(t-l))
    a=tuple(sorted(a));assert len(a)==22
    if len(G)>1 and a!=min(tuple(sorted(32*(swap(m>>5)if f else m>>5)+v[m&31]for m in a))for f,v in G):continue
    out.add(a)
  if u%300==0:print(u,len(out),stage[:2],flush=True)
 print('all',len(out),stage,flush=True);return sorted(out)
