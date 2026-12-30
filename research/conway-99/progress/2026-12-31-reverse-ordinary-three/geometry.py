from itertools import combinations
from collections import Counter
import json
from pathlib import Path
P=Path(__file__).resolve().parent
boards=json.loads((P/'core18.json').read_text());assert len(boards)==26
C4=list(combinations(range(9),4))
def derive(rr):
 G=tuple(x<<9 for x in rr)+tuple(sum(1<<k for k,r in enumerate(rr)if r>>j&1)for j in range(9))
 choices=[]
 for I in C4:
  for J in C4:
   m=sum(1<<k for k in I)+sum(1<<(k+9)for k in J)
   e=sum((G[i]&m).bit_count()for i in I)
   if e not in (11,12)or any((G[i]&m).bit_count()>3 for i in I+tuple(j+9 for j in J)):continue
   # for every other site of w, zero in f, must have at most two touching f positions of either sign.
   if any((g&m).bit_count()>2 for k,g in enumerate(G)if not m>>k&1):continue
   choices.append(m)
 return G,choices
def compat(g,m,n):
 H=m&n;a=H&511;b=H^a;u=a.bit_count();v=b.bit_count()
 if max(u,v)<=1:return True
 if max(u,v)>2:return False
 if any((g[i]&b)!=b for i in range(9)if a>>i&1):return False
 for A,B in ((a,b),(b,a)):
  if A.bit_count()==2:
   i,j=[i for i in range(18)if A>>i&1]
   if (g[i]&g[j])&~B:return False
 return True


def autos(src):
 R=list(src);L=[sum(1<<i for i,z in enumerate(R)if z>>j&1)for j in range(9)];out=[]
 for T,offset in ((R,0),(L,9)):
  S=[sum(1<<i for i,z in enumerate(T)if z>>j&1)for j in range(9)]
  perm=[]
  def go(rr):
   i=len(perm)
   if i==9:
    mapx=lambda k:sum(1<<p for n,p in enumerate(perm)if k>>n&1)
    if set(map(mapx,L))!=set(S):return
    cols=tuple(S.index(mapx(k)) for k in L)
    out.append(tuple(p+offset for p in perm)+tuple(9-offset+j for j in cols));return
   for j in rr:
    if any((R[i]&R[k]).bit_count()!=(T[j]&T[p]).bit_count() for k,p in enumerate(perm)):continue
    perm.append(j);go(rr-{j});perm.pop()
  go(set(range(9)))
 return out
def census(rr,h):
 G,cc=derive(rr);auts=autos(rr)
 maps=[{m:sum(1<<p[i]for i in range(18)if m>>i&1)for m in cc}for p in auts]
 tab=Counter()
 def visit(k,I):
  if len(I)==h:
   t=min(tuple(sorted(p[m]for m in I))for p in maps);tab[t]+=1;return
  for j in range(k,len(cc)):
   m=cc[j]
   if all(compat(G,v,m)for v in I):visit(j+1,I+(m,))
 visit(0,());return G,tab

from itertools import product
def masks(g):
 cnt=Counter();rr=[]
 for h in range(4):
  for I in combinations(range(9),h):
   for J in combinations(range(9,18),h):
    k=sum(1<<i for i in I+J)
    if any((g[i]&k).bit_count()>1 for i in I+J):continue
    if any((g[i]&g[j]).bit_count()>=2-(g[i]>>j&1)for i,j in combinations(I+J,2)):continue
    rr.append(k)
 return rr
F=511;E=F<<9
def columns(g,C,neg):
 b={}
 opts=[]
 def add(v):opts.append({k:i for k,i in v.items()if i})
 for i in range(18):b['n',i]=14-g[i].bit_count()
 for i,j in combinations(range(18),2):b['q',i,j]=2-(g[i]>>j&1)-(g[i]&g[j]).bit_count()
 b['tot']=81
 for s,m in enumerate(C):
  for v in (1,-1):b['sz',s,v]=4
  for i in range(18):
   ci=(-1 if i<9 else 1)*(m>>i&1)
   b['eq',s,i]=-4*ci+(g[i]&m&F).bit_count()-(g[i]&m&E).bit_count()
 spec=[]; b["fano"]=1;add({"fano":1})
 for s,t in combinations(range(len(C)),2):
  a=C[s]&C[t]&E;d=C[s]&C[t]&F
  Q=[]
  for v in [(1,1,0,0),(2,2,1,1),(0,0,1,1),(1,1,2,2)]:
   if v[0]+v[1]-v[2]-v[3] in (-1,1):continue
   if a.bit_count()!=v[0]or d.bit_count()!=v[1]:continue
   if v==(2,2,1,1)and not compat(g,C[s],C[t]):continue
   Q.append(v)
  Q=[x for x in Q if (x[0]+x[1]-x[2]-x[3]<0)==(neg==(s,t))]
  if not Q:return None,None
  sk=('class',s,t);b[sk]=1
  for sg,x in enumerate((a,d,0,0)):b['cell',s,t,sg]=-x.bit_count()
  for v in Q:add({sk:1,'fano':int(v[0]+v[1]-v[2]-v[3]<0),**{('cell',s,t,k):-z for k,z in enumerate(v)}})
  if not Q:return None,None
  spec.append((s,t,a,d,Q))
 Ws=[]
 for s,t,a,d,Q in spec:
  vv=[(1 if i<9 else -1)*(1-(C[s]>>i&1)-(C[t]>>i&1))for i in range(18)]
  pp=sum(1<<i for i,v in enumerate(vv)if v==1);mm=sum(1<<i for i,v in enumerate(vv)if v==-1)
  fc=neg==(s,t)
  lim=0 if fc else 1
  for i,v in enumerate(vv):
   for sign,mask in ((1,pp),(-1,mm)):
    deg=(g[i]&mask).bit_count()
    # same-shore matching, exact degree difference; Fano heights.
    cap=(lim if v==sign else (4+lim)if v==-sign else 1 if fc else 14)
    if cap<deg:return None,None
    ky=('hit',s,t,i,sign);b[ky]=cap-deg;add({ky:1})
  Ws.append((s,t,pp,mm,fc))
 for k in masks(g):
  ids=[i for i in range(18)if k>>i&1]
  vals=[]
  for m in C:
   z=[]
   for f in (0,1,-1):
    pos=(m&E&k).bit_count();neg=(m&F&k).bit_count();pp=(~m&F&k).bit_count();nn=(~m&E&k).bit_count()
    if f==1 and (pos or pp)or f==-1 and (neg or nn):continue
    if not f and (max(pos,neg)>2 or max(pp,nn)>3):continue
    z.append(f)
   vals.append(z)
  base={'tot':1};base.update({('n',i):1 for i in ids});base.update({('q',i,j):1 for i,j in combinations(ids,2)})
  for row in product(*vals):
   if row.count(1)>1 or row.count(-1)>1:continue
   cs={}
   for s,t,a,d,Q in spec:
    u,v=row[s],row[t]
    if not u or not v:continue
    typ={(1,1):0,(-1,-1):1,(1,-1):2,(-1,1):3}[u,v]
    if max(x[typ]for x in Q)<=((a,d,0,0)[typ]).bit_count():break
    if min(x==(2,2,1,1)for x in Q):
     if typ>=2 and k&(a|d):break
     if typ==0 and (k&d)!=d or typ==1 and (k&a)!=a:break
    cs['cell',s,t,typ]=1
   else:
    # An exterior station of Q sees at most the known feasible degrees of its two shores.
    xc={}
    for s,t,pp,mm,fc in Ws:
     u=row[s]+row[t];lim=0 if fc else 1
     if any((k&msk).bit_count()>(lim if u==sg else 4+lim if u==-sg else 1 if fc else 14)for sg,msk in ((1,pp),(-1,mm))):break
     if u:
      xc.update({('hit',s,t,i,u):1 for i in ids})
    else:
     col=dict(base);col.update(cs);col.update(xc)
     for s,v in enumerate(row):
      if v:
       col['sz',s,v]=1;col.update({('eq',s,i):v for i in ids})
     add(col)
 return b,opts

