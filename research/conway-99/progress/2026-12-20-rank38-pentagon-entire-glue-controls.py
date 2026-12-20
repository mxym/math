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

def psd_profile(t):
 # Fraction-free symmetric Schur elimination; a zero diagonal of a PSD
 # remainder forces a zero row. Every negative and such nonzero row is a NO.
 A=[r.copy() for r in t];piv=[];den=1;n=len(A)
 for i in range(n):
  h=A[i][i]
  if h<0:return None
  if h==0:
   if any(A[i][j] for j in range(i+1,n)):return None
   continue
  piv.append(i)
  for j in range(i+1,n):
   for l in range(j,n):
    z=h*A[j][l]-A[j][i]*A[i][l];assert z%den==0
    A[j][l]=A[l][j]=z//den
  den=h
 return piv
def prep(adj):
 n=39;H=matrix(adj);I=np.eye(n,dtype=np.int64);K=12*I+2-H-H@H
 assert eligible(adj)
 orders=[]
 for scale,diag,unit in ((-9,27,1),(11,44,-2)):
  ts=intmat(adj,scale,diag,unit);pr=psd_profile(ts)
  if pr is None:return None
  t=np.array(ts,dtype=object);dd,inv0=inv(submatrix(ts,pr));ir=np.array(inv0,dtype=object)
  op=[j for j in range(n) if j not in pr]
  assert ((t[:,pr]@ir)@t[np.ix_(pr,op)]==dd*t[:,op]).all()
  orders.append((scale,diag,unit,t,ir,dd,pr,op))
 bad=np.triu(K<=0,1).astype(np.int64);vs=[];old=[m%32768 for m in adj[:15]]
 for h in (3,4):
  rows=[]
  for key in keys0(tuple(old),h):
   c=np.array(dots(key,15),np.int64);dg=tuple(map(int,2-c[:3]-H[:3,:15]@c));assert min(dg)>=0
   z=panels(dg);v=np.c_[np.tile(c,(len(z),1)),z]
   v=v[((v@(I+H)<=2).all(1))&(((v@bad)*v).sum(1)==0)]
   for s,d,u,t,j,dd,pp,op in orders:
    if not len(v):break
    w=(u+s*v).astype(object);coef=w[:,pp]@j
    valid=(coef@t[np.ix_(pp,op)]==dd*w[:,op]).all(1)
    v=v[valid&((coef*w[:,pp]).sum(1)<=(d+u)*dd)]
   rows.extend(map(bmask,v))
  vs+=sorted(rows)
 G=intmat(adj,-1,3,4);allp=[i for i in range(n) if i not in [15,23,31]]
 qr=submatrix(G,allp);pr,_,_=p7(qr);p=[allp[i] for i in pr]
 verify,dsc=gramrank(G);r=len(p);assert r==verify
 a=submatrix(G,p);p0,dsc,_=p7(a);assert len(p0)==r and len(allp)==36
 zpos=[j for j in allp if j not in p]
 _,_,au=p7([w+[int(i==l) for l in range(r)] for i,w in enumerate(a)]);j7=np.array([w[r:] for w in au],dtype=np.int16)
 V=np.array([dots(v,n) for v in vs],dtype=np.int16);U=4-V[:,p];dlt=(4-V-U@j7%7@np.array(G,dtype=np.int16)[p])%7
 models=[];rex=[]
 for s,d,u,t,j,dd,pp,op in orders:
  w=(u+s*V).astype(object);c=w[:,pp]@j
  q=(d+u)*dd-(c*w[:,pp]).sum(1);assert (q>=0).all()
  aa=dd*u-u*c.sum(1);ab=aa+s*dd;bb=-s*c
  axisidx={v:i for i,v in enumerate(pp)}
  cols=[[axisidx[ix] for ix in bits(m) if ix in axisidx] for m in vs]
  rex.append((list(map(int,q)),list(map(int,aa)),list(map(int,ab)),bb.tolist(),cols))
  bw=max(max(abs(int(x)).bit_length() for x in a.flat) for a in (q,aa,ab,bb))
  sh=1<<max(0,bw-19)
  vals=np.zeros((len(vs),n),dtype=np.int64);vals[:,pp]=(bb//sh).astype(np.int64)
  models.append((((q+sh-1)//sh).astype(np.int64),(aa//sh).astype(np.int64),(ab//sh).astype(np.int64),vals,sh))
 return vs,V,p,j7,dsc,dlt,zpos,models,rex
@lru_cache(None)
def keys0(old0,h):
 old=list(old0);return [(q<<5)|(1<<h) for q in range(1024) if eligible(augment(old,[(q<<5)|(1<<h)],[]))]
def frames(r,disc):
 # Representative of each labelled totally-isotropic list, after quotienting
 # the three actual closed-star dependences. Isometry extension = Witt's lemma.
 t=38-r;s=36-r;D=np.ones(t,dtype=np.int16);D[-1]=1 if disc in (1,2,4) else 3
 V=np.array(list(product(range(7),repeat=t)),dtype=np.int16);norm=(V*V*D).sum(1)%7
 zero=np.zeros(t,dtype=np.int16)
 if not s:yield D,V,norm,[],'0';return
 u=next(y for y in V[norm==0] if y.any())
 if s==1:
  yield D,V,norm,[zero],'0';yield D,V,norm,[u],'1';return
 assert s==2
 yield D,V,norm,[zero,zero],'00'
 for i in range(7):yield D,V,norm,[u,i*u%7],'1'+str(i)
 yield D,V,norm,[zero,u],'01'
 for v in V[norm==0]:
  if int(v@(u*D))%7==0 and not any(np.array_equal(v,i*u%7) for i in range(7)):
   yield D,V,norm,[u,v],'12ind';break
def lifts(pp,frame):
 vs,V,p,j7,disc,delta,zz,models,rex=pp;D,vec,norm,Z,tag=frame
 U=(4-V[:,p]);Q=(U@j7)%7;nr=(-np.sum(Q*U,axis=1))%7
 ap=(vec@(np.array(Z,dtype=np.int16)*D).T)%7 if zz else np.zeros((len(vec),0),int)
 bins={};span={(0,)*len(D)}
 for z in Z:span={tuple((np.array(v)+i*z)%7) for v in span for i in range(7)}
 for j,nx in enumerate(norm):
  key=(int(nx),tuple(ap[j]));pt=tuple(map(int,vec[j]));bins.setdefault(key,[]).append((pt,pt if pt in span else None))
 # Recheck the three omitted old contacts from the true closed stars, even
 # in singular old-span sectors. No row is removed using an extra dependence.
 orig=[];pts=[];fr=0
 for i in range(len(vs)):
  row=(int(nr[i]),tuple(delta[i,zz]));seen=set()
  for pt,orb in bins.get(row,[]):
   if orb not in seen:fr|=1<<len(orig);seen.add(orb)
   orig.append(i);pts.append(pt)
 return orig,pts,fr
def searchframe(adj,pp,frame,cap):
 vs,V,p,j7,disc,dlt,zz,models,rex=pp;D,vec,norm,Z,tag=frame;origin,points,firsts=lifts(pp,frame);t0=time.monotonic()
 if not origin:return 0,0,[]
 orig=np.array(origin,dtype=int);pts=np.array(points,dtype=np.int16);nn=len(orig);n=39;H=np.array([[(m>>j)&1 for j in range(39)] for m in adj],dtype=np.int16)
 v=np.array([dots(m,n) for m in vs],dtype=np.int16);U=(4-v[:,p])%7;Y=((U@np.array(j7,dtype=np.int16))%7)
 K=12*np.eye(n,dtype=np.int16)+2-H-H@H;incs=(v@(H+np.eye(n,dtype=np.int16))>=2)
 g=np.array([3 if m>>3&1 else 4 for m in vs],int);G=[bmask(g[orig]==h) for h in (3,4)]
 full=(1<<nn)-1;cs=[bmask(v[orig,j]) for j in range(n)];ss=[bmask(incs[orig,j]) for j in range(n)]
 pair={(i,j):cs[i]&cs[j] for i,j in combinations(range(n),2)}
 masks0={};gs={};ed={}
 diff={}
 def ensure(x):
  if x in gs:return
  i=orig[x]
  if i not in masks0:
   hits=list(bits(vs[i]));bad0=0;bad1=0
   for a,b in combinations(hits,2):
    tp=pair[a,b];bad1|=tp
    if K[a,b]==1:bad0|=tp
   for a,b,c in combinations(hits,3):bad0|=pair[a,b]&cs[c]
   for a in np.where(incs[i])[0]:bad1|=cs[a]
   for a in hits:bad1|=ss[a]
   mk0=full^bad0;mk1=mk0&(full^bad1)
   rowwt=v.sum(1,dtype=np.int64)
   for qh,alpha0,alpha1,coeff,sh in models:
    base=v@coeff[i]
    for e,alpha in ((0,alpha0),(1,alpha1)):
     lo=base+alpha[i];hi=lo+np.where(sh==1,0,rowwt+1)
     dist=np.maximum(0,np.maximum(lo,-hi));assert np.max(dist)<(1<<29) and np.max(qh)<(1<<29)
     yes=bmask((dist*dist <= qh[i]*qh)[orig])
     if e==0:mk0&=yes
     else:mk1&=yes
   qrow=(4-Y@U[i])%7; masks0[i]=(mk0,mk1,qrow[orig].astype(np.int8))
  m0,m1,rr=masks0[i];pt=points[x];
  if pt not in diff:diff[pt]=(-pts@(np.array(pt,dtype=np.int16)*D))%7
  val=(rr+diff[pt])%7
  xxh=g[orig[x]]-3
  legal=(need[i,g[orig]-3]>0)&(need[orig,xxh]>0)
  ed[x]=m1&bmask((val==1)&legal);gs[x]=ed[x]|(m0&bmask(val==0))
 limit=(1<<nn)-1;static=[];names=[]
 for g0,j in [(3,2),(4,0)]:
  ps=[s for s in range(n) if H[j,s] and s!=g0 and K[g0,s]>0];assert len(ps)==8 and all(K[g0,s]==1 for s in ps)
  side=v[g==g0];assert len(side)==0 or np.all(side[:,ps].sum(1)==1)
 for h in [3,4]:
  for j in range(n):
   if K[h,j]>0:
    m=bmask(v[orig,j].astype(bool)&(g[orig]==h));static.append((m,int(K[h,j])));names.append((h,j))
 need=(2-(v@H)[:,[3,4]]-v[:,[3,4]]) # unfixed neighbors at each completed center
 assert np.all((need>=0)&(need<=1))
 hits=Counter();cnode=Counter();cut=0;sol=[];nt=0
 # An isometry can be taken to fix all labelled old residuals and all chosen
 # residual vectors pointwise. Classify by new sites in their span (fixed)
 # versus equal inner products to their span on a site outside it (Witt).
 C7=list(product(range(7),repeat=len(D)));spcache={};coord={v:i for i,v in enumerate(C7)};pi=[coord[v] for v in points]
 def joinbasis(B,v):
  x=list(v)
  for row in B:
   j=next(i for i,o in enumerate(row) if o)
   if x[j]:q=x[j];x=[(a-q*b)%7 for a,b in zip(x,row)]
  if not any(x):return B
  j=next(i for i,o in enumerate(x) if o);f=pow(int(x[j]),-1,7);x=tuple(int(a*f)%7 for a in x);rows=[]
  for row in B:
   f=row[j];rows.append(tuple((a-f*b)%7 for a,b in zip(row,x)))
  rows.append(x)
  return tuple(sorted(rows,key=lambda row:next(i for i,o in enumerate(row) if o)))
 def orbtable(B):
  if B not in spcache:
   span={(0,)*len(D)}
   for u in B:span={tuple((a+i*b)%7 for a,b in zip(x,u)) for x in span for i in range(7)}
   seen={};tags=[]
   for j,pt in enumerate(C7):
    if pt in span:t=('v',j)
    else:t=('o',tuple(sum(int(d)*a*b for d,a,b in zip(D,pt,u))%7 for u in B))
    if t not in seen:seen[t]=len(seen)
    tags.append(seen[t])
   spcache[B]=tags
  return spcache[B]
 oldB=()
 for z in Z:oldB=joinbasis(oldB,tuple(map(int,z)))

 @lru_cache(250000)
 def exactcov(w,i,j,edge):
  qq,a,b,B,idx=rex[w]
  return (b[i] if edge else a[i])+sum(B[i][t] for t in idx[j])
 def psd_extend(old,x,sel,lf):
  fac=[];edge=ed[x]
  for w,fs in enumerate(lf):
   ar=[exactcov(w,old,int(orig[y]),int(bool((edge>>y)&1))) for y in sel]
   dd=1;q=rex[w][0][old];nl=[]
   for j,(piv,cross) in enumerate(fs):
    t=ar[j];nl.append(t)
    if piv==0:
     if t:return
     continue
    q=(piv*q-t*t)//dd
    if q<0:return
    for k in range(j+1,len(fs)):ar[k]=(piv*ar[k]-t*fs[k][1][j])//dd
    dd=piv
   fac.append(fs+[(q,nl)])
  return fac

 baseold=v@(H+np.eye(n,dtype=np.int16))
 one0=[bmask(r>=1) for r in baseold];two0=[bmask(r>=2) for r in baseold]
 def geometry(sel,x,na,opts,prices):
  # Every remaining old-old, old-new and new-new two-step budget in the
  # current induced subgraph is maintained. Saturated pairs cannot receive
  # a future common neighbor. All other tests may still relax the graph.
  i=int(orig[x]);vx=vs[i];ca=[j for j,y in enumerate(sel) if (ed[x]>>y)&1];B=prices.copy()
  for s,t in combinations(ca,2):
   q=B[s,t]-1
   if q<0:return
   B[s,t]=q
   if not q:na&=~(ed[sel[s]]&ed[sel[t]])
  p=len(sel);one=one0[i];two=two0[i];O=opts.copy()
  ymask=sum(1<<sel[t] for t in ca)
  for s,y in enumerate(sel):
   j=int(orig[y]);vy=vs[j];ints=vx&vy
   if ints.bit_count()==2:
    u,w=bits(ints);na&=~pair[u,w]
   ey=int(s in ca)
   q=2-ey-ints.bit_count()-(ed[y]&ymask).bit_count()
   if q<0:return
   B[s,p]=q
   if not q:na&=~(ed[y]&ed[x])
   if not ey:continue
   oy,ty=O[s]
   if ty&vx or two&vy:return
   add=oy&vx&~ty
   for w in bits(add):na&=~(ed[y]&cs[w])
   O[s]=(oy|vx,ty|add)
   add=one&vy&~two
   for w in bits(add):na&=~(ed[x]&cs[w])
   two|=add;one|=vy
  return na,O+[(one,two)],B

 def dfs(av,stats,extra,sel,used,dep,B,lf,oldc,price):
  nonlocal cut,nt
  cnode[dep]+=1
  nt+=1
  if cap and nt>=cap:cut=1;return
  if len(sol)>0:
   cut=1;return
  if dep==16:
   sol.append(sel.copy());return
  # Other unselected stations must have enough compatible contributors for
  # every unsatisfied exact quota. Small-domain generalized arc consistency.
  # Chosen labels from the closed adjacent pivot supply eight singleton-demand
  # ports in each of E3,E4, but the revision also applies to the other quotas.
  prev=-1;qs=stats+extra
  while prev!=av:
   prev=av
   for mask,r in qs:
    if not r:continue
    ds=av&mask;m=ds.bit_count()
    if m<r:return
    if m>12:continue
    # bitset L[j] = those sites having at least j compatible contributors.
    LL=[limit]+[0]*r
    for z in bits(ds):
     ensure(z)
     for t in reversed(range(1,r+1)):LL[t]|=LL[t-1]&gs[z]
    av &= LL[r]|(ds&LL[r-1])
  best=None;mb=nn+1;rem=-1

  for j,(mask,r) in enumerate(stats+extra):
   if not r:continue
   opts=av&mask;nr=opts.bit_count()
   if nr<r:return
   if nr<mb:mb=nr;best=opts;rem=r
  if best is None:raise RuntimeError
  if len(B)<len(D):
   tags=orbtable(B);groups={}
   for x in bits(best):
    key=(int(orig[x]),tags[pi[x]])
    if key not in groups:groups[key]=[x,0]
    if rem>1:groups[key][1]|=1<<x
   opts=groups.values()
  else:opts=((x,1<<x if rem>1 else 0) for x in bits(best))
  fore=av
  for x,orbit in opts:
   ensure(x);b=1<<x;na=fore&gs[x];old=orig[x];nst=[];ex=[]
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
   if ok:
    res=geometry(sel,x,na,oldc,price)
    if res is not None:
     nf=psd_extend(int(old),x,sel,lf)
     if nf is not None:dfs(res[0],nst,ex,sel+[x],used|b,dep+1,joinbasis(B,points[x]) if len(B)<len(D) else B,nf,res[1],res[2])
   if cut:return
   if rem>1:fore&=~orbit
 dfs(limit,static,[],[],0,0,oldB,[[],[]],[],{});return cut,nt,[(vs[orig[x]],points[x]) for x in sol[0]] if sol else []
def completions(k,ix,iy):
 A=CH[k];n=len(A);x=15+ix*8;y=15+iy*8
 mx=255<<x;my=255<<y;xs=list(range(x,x+8));ys=list(range(y,y+8));ad=A.copy()
 for u in xs:ad[u]&=~my
 for v in ys:ad[v]&=~mx
 delta=lambda i,u: 2-((ad[u]>>i)&1)-(ad[i]&ad[u]).bit_count()
 dg=[delta(iy,u) for u in xs];eg=[delta(ix,v) for v in ys]
 assert sum(dg)==sum(eg);nc=Counter();good=[]
 def f(i):
  if i==8:
   nc["leaves"]+=1
   assert eligible(ad)
   good.append(ad.copy());return
  v=xs[i];t=dg[i]
  ys1=[j for j in range(8) if eg[j]>0 and valid_edge(ad,v,ys[j])]
  for ch in combinations(ys1,t):
   used=[]
   for j in ch:
    w=ys[j]
    if not valid_edge(ad,v,w):break
    ad[v]|=1<<w;ad[w]|=1<<v;eg[j]-=1;used.append(j)
   else:
    if all(z<=7-i for z in eg):f(i+1)
   for j in used:
    w=ys[j];ad[v]^=1<<w;ad[w]^=1<<v;eg[j]+=1
 def valid_edge(ad,a,b):
  if ad[a]>>b&1 or (ad[a]&ad[b]).bit_count()>1:return False
  for x,y in ((a,b),(b,a)):
   if any((ad[y]&ad[z]).bit_count()+((ad[y]>>z)&1)>=2 for z in bits(ad[x])):return False
  return True
 f(0);assert A in good
 print('LAYOUTS',k,(ix,iy),'degree',dg,eg,nc,flush=True)
 return good

def experiment(start=0,end=337,k=2,cap=400000):
 gl=completions(k,0,1);qt=Counter();tn=0
 for uid in range(start,min(end,len(gl))):
  a=gl[uid];t=time.monotonic();pp=prep(a)
  if pp is None:print('N',uid,'realfail',flush=True);continue
  g=[]
  for f in frames(len(pp[2]),pp[4]):
   cut,nt,sol=searchframe(a,pp,f,cap);tn+=nt;g.append((f[-1],cut,nt,len(sol)))
   if sol:break
  print('N',uid,'rank',len(pp[2]),'rows',len(pp[0]),'frameout',g,'time',round(time.monotonic()-t,2),flush=True)

gl=completions(2,0,1)
for uid in (146,3,0,165):
 adj=gl[uid];pp=prep(adj);v,V,p,j7,d,delta,zz,models,rex=pp;rank=len(p)
 print("case",uid,rank,d,len(zz),'basis',p,'zverts',zz,flush=True)
 for frame in frames(rank,d):
  D,vec,norm,Z,tag=frame;orig,pts,first=lifts(pp,frame)
  extras=[]
  if rank==36:
   for ok in (lambda i,p:not any(p),lambda i,p:any(p) and sum(z*z*d for z,d in zip(p,D))%7==0,lambda i,p:sum(z*z*d for z,d in zip(p,D))%7!=0):
    item=next(((i,xy) for i,xy in zip(orig,pts) if ok(i,xy)),None)
    if item:extras.append(item)
  else:
   znon=any(bool(a.any()) for a in Z)
   item=next(((i,xy) for i,xy in zip(orig,pts) if bool(np.any(delta[i,zz]))==znon and any(xy)),None)
   if item:extras.append(item)
  print('ctl',uid,tag,'n',len(orig),'Z',[z.tolist() for z in Z],
    [(v[i],xy,delta[i,zz].tolist(),gramrank(intmat(augment(adj,[v[i]],[]),-1,3,4))[0]) for i,xy in extras],flush=True)

