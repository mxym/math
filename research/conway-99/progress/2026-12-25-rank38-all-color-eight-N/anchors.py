from itertools import product,permutations
from functools import lru_cache
from math import comb
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
from importlib.util import spec_from_file_location,module_from_spec
from subprocess import run
import sys
assert __debug__
base=Path(sys.argv[3])
assert sha256((base/'frames.py').read_bytes()).hexdigest()=='8f0023f93c41be5f71bef68ec13f4db0b6925922091ed364a35aa153adf226de'
sp=spec_from_file_location('frame',base/'frames.py');fr=module_from_spec(sp);sp.loader.exec_module(fr)
T=fr.pr.Tu
@lru_cache(None)
def cand():
 return [a for a in product(range(7),repeat=6)if sum(x*x for x in a)%7==4 and sum(a[:4]) and not (sum(x>0 for x in a[:4])==1 and sum(a[:4])==2)]
def four(m,cap,d,p,c,h):
 u=m;D=[1+z for z in d];coins=cap-sum(z*(z+1)for z in d);q=[p,c,h];base=[1+d[0],2+sum(d[:2]),3+3*d[0]]
 def out(q):
  p,c,h=q;return max(T(p+c+h,4),comb(p,2)-p//2+T(c,4)+T(h,4)+p*c)
 V=[]
 for a in cand():
  s0=sum(a[:4]);k=min(s0-1,2);w=sum(x*y for x,y in zip(D,a));nz=[i for i,x in enumerate(a[:4])if x]
  if q[k] and w+sum(x*y for x,y in zip(q,base))-base[k]+out(q)<=coins:V.append((k,w,a,min(m,D[nz[0]])if len(nz)==1 else m))
 V.sort();n=len(V);w=[[4*sum(x*y for x,y in zip(a[2],b[2]))%7 for b in V]for a in V];bad=[[not w[i][j]and sum(not(x or y)for x,y in zip(V[i][2][:4],V[j][2][:4]))>=3 for j in range(n)]for i in range(n)]
 co=[x[1]for x in V];ct=[0]*n;hist=[];ans=[];nodes=0
 def go(st,q,bb):
  nonlocal nodes
  nodes+=1
  if not sum(q):
   ans.append((tuple(V[j][2]for j in hist),bb));return
  ids=[j for j in range(st,n)if q[V[j][0]] and ct[j]<V[j][3] and co[j]<=bb and not any(bad[i][j] for i in hist)]
  buckets=[[j for j in ids if V[j][0]==k]for k in range(3)]
  mm=[min((co[j]for j in b),default=10000)for b in buckets]
  if sum(x*y for x,y in zip(q,mm))+out(q)>bb:return
  aux=[sorted(co[i]+2*t for i in b for t in range(min(q[k],V[i][3]-ct[i]))) for k,b in enumerate(buckets)]
  if any(len(v)<z for v,z in zip(aux,q)) or sum(sum(v[:z])for v,z in zip(aux,q))>bb:return
  for i in ids:
   l=V[i][0];price=co[i];q[l]-=1
   if price+sum(x*y for x,y in zip(q,mm))+out(q)<=bb:
    ct[i]+=1;hist.append(i)
    for j in range(i,n):co[j]+=w[i][j]
    go(i,q,bb-price)
    for j in range(i,n):co[j]-=w[i][j]
    hist.pop();ct[i]-=1
   q[l]+=1
 go(0,q,coins)
 return nodes,ans

import inspect
fb=fr.fb;ss=inspect.getsource(fb.enumeration).replace('def enumeration','def all5').replace('co=[u[0]','ans=set();hist=[];co=[u[0]').replace('if c+h==0:return True','''if c+h==0:
   ans.add(tuple(sorted(tuple(P[i][2]) for i in hist)));return False''').replace('cnt[i]+=1;found=dfs','hist.append(i);cnt[i]+=1;found=dfs').replace('cnt[i]-=1\n','cnt[i]-=1;hist.pop()\n').replace('return nodes','return ans,nodes')
g=dict(fb.__dict__);exec(ss,g);all5=g['all5']
def frames5(m,cap):
 outs=set();stats=[]
 for r in fb.cases(m,cap):
  d,c,h=r;ans,nodes=all5(m,cap,d,c,h);stats.append((r,nodes,len(ans)))
  for a in ans:
   L=list(a)
   for i,dup in enumerate(d):
    x=tuple(2*int(j==i)for j in range(6));L += [x]*(1+dup)
   L=tuple(sorted(L)); assert len(L)==m
   # Keep minimum image among sign-permutation coordinates preserving these five oriented frame anchors. More aggressive charts may coincide but need not be quotiented.
   O=[]
   for perm in permutations(range(5)):
    if tuple(d[j]for j in perm)!=d:continue
    for flip in (1,6):O.append(tuple(sorted(tuple(x[j]for j in perm)+(x[5]*flip%7,)for x in L)))
   outs.add(min(O))
 print("five",m,cap,len(stats),sum(n for r,n,v in stats),sum(v for r,n,v in stats),len(outs),flush=True)
 return sorted(outs)

digs=[y for y in product(range(7),repeat=6)if sum(x*x for x in y)%7==4 and sum(x>0 for x in y)>1]
def w(a,b):return 4*sum(x*y for x,y in zip(a,b))%7
def run6(m,cap):
 result=set();stats=0;all6=fb.six(m,cap)
 for ns,h,_ in all6:
  for ng in product(*(range(n//2+1)for n in ns)):
   b=sum(n*(n-1)+3*j*(n-j)for n,j in zip(ns,ng))
   if b>cap or any(ns[i]==ns[i+1]and ng[i]<ng[i+1]for i in range(5)):continue
   lines=[]
   for i,(n,v)in enumerate(zip(ns,ng)):
    for s,q in ((2,n-v),(5,v)):lines += [tuple(s*int(z==i)for z in range(6))]*q
   if h==0:result.add(tuple(sorted(lines)));continue
   C=[];wt=[]
   for y in digs:
    cost=sum((n-j)*d+j*(-d%7)for n,j,d in zip(ns,ng,y))
    if cost<=cap-b:C.append(y);wt.append(cost)
   if not C:continue
   mn=min(wt);C=[(w0,y)for y,w0 in zip(C,wt)if w0+(h-1)*mn+T(h,6)<=cap-b];C.sort();new=[]
   def rec(st,cnt,wleft,ys):
    if not cnt:new.append(tuple(ys));return
    for i in range(st,len(C)):
     z,y=C[i]
     if cnt*z+T(cnt,6)>wleft:break
     p=z+sum(w(y,t)for t in ys)
     if p+(cnt-1)*z+T(cnt-1,6)>wleft:continue
     rec(i,cnt-1,wleft-p,ys+[y])
   rec(0,h,cap-b,[]);stats+=len(new)
   for ys in new:
    perms=[z for z in permutations(range(6))if all((ns[i],ng[i])==(ns[z[i]],ng[z[i]])for i in range(6))]
    sg=[s for s in product(*( (1,6)if n==2*j else(1,) for n,j in zip(ns,ng)))]
    canonical=min(tuple(sorted(tuple(y[z[i]]*si[i]%7 for i in range(6))for y in ys))for z in perms for si in sg)
    result.add(tuple(sorted(lines+list(canonical))))
 print('canonical6',m,cap,len(result),'raw off',stats,flush=True)
 return sorted(result)

def charts(m,cap):
 a=list(fr.cases4(m,cap));states=[];nodes=0
 for d,p,c,h in a:
  n,kept=four(m,cap,d,p,c,h);nodes+=n;states+=kept
 assert not states and (m,nodes) in [(16,93333),(15,107116)]
 print("four",m,cap,len(a),nodes,flush=True)
 # Check Kang-Pikhurko threshold and the finite field rank for every 3-part size.
 from math import comb
 z=comb(m,2)-cap;turan=comb(m,2)-T(m,3)
 assert z>turan-m//3+1
 for a in range(m+1):
  for b in range(m-a+1):
   ns=(a,b,m-a-b);inside=sum(comb(n,2)for n in ns)
   if inside<=cap:
    rank=sum(n-int(n>0 and n%7==6)for n in ns)
    assert rank-2*(cap-inside)>6
 B=frames5(m,cap);C=run6(m,cap);assert (m,len(C))in [(16,67),(15,87)]
 return B+C
