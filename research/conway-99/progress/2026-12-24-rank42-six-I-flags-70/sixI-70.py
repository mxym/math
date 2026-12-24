"""Exact 23 physical station budgets for 3I two-flag hosts on a six-point I."""
from itertools import combinations,permutations
from collections import Counter
I=range(6);pairs=list(combinations(I,2));TR=list(combinations(I,3))
def iogrids(a=0):
 J={tuple([0,1])} if a else set()
 if a==0:gen=(((0,1,2),t) for t in [(3,4,5),(0,3,4)])
 if a:raise Exception()
 for ends in gen:
  deg=[4-sum(p in E for E in ends) for p in I]
  caps=[2-sum(i in E and j in E for E in ends) for i,j in pairs]
  sym=[P for P in permutations(I) if set(tuple(sorted(P[i] for i in E)) for E in ends)==set(ends)]
  sm=[[pairs.index(tuple(sorted((ps[i],ps[j])))) for i,j in pairs] for ps in sym];seen=set()
  def rec(k,vec):
   if k==15:
    if not any(deg):
     ss=tuple(vec)
     if ss in seen:return
     seen.update(tuple(ss[i] for i in row) for row in sm)
     cols=list(ends)+sum(([e]*(n-c) for e,n,c in zip(pairs,caps,vec)),[])
     yield ends,J,cols,[(0,1)],ss
    return
   i,j=pairs[k]
   for x in range(min(deg[i],deg[j],caps[k])+1):
    deg[i]-=x;deg[j]-=x
    if all(deg[t]<=sum(caps[u] for u in range(k+1,15) if t in pairs[u]) for t in I if deg[t]):yield from rec(k+1,vec+[x])
    deg[i]+=x;deg[j]+=x
  yield from rec(0,[])
def onegrids():
 ji={(0,1)}; st=[p for p in permutations(I) if set(p[:2])=={0,1}]
 def canon(cols,jo):
  C=tuple(tuple(sorted(c)) for c in cols)
  if len(cols)==3: return (C[0],)+tuple(sorted(C[1:]))
  return tuple(sorted([tuple(sorted(C[:2])),tuple(sorted(C[2:]))]))
 pats=[((TR[i],TR[j],TR[k],TR[h]),[(0,1),(2,3)]) for i,j in combinations(range(20),2) for k,h in combinations(range(20),2) if len({i,j,k,h})==4 and (i,j)<(k,h)]
 pats+= [((c,TR[i],TR[j]),[(0,1),(0,2)]) for c in combinations(I,4) for i,j in combinations(range(20),2)]
 u=set()
 for big,edges in pats:
  z=canon(big,edges)
  if z in u:continue
  im=[canon([tuple(p[i] for i in col) for col in big],edges) for p in st]
  u.update(im);sym=[p for p,y in zip(st,im) if y==z];sm=[[pairs.index(tuple(sorted((ps[i],ps[j])))) for i,j in pairs] for ps in sym]
  # necessary local common-neighbor bounds for big O pairs, counting only I and big O.
  adj={tuple(sorted(e)) for e in edges}
  if any(len(set(big[i])&set(big[j]))+sum(tuple(sorted((i,k))) in adj and tuple(sorted((j,k))) in adj for k in range(len(big)))>2-((i,j) in adj) for i,j in combinations(range(len(big)),2)):continue
  deg=[4-2*(p<2)-sum(sum(i in e for e in edges) for i,col in enumerate(big) if p in col) for p in I]
  caps=[2-int((i,j)==(0,1))-sum(i in E and j in E for E in big) for i,j in pairs]
  if min(caps+deg)<0:continue
  seen=set()
  def rec(k,vec):
   if k==15:
    if not any(deg):
     ss=tuple(vec)
     if ss in seen:return
     seen.update(tuple(ss[i] for i in row) for row in sm)
     cols=list(big)+sum(([e]*(n-c) for e,n,c in zip(pairs,caps,vec)),[])
     assert len(cols)==17
     yield big,ji,cols,edges,ss
    return
   i,j=pairs[k]
   for x in range(min(deg[i],deg[j],caps[k])+1):
    deg[i]-=x;deg[j]-=x
    if all(deg[t]<=sum(caps[u] for u in range(k+1,15) if t in pairs[u]) for t in I if deg[t]):yield from rec(k+1,vec+[x])
    deg[i]+=x;deg[j]+=x
  yield from rec(0,[])

def invio(cols,ji,jo):
 n=23
 A=[[1+27*(i==j) for j in range(n)]+[int(i==j) for j in range(n)] for i in range(n)]
 for i,j in list(ji)+[(i,j+6) for j,c in enumerate(cols) for i in c]+[(i+6,j+6) for i,j in jo]:
  A[i][j]-=9;A[j][i]-=9
 v=1
 for k in range(n):
  w=A[k][k];assert w>0
  for i in range(n):
   if i==k:continue
   t=A[i][k]
   for j in range(n+n):
    if j!=k:
     num=w*A[i][j]-t*A[k][j]
     assert num%v==0;A[i][j]=num//v
   A[i][k]=0
  v=w
 return v,[r[n:] for r in A]
from itertools import product
from math import isqrt
def comps(v):
 _,ji,C,jo,cc=v
 D,S=invio(C,ji,jo)
 ids=[tuple(P) for P in TR if not(ji and {0,1}<=set(P))]
 for i,c in enumerate(C):
  if len(c)!=2:continue
  p=tuple(a for a in I if a not in c)
  if not(ji and {0,1}<=set(p)):ids.append(p+(6+i,))
 es=[[2*(i in p)-int(i<6) for i in range(23)] for p in ids]
 out=[[sum(u*s for u,s in zip(e,col)) for col in zip(*S)] for e in es]
 K=[[9*sum(u*s for u,s in zip(e,col)) for e in es] for col in out]
 cap=[]
 for i,p in enumerate(ids):
  den=K[i][i]-D;assert den>0
  m=(8*D)//den
  cap.append(min(m,2) if len(p)==5 else m)
 low4={}
 for h,H in enumerate(ids):
  if len(H)==3 or not cap[h]:continue
  opp=set(I)-set(H);F=[i for i,P in enumerate(ids) if len(P)==3 and opp<=set(P) and cap[i]]
  best=0
  for w in product(*(range(min(7,cap[i])+1) for i in F)):
   m=sum(w)
   if m<=best or m>7:continue
   V=D*(m*m+8*m)-sum(x*y*K[i][j] for i,x in zip(F,w) for j,y in zip(F,w))
   Z=3*m*D+sum(x*K[h][i] for i,x in zip(F,w))
   if V>=0 and Z*Z<=(9*D-K[h][h])*V:best=m
  low4[h]=best
 return D,ids,cap,K,low4
def check(v,data,z):
 D,ids,cap,K,low4=data;L=13-z;U=48-z;f=[i for i,m in enumerate(cap) if m and (len(ids[i])==3 or low4.get(i,-1)>=L)]
 if sum(cap[i] for i in f)<U:return False,0
 vs=[set(p) for p in ids];c=dict(zip(pairs,v[-1]))
 lo=[(i,m) for i in f for m in range(1,cap[i]+1)]
 ez=max(e for e in range(z*U+1) if 49*(2*e-z*U)**2<=(3*z*z+14*z)*(7*U*U-308*U+28*e))
 link=[0]*len(lo);prices={};edges={};ds=[D*(m*m+8*m)-m*m*K[i][i] for i,m in lo]
 for a,(i,m) in enumerate(lo):
  for b,(j,n) in enumerate(lo[:a]):
   if i==j:continue
   p,q=vs[i],vs[j];r=len(p&q);l=0;u=m*n
   if r>=2:u=0
   if len(p)==len(q)==3:
    if r==0:l=m*n-min(m,n)
    if r==1:
     x,=set(I)-(p|q);y,=p&q
     if c[tuple(sorted((x,y)))]:u=0
     u=min(u,2*min(m,n))
   num=m*n*(D-K[i][j]);di=D*(m*m+8*m)-m*m*K[i][i];dj=D*(n*n+8*n)-n*n*K[j][j]
   assert min(di,dj)>=0
   h=isqrt(di*dj)
   l=max(l,-((h-num)//(4*D)));u=min(u,(num+h)//(4*D))
   if l<=u:
    link[a]|=1<<b;link[b]|=1<<a;prices[a,b]=prices[b,a]=u;edges[a,b]=edges[b,a]=(l,u,num)
 typ={i:sum(1<<a for a,(j,n) in enumerate(lo) if j==i) for i in f}
 def vals(bb):
  while bb:
   t=bb&-bb;yield t.bit_length()-1;bb-=t
 fixed=[sum(1<<b for b in vals(link[a]) if edges[a,b][0]==edges[a,b][1]) for a in range(len(lo))]
 from functools import lru_cache
 @lru_cache(None)
 def psd(cl):
  blk=list(vals(cl));n=len(blk)
  if n<4:return True
  M=[[ds[a] if a==b else edges[a,b][2]-4*D*edges[a,b][0] for b in blk] for a in blk]
  g=1
  for k in range(n):
   w=M[k][k]
   if w<0:return False
   if w==0:
    if any(M[k][j] for j in range(k+1,n)):return False
    continue
   for i in range(k+1,n):
    for j in range(i,n):
     u=w*M[i][j]-M[i][k]*M[k][j];assert u%g==0;t=u//g;M[i][j]=M[j][i]=t
   g=w
  return True
 def goodcl(bb):
  def bron(R,P,X):
   if not P and not X:return psd(R)
   pivot=max(vals(P|X),key=lambda y:(P&fixed[y]).bit_count())
   for a in vals(P&~fixed[pivot]):
    b=1<<a
    if not bron(R|b,P&fixed[a],X&fixed[a]):return False
    P-=b;X|=b
   return True
  return bron(0,bb,0)
 nodes=0
 from functools import lru_cache
 @lru_cache(None)
 def tri(a,b,c):
  da,db,dc=ds[a],ds[b],ds[c]
  p,q,ab=edges[a,b];r,s,ac=edges[a,c];u,v,bc=edges[b,c]
  if da==0:return True
  for i in range(p,q+1):
   x=ab-4*D*i
   for j in range(r,s+1):
    y=ac-4*D*j
    # choose optimal integer z-edge
    w=(bc*da-x*y)//(4*D*da)
    for h in (max(u,min(v,w)),max(u,min(v,w+1))):
     z=bc-4*D*h
     if da*db*dc+2*x*y*z>=da*z*z+db*y*y+dc*x*x:return True
  return False
 @lru_cache(None)
 def tl(a,b):
  return sum(1<<c for c in vals(link[a]&link[b]) if tri(*sorted((a,b,c))))
 clbins=[sum(1<<a for a,(i,m) in enumerate(lo) if len(ids[i])==5)]+[sum(1<<a for a,(i,m) in enumerate(lo) if set(p)<=set(ids[i])) for p in pairs]
 def rec(bb,N,sel):
  nonlocal nodes
  nodes+=1
  if N==U:
   us=[sum(prices[a,b] for b in sel if b!=a) for a in sel]
   us=[min(x,7*lo[a][1]) if len(ids[lo[a][0]])==5 else x for a,x in zip(sel,us)]
   return all(x>=L*lo[a][1] for a,x in zip(sel,us)) and sum(us)+ez>=13*U and goodcl(sum(1<<a for a in sel))
  if N>U:return False
  gs=[(bb&m,i) for i,m in typ.items() if bb&m]
  if N+sum(lo[g.bit_length()-1][1] for g,i in gs)<U:return False
  g,i=max(gs,key=lambda t:(5*lo[t[0].bit_length()-1][1]+2)*(bb&~link[t[0].bit_length()-1]).bit_count())
  rest=bb&~g
  for a in reversed(list(vals(g))):
   cf=sum(1<<b for b in sel)|(1<<a)
   if any((g>>a&1) and (g&cf).bit_count()>=4 and not psd(g&cf) for g in clbins):continue
   nxt=rest&link[a]
   for b in sel:nxt &= tl(min(a,b),max(a,b))
   if rec(nxt,N+lo[a][1],sel+[a]):return True
  return rec(rest,N,sel)
 ans=rec((1<<len(lo))-1,0,[])
 return ans,nodes
if __name__=='__main__':
 import sys
 zs=tuple(map(int,sys.argv[1:])) or (9,10,11,12)
 assert all(9<=z<=12 for z in zs)
 for gen,expect in ((iogrids,62),(onegrids,184)):
  c=Counter();n=Counter();tot=0
  for v in gen():
   data=comps(v);tot+=1
   for z in zs:
    yes,nn=check(v,data,z);n[z]+=nn;c[z]+=yes
  print(gen.__name__,tot,'surviving',dict(c),'nodes',dict(n),flush=True)
  assert tot==expect and not any(c.values())
