"""Rebuild two fixed pentagon prefixes and all local rank-38 candidates.
Python 3.10+, NumPy, SciPy. No input files; all filtering is exact.
CH is the labelled 39-vertex input encoded as little-endian adjacency rows.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from functools import reduce
from collections import Counter
def lcm(a,b):return a*b//gcd(a,b)
def bits(w):
 while w:
  b=w&-w;yield b.bit_length()-1;w-=b
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def intmat(adj,scale,diag,unit):
 return [[diag*(i==j)+scale*(adj[i]>>j&1)+unit for j in range(len(adj))] for i in range(len(adj))]
def inv(A):
 n=len(A);t=[[F(v) for v in row]+[F(j==i) for j in range(n)] for i,row in enumerate(A)]
 for i in range(n):
  j=next(j for j in range(i,n) if t[j][i]);t[j],t[i]=t[i],t[j]
  h=t[i][i];t[i]=[a/h for a in t[i]]; r=t[i]
  for j in range(n):
   if j!=i and t[j][i]:
    v=t[j][i];t[j]=[x-v*y for x,y in zip(t[j],r)]
 den=reduce(lcm,(a.denominator for r in t for a in r[n:]),1)
 return den,[[int(a*den) for a in r[n:]] for r in t]
def posdef(A):
 A=[r.copy() for r in A];p=1
 for i in range(len(A)):
  z=A[i][i]
  if z<=0:return False
  for j in range(i+1,len(A)):
   for k in range(j,len(A)):
    a=z*A[j][k]-A[j][i]*A[i][k];assert a%p==0
    A[j][k]=A[k][j]=a//p
  p=z
 return True
def p7(A):
 t=[[x%7 for x in r] for r in A];p=[];d=1;n=len(A)
 for j in range(len(t[0])):
  k=len(p);rs=[i for i in range(k,n) if t[i][j]]
  if not rs:continue
  i=rs[0];t[i],t[k]=t[k],t[i];d=d*(1 if i==k else -1)*t[k][j]%7
  z=pow(t[k][j],-1,7);t[k]=[a*z%7 for a in t[k]]
  for i in range(n):
   if i!=k and t[i][j]:z=t[i][j];t[i]=[(a-z*b)%7 for a,b in zip(t[i],t[k])]
  p.append(j)
  if len(p)==n:break
 return p,d,t
def submatrix(A,p):return [[A[i][j] for j in p] for i in p]
def gramrank(A):
 p,_,_=p7(A);_,disc,_=p7(submatrix(A,p));return len(p),disc
def form(A):
 # Removing the three closed centers works over the rationals, not
 # necessarily mod seven. Verify all three are in the span explicitly.
 n=len(A);p=list(range(3,n));sub=submatrix(A,p);assert posdef(sub)
 den,J=inv(sub)
 def proj(u):
  up=[u[i] for i in p];r=[dot(row,up) for row in J]
  if any(dot([A[i][j] for j in p],r)!=den*u[i] for i in range(3)):return None
  return up,r
 for i in range(n):assert proj(A[i]) is not None
 return den,proj
def dots(v,n):return [(v>>i)&1 for i in range(n)]
def budgets(adj):
 n=len(adj)
 return [[(14 if i==j else 2)-(adj[i]>>j&1)-(adj[i]&adj[j]).bit_count() for j in range(n)] for i in range(n)]
def eligible(adj):
 n=len(adj);return all(not(adj[i]>>i&1) and all((adj[i]>>j&1)==(adj[j]>>i&1) for j in range(i)) for i in range(n)) and min(min(r) for r in budgets(adj))>=0
def augment(adj,vs,es):
 n=len(adj);t=adj.copy()+list(vs)
 for j,v in enumerate(vs):
  for i in bits(v):t[i]|=1<<(n+j)
 for (i,j),e in zip(combinations(range(len(vs)),2),es):
  if e:t[n+i]|=1<<(n+j);t[n+j]|=1<<(n+i)
 return t

CH={1:[8356338,2139098661,547608343114,21652,26889,4099,2147516421,17188323337,71940702225,262150,8421386,68736253970,65580,4304404500,275972620312,8589935681,137455734913,309305016321,17180000769,38689308673,275012657153,73287073793,146567872513,9346,34359822338,8657567746,17213554690,137708437506,2283798530,5372903426,275414794498,268435780,539500548,17217650692,8657305732,68736909316,34361837828,275016384516,138513891332],2:[8356338,2139098661,547608343114,21652,26889,8195,2147516421,2684420105,172872433681,2097158,8421386,68736253970,18087948,4294967348,274907267096,68719477825,154635600001,43084152833,275146477569,279241031681,17188786177,8594129409,73050112001,274878972930,88066,2218786818,8624013314,137707520002,17314349058,35433480322,4831838466,33554628,1078468612,17249206276,8859484164,69256478980,34363967492,275012190468,137448144900]}

import numpy as np,sys,time
from functools import lru_cache
from scipy.sparse import csr_matrix
@lru_cache(None)
def panels(degs):
 parts=[list(combinations(range(8*i,8*i+8),d)) for i,d in enumerate(degs)]
 return np.array([[(m>>i)&1 for i in range(24)] for tup in product(*parts)
   for m in [sum(1<<i for ss in tup for i in ss)]],dtype=np.int8)
def bmask(v):return int.from_bytes(np.packbits(v,bitorder='little').tobytes(),'little')
def matrix(adj):return np.array([dots(row,len(adj)) for row in adj],dtype=np.int64)
def build(k):
 adj=CH[k];H=matrix(adj);n=39;I=np.eye(n,dtype=np.int64);K=12*I+2-H-H@H
 assert eligible(adj) and all(int(H[i].sum())==14 for i in range(3))
 assert np.array_equal(H[:3,15:],np.kron(np.eye(3,dtype=int),np.ones((1,8),int)))
 old=[m%32768 for m in adj[:15]];pairs=list(combinations(range(5),2))
 for i in range(5):assert old[i]==sum(1<<j for j in range(5) if (i-j)%5 in (1,4))+sum(1<<(5+j) for j,q in enumerate(pairs) if i in q)
 assert [(i,j) for i,j in combinations(range(5,15),2) if old[i]>>j&1]==([(5,12)] if k==1 else [(5,13)])
 checks=[];p0=list(range(3,n))
 for shift,diag,unit in ((-9,27,1),(11,44,-2)):
  t=intmat(adj,shift,diag,unit);pt=submatrix(t,p0);assert posdef(pt);dd,j=inv(pt);j=np.array(j,dtype=object);t=np.array(t,dtype=object)
  assert ((t[:,p0]@j)@t[np.ix_(p0,range(3))]==dd*t[:,:3]).all()
  checks.append((shift,diag,unit,t,j,dd))
 bad=np.triu(K<=0,1).astype(np.int64);vs=[]
 for h in (3,4):
  rows=[]
  for q in range(1024):
   key=(1<<h)|(q<<5)
   if not eligible(augment(old,[key],[])):continue
   c=np.array(dots(key,15),np.int64);dg=tuple(map(int,2-c[:3]-H[:3,:15]@c));assert min(dg)>=0 and max(dg)<=2
   z=panels(dg);v=np.c_[np.tile(c,(len(z),1)),z]
   v=v[((v@(I+H)<=2).all(1))&(((v@bad)*v).sum(1)==0)]
   for s,d,u,t,j,dd in checks:
    if not len(v):break
    w=(u+s*v).astype(object);coef=w[:,p0]@j
    valid=(coef@t[np.ix_(p0,range(3))]==dd*w[:,:3]).all(1)
    v=v[valid&((coef*w[:,p0]).sum(1)<=(d+u)*dd)]
   rows.extend(map(bmask,v))
  assert len(rows)==len(set(rows));vs+=sorted(rows);print("bank",k,h,len(rows),flush=True)
 G=intmat(adj,-1,3,4);p,_,_=p7(G);J0=submatrix(G,p);rank,disc=gramrank(G);assert rank==36 and disc in (1,2,4)
 _,_,aug=p7([r+[int(i==j) for j in range(36)] for i,r in enumerate(J0)]);j7=np.array([r[36:] for r in aug],dtype=np.int64)
 assert np.array_equal(np.array(J0)@j7%7,np.eye(36,dtype=int))
 vsbits=np.array([dots(x,n) for x in vs],dtype=np.int64)
 U=4-vsbits[:,p];coef=(U@j7)%7
 assert not np.any((coef@np.array(G)[p]-(4-vsbits))%7)
 norm=(-np.sum(coef*U,axis=1))%7
 origin=[];points=[]
 for row,nm in enumerate(norm):
  for a,b in product(range(7),repeat=2):
   if (a*a+b*b)%7==nm:origin.append(row);points.append((a,b))
 return vs,p,j7,1,origin,points

def search(k):
 t0=time.monotonic();vs,p,j7,eps,origin,points=build(k)
 orig=np.array(origin,dtype=int);pts=np.array(points,dtype=np.int16);nn=len(orig);n=39;H=np.array([[(m>>j)&1 for j in range(39)] for m in CH[k]],dtype=np.int16)
 v=np.array([[(m>>j)&1 for j in range(n)] for m in vs],dtype=np.int16);U=(4-v[:,p])%7;Q0=((U@np.array(j7,dtype=np.int16))%7@U.T)%7
 K=12*np.eye(n,dtype=np.int16)+2-H-H@H;cn=v@v.T;incs=(v@(H+np.eye(n,dtype=np.int16))>=2).astype(np.int16);inter=(incs@v.T)>0
 a,b=np.where(np.triu(K==1,1));T=csr_matrix(v[:,a]*v[:,b]);tab=(T@T.T).toarray()>0
 gs=[];ed=[];g=np.array([3 if m>>3&1 else 4 for m in vs],int);G=[bmask(g[orig]==h) for h in (3,4)]
 for st in range(0,nn,32):
  ix=orig[st:st+32,None];t=pts[st:st+32]
  e=(4-Q0[ix,orig]-t[:,:1]*pts[:,0]-eps*t[:,1:2]*pts[:,1])%7;ok=(e<=1)&(cn[ix,orig]+e<=2)&(~tab[ix,orig])&((e==0)|~(inter[ix,orig]|inter.T[ix,orig]))
  gs.extend(map(bmask,ok));ed.extend(map(bmask,ok&(e==1)))
 limit=(1<<nn)-1;static=[];names=[]
 for h in [3,4]:
  for j in range(n):
   if K[h,j]>0:
    m=bmask(v[orig,j].astype(bool)&(g[orig]==h));static.append((m,int(K[h,j])));names.append((h,j))
 need=(2-(v@H)[:,[3,4]]-v[:,[3,4]]) # unfixed neighbors at each completed center
 assert np.all((need>=0)&(need<=1))
 # One representative of each O(2,7) orbit of the norm vectors for this SAME old word.
 # In the two BB/BD cases eps=1 is anisotropic; any nonzero norm has one orbit.
 assert eps in (1,3)
 firsts=0;seen_go=set()
 for t,(o,xy) in enumerate(zip(origin,points)):
  key=(o,any(xy))
  if key not in seen_go:firsts|=1<<t;seen_go.add(key)
 hits=Counter();cnode=Counter();cut=0;sol=[];posctl={}
 def control(sel):
  # This additional check does NOT prune the census. A conservative exact positive
  # test insists the 36+len(sel) submatrices (remove the closed centres) are PD.
  words=[vs[orig[i]] for i in sel];ee=[bool(ed[i]>>j&1) for i,j in combinations(sel,2)]
  A=augment(CH[k],words,ee)
  if not eligible(A):return False
  for s,d,u in ((-9,27,1),(11,44,-2)):
   form0=intmat(A,s,d,u);fixed=list(range(3,len(A)))
   if not posdef(submatrix(form0,fixed)):return False
   for i in range(3):
    eq= -4 if s==-9 else 3
    assert all(sum(form0[z][j] for z in bits(A[i]))==eq*form0[i][j] for j in range(len(A)))
  r,disc=gramrank(intmat(A,-1,3,4));assert r<=38
  print('POS',k,'depth',len(sel),'old_rows',words,'residual',[points[i] for i in sel],'edges',ee,'mod7_rank',r,flush=True)
  return True
 def dfs(av,stats,extra,sel,used,dep):
  nonlocal cut
  cnode[dep]+=1
  if dep in (2,3) and dep not in posctl and cnode[dep]<=100 and control(sel):posctl[dep]=1
  if len(sol)>0:
   cut=1;return
  if dep==16:
   sol.append(sel.copy());return
  best=None;mb=nn+1;rem=-1
  for j,(mask,r) in enumerate(stats+extra):
   if not r:continue
   opts=av&mask;nr=opts.bit_count()
   if nr<r:return
   if nr<mb:mb=nr;best=opts;rem=r
  if best is None:raise RuntimeError
  if not dep:
   opts=list(bits(best&firsts));hits['first_options']=len(opts);
  else:opts=bits(best)
  fore=av
  for x in opts:
   b=1<<x;na=fore&gs[x];old=orig[x];nst=[];ex=[]
   for ar,to in ((stats,nst),(extra,ex)):
    for mask,r in ar:
     if r and b&mask:
      r-=1
      if not r:na&=~mask
     to.append((mask,r))
   ok=True
   for h in range(2):
    m=ed[x]&G[h];d=int(need[old,h])-(used&m).bit_count()
    if d<0:ok=False;break
    if d:ex.append((m,d))
    else:na&=~m
   if ok:dfs(na,nst,ex,sel+[x],used|b,dep+1)
   if cut:return
   if dep and rem>1:fore&=~b
 cats=[(int(h),int(a),(ms&firsts).bit_count(),rr)for (h,a),(ms,rr) in zip(names,static)];print('START',k,'physical/lifts',len(vs),nn,'min',min(cats,key=lambda p:p[2]),'setup',round(time.monotonic()-t0,2),flush=True)
 dfs(limit,static,[],[],0,0);print('OUT',k,'root_options',hits,'nodes',dict(cnode),'cut',cut,'secs',round(time.monotonic()-t0,2),'SOL',[(vs[orig[x]],points[x]) for x in sol[0]] if sol else None,flush=True)

 assert not cut and not sol
 assert dict(cnode)==({0:1,1:79,2:5760,3:43816,4:5108} if k==1 else {0:1,1:88,2:8049,3:86330,4:25585})
 assert posctl
if __name__=='__main__':
 for k in (list(map(int,sys.argv[1:])) or [1,2]):search(k)
