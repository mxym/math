from itertools import combinations,product
from collections import Counter
import json
lines=[(1,i)for i in range(7)]+[(0,1)]
cells=list(product(range(7),repeat=2));u=19
n17=[[0,2,3,5,5,2],[0,2,4,4,4,3],[0,3,4,2,4,4],[0,4,4,4,3,2],[1,1,3,5,4,3],[1,2,3,3,4,4],[1,3,3,4,5,1],[1,3,4,3,4,2],[1,5,5,2,2,2],[2,2,3,5,2,3],[2,2,4,3,3,3]]
n16=[(1,4,3,3,4,1),(2,3,3,3,3,2)]
def forms(v,c):return (v[0]*c[0]+v[1]*c[1])%7
def opts(t,h,k):
 mom=(t[0]**2+t[1]**2)%7;out=set()
 for n in h:
  for s in range(1,7):
   b=[k]+[0]*6
   for i,x in enumerate(n,1):b[i*s%7]=x
   if sum(i*i*x for i,x in enumerate(b))%7==mom:out.add(tuple(b))
 return sorted(out)
ww={(j,k):opts(t,n16 if k==3 else n17,k)for j,t in enumerate(lines)for k in [2,3]}
def lifts(n,k):
 if n[0]!=k:return
 d=(u-sum(n))//7
 if d<0 or sum(n)+7*d!=u:return
 def go(i,y,rem):
  if i==7:
   if rem==0:yield tuple(y)
   return
  for x in range(rem+1):yield from go(i+1,y+[n[i]+7*x],rem-x)
 yield from go(1,[k],d)
def solve(ks):
 order=sorted(range(8),key=lambda j:len(ww[j,ks[j]]) if ks[j]>1 else 1000)
 sel=order[:6];v,w=order[-2:]
 assert all(ks[j]>1 for j in sel)
 cu=sorted(cells,key=lambda c:(forms(lines[v],c),forms(lines[w],c)))
 idx=[[forms(lines[j],c)for c in cu]for j in sel]
 lists=[[(row,[row[i]for i in Q])for row in ww[j,ks[j]]]for j,Q in zip(sel,idx)]
 fixed=[x[0] for x in lists if len(x)==1];other=[x for x in lists if len(x)>1]
 base=[sum(o[1][i]for o in fixed)for i in range(49)]
 for tuples in product(*other):
  z=[19-vv-sum(d[1][i]for d in tuples)for i,vv in enumerate(base)]
  if (z[0]-ks[v]-ks[w])%7:continue
  b=[(z[7*i]-ks[w])%7 for i in range(7)];d=[(z[j]-ks[v])%7 for j in range(7)]
  if sum(b)>19 or sum(d)>19 or (19-sum(b))%7 or (19-sum(d))%7:continue
  if any((b[i]+d[j]-z[i*7+j])%7 for i in range(1,7)for j in range(1,7)):continue
  for e,f in product(lifts(b,ks[v]),lifts(d,ks[w])):
   if ks[v]>1 and e not in ww[v,ks[v]]:continue
   if ks[w]>1 and f not in ww[w,ks[w]]:continue
   h=[(e[i]+f[j]-z[i*7+j])//7 for i in range(7)for j in range(7)]
   if min(h)<0 or h[0] or sum(h)!=19:continue
   h=tuple(dict(zip(cu,h))[p] for p in cells)
   yield h
def allsol():
 D=Counter();raw=set()
 for which in product(range(4),repeat=8):
  if sum(which)!=19:continue
  for h in solve(which):
   raw.add(h);D[tuple(which.count(i)for i in range(4))]+=1
 print('P',len(raw),D,flush=True)
 assert len(raw)==40 and D=={(1,1,0,6):24,(0,2,1,5):16}
 bad={(0,1,2,8,5,2),(0,2,4,4,9,0),(0,2,4,11,2,0),(1,1,2,7,2,5),(0,2,4,4,2,7)}
 def canonical(n):
  out=[]
  for sc in range(1,7):
   w=[0]*6
   for i,k in enumerate(n,1):w[i*sc%7-1]=k
   out.append(tuple(w))
  return min(out)
 all_long=Counter();hit=set()
 for index,table in enumerate(sorted(raw)):
  for t in lines:
   h=[0]*7
   for c,z in zip(cells,table):h[forms(t,c)]+=z
   if sum(h[1:])>=18:
    a=canonical(h[1:]);all_long[a]+=1
    if a in bad:hit.add(index)
 assert len(all_long)==6 and set(all_long)==bad|{(1,3,5,5,3,1)} and len(hit)==40
 # Cost-128 equality with u>=20 requires all four nonsquare projective
 # directions to be minimum weight 16. Check their absolute-1 incidence.
 T=[t for t in cells if (t[0]**2+t[1]**2)%7==6 and t<((-t[0])%7,(-t[1])%7)]
 assert len(T)==4
 for t in T:
  vals=opts(t,n16,3);assert len(vals)==1 and vals[0][1]+vals[0][6]==6
 for c in cells[1:]:
  rr=(c[0]**2+c[1]**2)%7;count=sum(forms(t,c)in(1,6)for t in T)
  if rr==1:assert count==0
  if rr==6:assert count==1
 print('PASS exact Radon inversion: all 40 physical label inventories hit, forcing at least 20 nonzero stations. Equality at cost 128 cannot supply 24 mandatory absolute-one hits.')
allsol()
