import numpy as np
from itertools import combinations, permutations, product
from functools import lru_cache
from collections import Counter,defaultdict
import sys,time
def pc(n): return n.bit_count()
def nodes(n,m): return [i for i in range(n) if m>>i&1]
def restore(d,cc,code):
 assert d==0
 G={(i,s):[4*i+2*(s<0)+b for b in range(2)] for i in range(3)for s in (1,-1)}
 a=[0]*12
 def setblock(mask,pairs):
  for j,(x,y) in enumerate(pairs):
   if mask>>j&1: a[x]|=1<<y; a[y]|=1<<x
 for i in range(3):setblock(cc[i],product(G[i,1],G[i,-1]))
 setblock(code,[p for s in (1,-1)for i,j in combinations(range(3),2)for p in product(G[i,s],G[j,s])])
 return a,None,G
def choices(A,G,i,s):
 inds=[G[i,-s],G[(i+1)%3,s],G[(i+2)%3,s]]
 X=sum(inds,[]); lists=[]
 for m in range(64):
  ys=[X[z] for z in nodes(6,m)];b=sum(1<<z for z in ys)
  h=[pc(m>>(2*j)&3)for j in range(3)]
  if min(h[0]+h[1],h[0]+h[2])<1 or max(h[0]+h[1],h[0]+h[2])>2:continue
  # a site's selected far-neighbors induce a matching (edges have exactly one cap)
  if any(pc(A[y]&b)>1 for y in ys):continue
  if any(pc(A[x]&A[y])+1>2-(A[x]>>y&1)for x,y in combinations(ys,2)):continue
  lists.append((m,b))
 def rec(start,rs,d,used,mismatch):
  if len(rs)==6:
   if d==[2]*6 and mismatch==(2,2):yield tuple(rs)
   return
  cnt=6-len(rs)
  for k in range(start,len(lists)):
   m,b=lists[k];vs=nodes(6,m)
   if any(d[z]>=2 for z in vs)or any(d[z]+cnt-1<2 for z in range(6)if z not in vs):continue
   if any(pc(b&old)>1 for old in rs):continue
   h=[pc(m>>(2*j)&3)for j in range(3)];mm=tuple(x+(h[0]+a==2) for x,a in zip(mismatch,h[1:]))
   if max(mm)>2:continue
   dd=[v+(j in vs)for j,v in enumerate(d)]
   yield from rec(k+(pc(m)>1),rs+[b],dd,used,mm)
 return list(rec(0,[],[0]*6,0,(0,0)))



def mv(m,p):return sum(1<<v for i,v in enumerate(p)if m>>i&1)
def witness_sets(cc,key):
 A,_,G=restore(0,cc,key);sorts=list(G)
 opts=[choices(A,G,i,s) for i,s in sorts]
 pairs=list(combinations(range(12),2))
 budget=[2-(A[x]>>y&1)-pc(A[x]&A[y]) for x,y in pairs]
 one=sum(1<<t for t,q in enumerate(budget)if q<2)
 def bm(i,s):return sum(1<<x for x in G[i,s])
 def lift(g,opt):
  i,s=sorts[g]; b=sum(1<<t for t,(x,y) in enumerate(pairs)if any((m>>x&m>>y)&1 for m in opt))
  cross=[]
  for j,t in sorts:
   Q=bm(i,-s)|bm(j,s)
   cross.append(tuple(m for m in opt if (pc(m&Q)==2)==(s!=t)) if i!=j else opt)
  return b,cross
 lifts=[[lift(g,opt) for opt in os]for g,os in enumerate(opts)]
 def compatible(g,n,h,r):
  i,s=sorts[g];j,t=sorts[h];b,c=lifts[g][n];d,e=lifts[h][r]
  if b&d&one:return False
  if i==j:return not(b&d)
  X=c[h];Y=e[g];assert len(X)==len(Y)==(2 if s!=t else 4)
  if s!=t:
   Q=bm(i,-s)|bm(j,s)
   return any(all(not(a&z) and (a|z)&Q==Q for a,z in zip(X,P)) for P in permutations(Y))
  miss=3-i-j;far=G[miss,s];good=[]
  for f in far:
   Z=[z for z in nodes(12,A[f]) if z//4!=miss]
   un=[z for z in Z if not any(A[z]>>q&1 for q in Z)]
   assert len(un)%2==0
   attach=sum(any((m>>f&m>>u)&1 for m in opts[g][n]+opts[h][r])for u in un)
   good.append({1+len(un)//2-attach+t for t in (0,1) if 2*t<=2-len(un)+attach})
  return any(all(pc(a&z)<=1 for a,z in zip(X,P)) and all(sum((a>>f&z>>f)&1 for a,z in zip(X,P))in ok for f,ok in zip(far,good))for P in permutations(Y))
 @lru_cache(None)
 def ok(g,n,h,r):return compatible(g,n,h,r)

 allsets=set()
 def dfs(dom,once,twice,sel):
  if not dom:allsets.add(tuple(sel[g]for g in range(6)));return
  g=min(dom,key=lambda j:len(dom[j]))
  for n in dom[g]:
   b=lifts[g][n][0]
   if b&twice:continue
   D={j:[r for r in dom[j]if ok(g,n,j,r)]for j in dom if j!=g}
   if all(D.values()):dfs(D,once|b,twice|(b&once),{**sel,g:n})
 dfs({g:[r for r,ss in enumerate(opt)if all(pc(m&bm(sorts[g][0],-sorts[g][1]))<=1 for m in ss)]for g,opt in enumerate(opts)},0,0,{})
 return A, opts, allsets


def orbit_data(A,opts):
 ids=[{tuple(sorted(ms)):i for i,ms in enumerate(os)}for os in opts];out=[]
 for pi in permutations(range(3)):
  for flip in (0,1):
   gg=[2*pi[g//2]+(g%2^flip)for g in range(6)]
   for bt in range(64):
    p=[2*gg[x//2]+(x%2^(bt>>(x//2)&1))for x in range(12)]
    if any(mv(A[x],p)!=A[p[x]]for x in range(12)):continue
    ix=[[ids[gg[g]][tuple(sorted(mv(v,p)for v in ss))]for ss in os]for g,os in enumerate(opts)]
    out.append((gg,ix))
 return out


def calc(k):
 A,opts,F=witness_sets((6,6,6),k);G=orbit_data(A,opts);rep=[]
 while F:
  o=next(iter(F));O=set()
  for gg,ix in G:
   z=[0]*6
   for i in range(6):z[gg[i]]=ix[i][o[i]]
   O.add(tuple(z))
  F-=O;rep.append(min(O))
 return A,opts,sorted(rep)

def strong(A,opts):
 def gaxis(g):return g//2
 def sign(g):return 1-2*(g%2)
 def mask(i,s):return 3<<(4*i+2*(s<0))
 @lru_cache(None)
 def cc(z):
  L=[2-(z>>f&1)-pc(A[f]&z)for f in range(12)]
  return sum(1<<f for f,l in enumerate(L) if l<=0),sum(1<<f for f,l in enumerate(L)if l<=1)
 @lru_cache(None)
 def pair(g,h,og,oh):
  i,j=g//2,h//2;s,t=sign(g),sign(h);U,V=opts[g][og],opts[h][oh]
  X=[v for v,m in enumerate(U)if i==j or (pc(m&(mask(i,-s)|mask(j,s)))==2)==(s!=t)]
  Y=[w for w,n in enumerate(V)if i==j or (pc(n&(mask(j,-t)|mask(i,t)))==2)==(s!=t)]
  assert len(X)==len(Y)
  allowed=[set(w for w in Y if pc(U[v]&V[w])<=int(i!=j and s==t)and not(cc(U[v])[0]&V[w] or cc(V[w])[0]&U[v]))for v in X]
  if not all(allowed):return None
  far=[];Good=[]
  if i!=j and s==t:
   miss=3-i-j;far=nodes(12,mask(miss,s))
   for f in far:
    cross=[w for w in nodes(12,A[f])if w//4!=miss]
    pend=[w for w in cross if not any(A[w]>>r&1 for r in cross)]
    att=sum(any(m>>f&m>>w&1 for m in U+V)for w in pend)
    Good.append({1+len(pend)//2-att+t0 for t0 in (0,1)if 2*t0<=2-len(pend)+att})
  R=[0]*12;hit=False
  for q in permutations(Y):
   if any(w not in al for w,al in zip(q,allowed)):continue
   if any(sum((U[v]>>f&V[w]>>f)&1 for v,w in zip(X,q))not in ok for f,ok in zip(far,Good)):continue
   hit=True
   for v,w in zip(X,q):R[v]|=1<<w;R[6+w]|=1<<v
  return R if hit else None
 def test(o):
  m=sum((list(opts[g][o[g]])for g in range(6)),[]);L=[[None]*3 for _ in m]
  for g,h in combinations(range(6),2):
   P=pair(g,h,o[g],o[h])
   if P is None:return 1
   for i in range(6):
    if P[i]:L[g*6+i][h//2]=[h*6+y for y in nodes(6,P[i])]
    if P[i+6]:L[h*6+i][g//2]=[g*6+y for y in nodes(6,P[i+6])]
  rows=[]
  for v in range(36):
   dom=[];n0,n1=cc(m[v])
   for tpl in product(*L[v]):
    x,y,z=(m[u]for u in tpl);xy=x&y;yz=y&z;zx=z&x
    if (x|y|z)&n0 or (xy|yz|zx)&n1 or xy&z or max(pc(xy),pc(yz),pc(zx))>1:continue
    dom.append(tpl)
   if not dom:return 2
   rows.append(dom)
  live=True
  while live:
   live=False;D=[[False]*36 for _ in m]
   for v,rr in enumerate(rows):
    for x,y,z in rr:D[v][x]=D[v][y]=D[v][z]=True
   for v in range(36):
    rr=rows[v];q=[r for r in rr if all(D[w][v]for w in r)]
    if not q:return 3
    if len(q)<len(rr):rows[v]=q;live=True
  # Slot bitsets let us test every compatible pair exactly. Counters and data
  # generated by stages 1..3 above are not used as prescribed answers.
  inc=[[0]*36 for _ in m]
  for v,rr in enumerate(rows):
   for j,tpl in enumerate(rr):
    for w in tpl:inc[v][w]|=1<<j
  allowed=[[(1<<len(rows[w]))-1 for w in range(36)]for v in range(36)]
  live=[(1<<len(rr))-1 for rr in rows]
  def filter_row(v,row,D):
   x,y,z=row
   for w,op in enumerate(D):
    if w==v:continue
    e=w in row;B=inc[w];others=op&B[v] if e else op&~B[v]
    if not others:return False
    cap=2-int(v//12==w//12)-pc(m[v]&m[w])-e
    if cap<0:return False
    a,b,c=B[x],B[y],B[z]
    forbidden=(a|b|c)if cap==0 else ((a&b)|(b&c)|(c&a))if cap==1 else (a&b&c)
    if not others&~forbidden:return False
   return True
  def build(v):
   for j,r in enumerate(rows[v]):
    if live[v]>>j&1 and filter_row(v,r,live):yield j
  changed=True
  while changed:
   changed=False
   for v in range(36):
    n=sum(1<<j for j in build(v))
    if not n:return 4
    if n!=live[v]:live[v]=n;changed=True
  return [[r for i,r in enumerate(rr)if live[v]>>i&1]for v,rr in enumerate(rows)]
 return test
def cuspFast(A,F,AA,dom,H,N,Z,trace,rows,groups,cap=550):
 from functools import lru_cache
 n=H+N;A=np.asarray(A,int);F=np.asarray(F,int);gg=np.asarray(groups,int)
 XX=np.zeros((H+6,n),int);XX[:H,:H]=np.eye(H,dtype=int);XX[H:,H:]=np.eye(6,dtype=int)[gg].T
 AX=np.zeros((H+6,n),int);AX[:H,:H]=A;AX[:H,H:]=F.T;AX[H:,:H]=XX[H:,H:]@F;AX[H:,H:]=rows.T
 if np.any(AX@XX.T != XX@AX.T):return False,Counter({'node':0,'asymmetric':1})
 AL=[];offset=[]
 for i,di in enumerate(dom):
  offset.append(len(AL))
  for d in di:AL.append(np.r_[F[i],[(d>>j)&1 for j in range(N)]])
 AL=np.array(AL,int);TBL={}
 for i,j in combinations(range(N),2):
  m=2-int(AA[i,j]);X0=dom[i];Y0=dom[j];k0=[0]*len(X0);k1=[0]*len(Y0)
  for x,a0 in enumerate(X0):
   xy=(a0>>j)&1
   for y,a1 in enumerate(Y0):
    if (a1>>i)&1!=xy or pc(a0&a1)+xy>m:continue
    k0[x]|=1<<y;k1[y]|=1<<x
  TBL[i,j]=k0;TBL[j,i]=k1

 # Two proposed normal endpoints must jointly pass the outside Gram budget after
 # projecting away the fixed named/class totals. Integer rounded coefficients define
 # actual test vectors, independently of floating-point quality.
 sm0=XX.sum(1);d0=14*sm0-AX.sum(1)
 G0=Z*(12*(XX@XX.T)+2*np.outer(sm0,sm0)-AX@XX.T-AX@AX.T)-np.outer(d0,d0)
 w,V0=np.linalg.eigh(G0);on=w>1e-6
 J=np.array([H+j for j in range(N)for h in dom[j]])
 d=14-AL.sum(1)
 C0=Z*(12*XX[:,J]+2*sm0[:,None]-AX[:,J]-AX@AL.T)-np.outer(d0,d)
 YY=(V0[:,on]@((V0[:,on].T@C0)/w[on,None])).T
 L=2048
 while L>1:
  Y=np.rint(L*YY).astype(np.int64)
  absY=max(sum(abs(int(a))for a in row) for row in Y)
  upper=int(max(1,abs(G0).max(),abs(C0).max(),Z*1000))*(absY+L)**2
  if upper<2**61:break
  L//=2
 else:raise ValueError('projection overflow')
 GY=Y@G0
 D=L*L*d*(Z-d)-2*L*np.einsum('ij,ij->i',Y,C0.T)+np.einsum('ij,ij->i',GY,Y)
 cntedge=0
 for i,j in combinations(range(N),2):
  U=slice(offset[i],offset[i]+len(dom[i]));T=slice(offset[j],offset[j]+len(dom[j]))
  GX=Z*(2-AL[U,H+j,None]-AL[U]@AL[T].T)-np.outer(d[U],d[T])
  M2=L*L*GX-L*(Y[U]@C0[:,T]+C0[:,U].T@Y[T].T)+GY[U]@Y[T].T
  ls=TBL[i,j];rs=TBL[j,i];di=D[U];dj=D[T]
  # Ordinary inequalities filter where strict integer checks are worthwhile.
  maybe=(M2.astype(float)**2>np.outer(di.astype(float),dj.astype(float))*(1+1e-12)) | (di[:,None]<0)|(dj[None,:]<0)
  for l,r in zip(*np.nonzero(maybe)):
   l=int(l);r=int(r)
   if ls[l]>>r&1 and (int(di[l])<0 or int(dj[r])<0 or int(M2[l,r])**2>int(di[l])*int(dj[r])):
    ls[l]^=1<<r;rs[r]^=1<<l;cntedge+=1
 if not all(any(v)for v in TBL.values()):return False,Counter({'node':0,'pair-root':1,'det-cuts':cntedge})
 sm=[]
 for i,j in combinations(range(N),2):
  if gg[i]!=gg[j] or not np.array_equal(F[i],F[j])or not np.array_equal(rows[i],rows[j]):continue
  sm.append((i,j))

 # Each pattern specifies the full matching on a physical signed chamber pair.
 # For same-sign cross pairs enforce the exact far-neighbour triangle budgets.
 pats=[]
 for UV,os in BLOCKS:
  entries=[]
  for row in os:
   obj=[sum(1<<l for l,b in enumerate(dom[x])if b>>y&1) for x,y in zip(UV,row)]
   if all(obj):entries.append(obj)
  if not entries:return False,Counter({'no-block':1})
  pats.append((UV,entries))
 def scan(D):
  return [(xy,[o for o in os if all(D[x]&q for x,q in zip(xy,o))]) for xy,os in pats]
 def ac(D,T):
  while T:
   i=T.pop();V=D[i]
   if not V:return False
   s=nodes(len(dom[i]),V)
   for j in range(N):
    if i==j:continue
    tb=TBL[i,j];x=D[j];w=0
    for h in s:
     w|=tb[h]
     if not x&~w:break
    else:
     a=x&w
     if not a:return False
     if x!=a:D[j]=a;T.add(j)

  new=set()
  for xy,os in scan(D):
   if not os:return False
   for w,x in enumerate(xy):
    b=0
    for pp in os:b|=pp[w]
    q=D[x]&b
    if q!=D[x]:
     D[x]=q;new.add(x)
     if not q:return False
  if new:return ac(D,new)
  return True
 cnt=Counter()
 def rankQ(B):
  q=(27*np.eye(len(B),dtype=int)-9*B+1)%7;r=0
  for j in range(len(q)):
   ix=np.flatnonzero(q[r:,j])
   if not len(ix):continue
   i=ix[0]+r;q[[i,r]]=q[[r,i]];z=q[r]*pow(int(q[r,j]),-1,7)%7
   q[r+1:]=(q[r+1:]-q[r+1:,j,None]*z)%7;r+=1
   if r>42:return False
  return True
 def filt(D):
  fixed=[i for i in range(N)if pc(D[i])==1];ids=[H+i for i in fixed];rs=[offset[i]+D[i].bit_length()-1 for i in fixed]
  X=np.vstack([XX,np.eye(n,dtype=int)[ids]]);M=np.vstack([AX,AL[rs]])
  if not np.array_equal(X@M.T,M@X.T):cnt['asymmetric']+=1;return None
  sm=X.sum(1);ds=14*sm-M.sum(1);G=Z*(12*(X@X.T)+2*np.outer(sm,sm)-M@X.T-M@M.T)-np.outer(ds,ds)
  w,V=np.linalg.eigh(G)
  if w[0]<-1e-6:
   y=np.rint(V[:,0]*8192).astype(int)
   if int(y.astype(object)@G@y.astype(object))<0:cnt['partialPSD']+=1;return None
  if len(fixed)==N:
   I=[*range(H),*range(H+6,H+6+N)];B=M[I]
   if not rankQ(B):cnt['rank']+=1;return None
   return set()
  S=[];J=[];la=[]
  for j in range(N):
   if pc(D[j])==1:continue
   for h in nodes(len(dom[j]),D[j]):S.append(offset[j]+h);J.append(H+j);la.append(h)
  B=AL[S];dd=14-B.sum(1);C=Z*(12*X[:,J]+2*sm[:,None]-M[:,J]-M@B.T)-np.outer(ds,dd)
  t=V.T@C;pos=w>1e-6;neg=~pos;coeff=t[pos]/w[pos,None];sc=(coeff*t[pos]).sum(0);nul=(t[neg]*t[neg]).sum(0)if np.any(neg)else np.zeros(len(S));di=dd*(Z-dd)
  bad=np.flatnonzero((sc>di+1e-5)|(nul>1e-5));fl=set()
  for k in bad:
   j=J[k]-H;h=la[k]
   c=-V[:,pos]@coeff[:,k]
   if nul[k]>1e-5:c-=V[:,neg]@t[neg,k]*(di[k]+2)/nul[k]
   y=np.rint(4096*c)
   if not np.all(np.isfinite(y))or max(abs(y))>1e10:continue
   y=y.astype(np.int64);lim=(sum(abs(int(q))for q in y)+4096)**2*int(max(np.max(np.abs(G)),max(abs(C[:,k])),di[k]))
   y1=y.astype(object)if lim>=2**63 else y
   q=int(y1@G@y1)+8192*int(y1@C[:,k])+4096**2*int(di[k])
   if q<0:
    cnt['domainPSD']+=1;fl.add(j);D[j]^=1<<h
    if not D[j]:cnt['empty-domain']+=1;return None

  # Conditional two-profile Gram support with up to three small pivot domains.
  # Gram of L*u_candidate-sum(Y_i*u_i) is physical for ANY integer choice Y.
  J0=np.array(J,dtype=int)-H;B0=AL[S];L0=256;YY=(V[:,pos]@coeff).T
  if not np.all(np.isfinite(YY)) or np.max(abs(YY))*L0>1e11:return fl
  while L0>=1:
   WY=np.rint(L0*YY).astype(np.int64)
   norm=int(abs(WY).sum(axis=1).max());lim=(norm+L0)**2*int(max(1,abs(G).max(),abs(C).max(),Z*1000))
   if lim<2**61:break
   L0//=2
  if L0==0:return fl
  WY2=WY@G
  diag=L0*L0*di-2*L0*np.einsum('ij,ij->i',WY,C.T)+np.einsum('ij,ij->i',WY2,WY)
  live=np.array([bool(D[j]>>h&1)for j,h in zip(J0,la)])
  pools=sorted((pc(D[j]),j)for j in set(J0)if pc(D[j])>1)
  for width,pivot in pools[:3]:
   ii=np.flatnonzero((J0==pivot)&live)
   if len(ii)==0:return None
   # Unidentified nonedges/edges with failed reciprocal pairs are excluded by TBL.
   hit=B0[ii,H+J0] if False else B0[ii][:,H+J0]
   VV=L0**2*(Z*(2-hit-B0[ii]@B0.T)-np.outer(dd[ii],dd))
   VV=VV-L0*(WY[ii]@C+C[:,ii].T@WY.T)+WY2[ii]@WY.T
   # Only inspect floating-negative determinant candidates; always confirm by Python ints.
   bad=(VV.astype(float)**2>np.outer(diag[ii].astype(float),diag.astype(float))*(1+1e-12))|(diag[ii,None]<0)|(diag[None,:]<0)
   for v in np.flatnonzero((J0!=pivot)&live):
    j=int(J0[v]);h=la[v];has=False
    for q1,u0 in enumerate(ii):
     if not (TBL[pivot,j][la[u0]]>>h&1):continue
     if not bad[q1,v] or (int(diag[v])>=0 and int(diag[u0])>=0 and int(VV[q1,v])**2<=int(diag[v])*int(diag[u0])):has=True;break
    if not has:
     D[j]^=1<<h;live[v]=False;fl.add(j);cnt['pairDomainPSD']+=1
     if not D[j]:cnt['empty-domain']+=1;return None
  return fl
 def rec(D,T,sw):
  cnt['node']+=1
  if cnt['node']>cap:return 'limit'
  if not ac(D,T):return False
  while True:
   nf=sum(pc(r)==1 for r in D);U=filt(D)
   if U is None:return False
   if not U:break
   if not ac(D,U):return False
   if nf==sum(pc(h)==1 for h in D):break
  j=min(range(N),key=lambda i:(pc(D[i])if pc(D[i])>1 else 999999))

  groups=sorted([(len(os),k,xy,os)for k,(xy,os)in enumerate(scan(D))if len(os)>1],key=lambda t:(t[0],-len(t[2])))
  if groups:
   nopt,k,xy,os=groups[0]
   if nopt<=pc(D[j])+1 and len(xy)>=4:
    # branch only if at least one endpoint's admissible row changes; otherwise the distinct matchings coincide on all live rows, impossible by construction.
    for opts0 in os:
     dd0=D.copy()
     for x,o in zip(xy,opts0):dd0[x]&=o
     if dd0==D:raise AssertionError('redundant selected pattern')
     out=rec(dd0,set(xy),[])
     if out:return out
    return False
  if pc(D[j])==1:return 'core'
  swap=[(r,s)for r,s in sw if r!=j and s!=j];skip=set()
  for h in nodes(len(dom[j]),D[j]):
   b=dom[j][h]
   if b in skip:continue
   im={b};todo=[b]
   while todo:
    c=todo.pop()
    for r,s in swap:
     if ((c>>r)^(c>>s))&1:
      m=c^(1<<r)^(1<<s)
      if m not in im:im.add(m);todo.append(m)
   skip.update(im);K=D.copy();K[j]=1<<h;keep=[(r,s)for r,s in swap if ((b>>r)^(b>>s))&1==0]
   out=rec(K,{j},keep)
   if out:return out
  return False
 return rec([(1<<len(v))-1 for v in dom],set(range(N)),sm),cnt


def fastgate(A,opts,ft,o,cap):
 rr=ft(o)
 if isinstance(rr,int):return False,{'pre':rr}
 m=sum((list(opts[g][o[g]])for g in range(6)),[])
 KK= A+[0]*3
 H=15;N=36;Z=48
 AA=np.zeros((15,15),dtype=int)
 for f,b in enumerate(A):
  for y in nodes(12,b):AA[f,y]=1
 for x,y in combinations(range(12,15),2):AA[x,y]=AA[y,x]=1
 F=np.empty((36,15),dtype=int)
 for v,mm in enumerate(m):
  F[v]=[(mm>>j)&1 for j in range(12)]+[int(i==v//12)for i in range(3)]
 rows=np.array([[sum(w//6==g for w in rs[0])for g in range(6)]for rs in rr],dtype=int)
 dom=[[sum(1<<w for w in t)for t in rs]for rs in rr]
 global BLOCKS;BLOCKS=[]
 for g,h in combinations(range(6),2):
  i,j=g//2,h//2;ss,tt=1-2*(g%2),1-2*(h%2)
  X=[v for v in range(6*g,6*g+6)if rows[v,h]];Y=[v for v in range(6*h,6*h+6)if rows[v,g]]
  assert len(X)==len(Y);far=[];G=[]
  if i!=j and ss==tt:
   far=nodes(12,3<<(4*(3-i-j)+2*(ss<0)))
   for f in far:
    Z0=[y for y in nodes(12,A[f])if y//4!=f//4];un=[y for y in Z0 if not any(A[y]>>q&1 for q in Z0)]
    att=sum(any(z>>f&z>>q&1 for z in m)for q in un)
    G.append({1+len(un)//2-att+t for t in (0,1)if 2*t<=2-len(un)+att})
  os=[]
  for P in permutations(Y):
   if any(not any(w in r for r in rr[v])or not any(v in r for r in rr[w])for v,w in zip(X,P)):continue
   if any(sum(m[v]>>f&m[w]>>f&1 for v,w in zip(X,P))not in gg for f,gg in zip(far,G)):continue
   rev=dict(zip(P,X));os.append([*P,*[rev[v]for v in Y]])
  if not os:return False,{'late-block':1}
  BLOCKS.append((X+Y,os))
 return cuspFast(AA,F,F@F.T,dom,H,N,Z,None,rows,np.arange(36)//6,cap=cap)

import argparse
def canon(o,gg):
 W=[]
 for dest,ix in gg:
  z=[0]*6
  for g in range(6):z[dest[g]]=ix[g][o[g]]
  W.append(tuple(z))
 return min(W)
# Listed actual survivors may use any representatives; --cover proves the list is complete.
TICKETS=[[0,2,0,2,0,2],[0,2,0,2,17,2],[0,2,0,3,1,2],[0,2,0,3,8,2],[0,2,0,4,4,2],[0,2,0,4,11,2],[0,2,0,4,20,2],[0,2,0,4,24,2],[0,2,0,10,8,2],[0,2,0,11,11,2],[0,2,0,11,20,2],[0,2,0,11,24,2],[0,2,0,19,17,2],[0,2,0,20,20,2],[0,2,0,20,24,2],[0,2,0,24,24,2],[0,19,0,2,17,2],[0,19,0,3,1,2],[0,19,0,3,8,2],[0,19,0,4,4,2],[0,19,0,4,11,2],[0,19,0,4,20,2],[0,19,0,4,24,2],[0,19,0,10,1,2],[0,19,0,10,8,2],[0,19,0,11,4,2],[0,19,0,11,11,2],[0,19,0,11,20,2],[0,19,0,11,24,2],[0,19,0,18,17,2],[0,19,0,19,17,2],[0,19,0,20,20,2],[0,19,0,20,24,2],[0,19,0,24,20,2],[0,19,0,24,24,2],[0,3,1,3,8,2],[0,3,1,4,4,2],[0,3,1,4,11,2],[0,3,1,4,20,2],[0,3,1,4,24,2],[0,3,1,10,8,2],[0,3,1,10,9,2],[0,3,1,11,11,2],[0,3,1,11,20,2],[0,3,1,11,24,2],[0,3,1,20,11,2],[0,3,1,20,24,2],[0,3,1,24,24,2],[0,10,1,3,8,2],[0,10,1,4,4,2],[0,10,1,4,11,2],[0,10,1,4,20,2],[0,10,1,4,24,2],[0,10,1,10,8,2],[0,10,1,11,11,2],[0,10,1,11,24,2],[0,10,1,19,0,2],[0,10,1,19,17,2],[0,10,1,20,4,2],[0,10,1,20,11,2],[0,10,1,20,20,2],[0,10,1,20,24,2],[0,10,1,24,11,2],[0,10,1,24,24,2],[0,0,4,4,2,2],[0,0,4,11,2,2],[0,0,4,4,19,2],[0,0,4,11,19,2],[0,1,4,4,3,2],[0,1,4,11,3,2],[0,1,4,24,3,2],[0,1,4,11,10,2],[0,1,4,24,10,2],[0,4,4,4,4,2],[0,4,4,4,11,2],[0,4,4,4,20,2],[0,4,4,4,24,2],[0,4,4,10,1,2],[0,4,4,10,8,2],[0,4,4,11,4,2],[0,4,4,11,11,2],[0,4,4,11,20,2],[0,4,4,11,24,2],[0,4,4,19,0,2],[0,4,4,19,17,2],[0,4,4,20,4,2],[0,4,4,20,11,2],[0,4,4,20,20,2],[0,4,4,20,24,2],[0,4,4,24,4,2],[0,4,4,24,11,2],[0,4,4,24,20,2],[0,4,4,24,24,2],[0,11,4,4,11,2],[0,11,4,4,20,2],[0,11,4,4,24,2],[0,11,4,10,1,2],[0,11,4,10,8,2],[0,11,4,11,4,2],[0,11,4,11,11,2],[0,11,4,11,20,2],[0,11,4,11,24,2],[0,11,4,19,0,2],[0,11,4,19,17,2],[0,11,4,20,4,2],[0,11,4,20,11,2],[0,11,4,20,20,2],[0,11,4,20,24,2],[0,11,4,24,11,2],[0,11,4,24,24,2],[0,16,4,20,19,2],[0,17,4,11,2,2],[0,17,4,4,19,2],[0,17,4,11,19,2],[0,17,4,24,19,2],[0,20,4,4,20,2],[0,20,4,4,24,2],[0,20,4,10,1,2],[0,20,4,10,8,2],[0,20,4,11,4,2],[0,20,4,11,11,2],[0,20,4,11,20,2],[0,20,4,11,24,2],[0,20,4,18,17,2],[0,20,4,19,17,2],[0,20,4,20,20,2],[0,20,4,20,24,2],[0,20,4,24,20,2],[0,20,4,24,24,2],[0,24,4,4,24,2],[0,24,4,10,1,2],[0,24,4,10,8,2],[0,24,4,11,4,2],[0,24,4,11,11,2],[0,24,4,11,20,2],[0,24,4,11,24,2],[0,24,4,19,17,2],[0,24,4,20,20,2],[0,24,4,20,24,2],[0,24,4,24,24,2],[0,3,8,10,1,2],[0,3,8,10,9,2],[0,3,8,11,4,2],[0,3,8,11,11,2],[0,3,8,11,20,2],[0,3,8,11,24,2],[0,3,8,18,17,2],[0,3,8,19,0,2],[0,3,8,19,17,2],[0,3,8,20,4,2],[0,3,8,20,11,2],[0,3,8,20,20,2],[0,3,8,20,24,2],[0,3,8,24,4,2],[0,3,8,24,11,2],[0,3,8,24,20,2],[0,3,8,24,24,2],[0,10,8,10,8,2],[0,10,8,11,11,2],[0,10,8,11,24,2],[0,10,8,19,0,2],[0,10,8,19,17,2],[0,10,8,20,4,2],[0,10,8,20,11,2],[0,10,8,20,20,2],[0,10,8,20,24,2],[0,10,8,24,11,2],[0,10,8,24,24,2],[0,12,8,10,9,2],[0,12,8,19,0,2],[0,12,8,19,17,2],[0,12,8,20,4,2],[0,12,8,20,20,2],[0,12,8,24,20,2],[0,0,11,11,2,2],[0,0,11,11,19,2],[0,1,11,11,3,2],[0,1,11,20,3,2],[0,1,11,24,3,2],[0,1,11,11,10,2],[0,1,11,24,10,2],[0,4,11,11,4,2],[0,4,11,11,11,2],[0,4,11,11,20,2],[0,4,11,11,24,2],[0,4,11,19,0,2],[0,4,11,19,17,2],[0,4,11,20,4,2],[0,4,11,20,11,2],[0,4,11,20,20,2],[0,4,11,20,24,2],[0,4,11,24,4,2],[0,4,11,24,11,2],[0,4,11,24,20,2],[0,4,11,24,24,2],[0,8,11,20,3,2],[0,8,11,11,10,2],[0,8,11,24,10,2],[0,11,11,11,11,2],[0,11,11,11,20,2],[0,11,11,11,24,2],[0,11,11,19,0,2],[0,11,11,19,17,2],[0,11,11,20,4,2],[0,11,11,20,11,2],[0,11,11,20,20,2],[0,11,11,20,24,2],[0,11,11,24,11,2],[0,11,11,24,24,2],[0,16,11,20,19,2],[0,17,11,11,19,2],[0,17,11,24,19,2],[0,20,11,11,20,2],[0,20,11,11,24,2],[0,20,11,18,17,2],[0,20,11,19,17,2],[0,20,11,20,20,2],[0,20,11,20,24,2],[0,20,11,24,20,2],[0,20,11,24,24,2],[0,24,11,11,24,2],[0,24,11,19,17,2],[0,24,11,20,20,2],[0,24,11,20,24,2],[0,24,11,24,24,2],[0,19,16,18,17,2],[0,19,16,19,17,2],[0,19,16,20,20,2],[0,19,16,24,20,2],[0,2,17,19,0,2],[0,2,17,20,4,2],[0,2,17,20,11,2],[0,2,17,20,20,2],[0,2,17,20,24,2],[0,2,17,24,4,2],[0,2,17,24,11,2],[0,2,17,24,20,2],[0,2,17,24,24,2],[0,19,17,19,17,2],[0,19,17,20,20,2],[0,19,17,20,24,2],[0,19,17,24,20,2],[0,19,17,24,24,2],[0,1,20,24,10,2],[0,4,20,20,4,2],[0,4,20,20,11,2],[0,4,20,24,4,2],[0,4,20,24,11,2],[0,11,20,20,11,2],[0,11,20,24,4,2],[0,11,20,24,11,2],[0,16,20,20,18,2],[0,16,20,24,18,2],[0,20,20,20,20,2],[0,20,20,20,24,2],[0,20,20,24,4,2],[0,20,20,24,11,2],[0,20,20,24,20,2],[0,20,20,24,24,2],[0,24,20,20,24,2],[0,24,20,24,4,2],[0,24,20,24,11,2],[0,24,20,24,20,2],[0,24,20,24,24,2],[0,0,24,24,2,2],[0,1,24,24,3,2],[0,1,24,24,10,2],[0,4,24,24,4,2],[0,4,24,24,11,2],[0,4,24,24,20,2],[0,4,24,24,24,2],[0,8,24,24,10,2],[0,11,24,24,11,2],[0,11,24,24,20,2],[0,11,24,24,24,2],[0,16,24,24,18,2],[0,17,24,24,19,2],[0,20,24,24,20,2],[0,20,24,24,24,2],[0,24,24,24,24,2],[0,10,1,2,17,19],[0,10,1,3,8,19],[0,10,1,4,4,19],[0,10,1,4,11,19],[0,10,1,4,20,19],[0,10,1,4,24,19],[0,10,1,10,8,19],[0,10,1,11,11,19],[0,10,1,11,24,19],[0,10,1,12,8,19],[0,10,1,12,9,19],[0,10,1,20,11,19],[0,10,1,20,20,19],[0,10,1,20,24,19],[0,10,1,23,24,19],[0,10,1,24,11,19],[0,10,1,24,24,19],[0,0,4,4,19,19],[0,0,4,11,19,19],[0,4,4,2,17,19],[0,4,4,3,8,19],[0,4,4,4,4,19],[0,4,4,4,11,19],[0,4,4,4,20,19],[0,4,4,4,24,19],[0,4,4,10,8,19],[0,4,4,11,4,19],[0,4,4,11,11,19],[0,4,4,11,20,19],[0,4,4,11,24,19],[0,4,4,20,20,19],[0,4,4,20,24,19],[0,4,4,24,20,19],[0,4,4,24,24,19],[0,11,4,2,17,19],[0,11,4,3,8,19],[0,11,4,4,4,19],[0,11,4,4,11,19],[0,11,4,4,20,19],[0,11,4,4,24,19],[0,11,4,10,8,19],[0,11,4,11,4,19],[0,11,4,11,11,19],[0,11,4,11,20,19],[0,11,4,11,24,19],[0,11,4,12,8,19],[0,11,4,20,20,19],[0,11,4,20,24,19],[0,11,4,24,24,19],[0,3,8,4,4,19],[0,3,8,4,11,19],[0,3,8,4,20,19],[0,3,8,4,24,19],[0,3,8,10,9,19],[0,3,8,11,11,19],[0,3,8,11,20,19],[0,3,8,11,24,19],[0,3,8,20,11,19],[0,3,8,20,24,19],[0,3,8,24,24,19],[0,10,8,2,17,19],[0,10,8,3,8,19],[0,10,8,4,4,19],[0,10,8,4,11,19],[0,10,8,4,20,19],[0,10,8,4,24,19],[0,10,8,10,8,19],[0,10,8,11,11,19],[0,10,8,11,24,19],[0,10,8,12,8,19],[0,10,8,12,9,19],[0,10,8,20,4,19],[0,10,8,20,11,19],[0,10,8,20,20,19],[0,10,8,20,24,19],[0,10,8,23,24,19],[0,10,8,24,11,19],[0,10,8,24,24,19],[0,0,11,11,19,19],[0,4,11,4,4,19],[0,4,11,4,11,19],[0,4,11,4,20,19],[0,4,11,4,24,19],[0,4,11,11,4,19],[0,4,11,11,11,19],[0,4,11,11,20,19],[0,4,11,11,24,19],[0,4,11,20,20,19],[0,4,11,20,24,19],[0,4,11,24,20,19],[0,4,11,24,24,19],[0,11,11,2,17,19],[0,11,11,3,8,19],[0,11,11,4,4,19],[0,11,11,4,11,19],[0,11,11,4,20,19],[0,11,11,4,24,19],[0,11,11,10,8,19],[0,11,11,11,4,19],[0,11,11,11,11,19],[0,11,11,11,20,19],[0,11,11,11,24,19],[0,11,11,12,8,19],[0,11,11,20,20,19],[0,11,11,20,24,19],[0,11,11,24,24,19],[0,18,16,2,17,19],[0,18,16,10,8,19],[0,18,16,10,9,19],[0,18,16,11,20,19],[0,18,16,11,24,19],[0,18,16,12,8,19],[0,18,16,12,9,19],[0,18,16,18,17,19],[0,18,16,23,20,19],[0,18,16,23,24,19],[0,18,16,24,20,19],[0,18,16,24,24,19],[0,2,17,4,4,19],[0,2,17,4,11,19],[0,2,17,10,8,19],[0,2,17,10,9,19],[0,2,17,11,11,19],[0,2,17,12,9,19],[0,2,17,20,20,19],[0,2,17,20,24,19],[0,2,17,24,24,19],[0,18,17,10,8,19],[0,18,17,10,9,19],[0,18,17,11,4,19],[0,18,17,11,11,19],[0,18,17,12,9,19],[0,18,17,24,11,19],[0,19,17,2,17,19],[0,19,17,4,4,19],[0,19,17,4,11,19],[0,19,17,4,20,19],[0,19,17,4,24,19],[0,19,17,10,8,19],[0,19,17,10,9,19],[0,19,17,11,4,19],[0,19,17,11,11,19],[0,19,17,11,20,19],[0,19,17,11,24,19],[0,19,17,12,9,19],[0,19,17,18,17,19],[0,19,17,20,20,19],[0,19,17,20,24,19],[0,19,17,23,20,19],[0,19,17,23,24,19],[0,19,17,24,20,19],[0,19,17,24,24,19],[0,1,20,11,10,19],[0,4,20,4,4,19],[0,4,20,4,11,19],[0,4,20,10,8,19],[0,4,20,10,9,19],[0,4,20,11,4,19],[0,4,20,11,11,19],[0,9,20,11,10,19],[0,9,20,23,10,19],[0,11,20,3,8,19],[0,11,20,4,4,19],[0,11,20,4,11,19],[0,11,20,10,8,19],[0,11,20,11,4,19],[0,11,20,11,11,19],[0,11,20,12,8,19],[0,11,20,12,9,19],[0,16,20,24,18,19],[0,17,20,4,18,19],[0,17,20,11,18,19],[0,17,20,23,18,19],[0,20,20,2,17,19],[0,20,20,4,4,19],[0,20,20,4,11,19],[0,20,20,4,20,19],[0,20,20,4,24,19],[0,20,20,10,8,19],[0,20,20,10,9,19],[0,20,20,11,4,19],[0,20,20,11,11,19],[0,20,20,11,20,19],[0,20,20,11,24,19],[0,20,20,18,17,19],[0,20,20,20,20,19],[0,20,20,20,24,19],[0,20,20,24,20,19],[0,20,20,24,24,19],[0,23,20,10,8,19],[0,23,20,10,9,19],[0,23,20,12,9,19],[0,23,20,23,24,19],[0,23,20,24,24,19],[0,24,20,2,17,19],[0,24,20,3,8,19],[0,24,20,4,4,19],[0,24,20,4,11,19],[0,24,20,4,20,19],[0,24,20,4,24,19],[0,24,20,10,8,19],[0,24,20,11,4,19],[0,24,20,11,11,19],[0,24,20,11,20,19],[0,24,20,11,24,19],[0,24,20,12,9,19],[0,24,20,20,20,19],[0,24,20,20,24,19],[0,24,20,23,20,19],[0,24,20,23,24,19],[0,24,20,24,24,19],[0,0,24,24,19,19],[0,1,24,24,10,19],[0,4,24,4,4,19],[0,4,24,11,4,19],[0,4,24,20,20,19],[0,4,24,20,24,19],[0,4,24,24,20,19],[0,4,24,24,24,19],[0,8,24,4,3,19],[0,8,24,11,3,19],[0,8,24,23,3,19],[0,8,24,24,3,19],[0,8,24,11,10,19],[0,8,24,23,10,19],[0,8,24,24,10,19],[0,11,24,4,4,19],[0,11,24,4,11,19],[0,11,24,10,8,19],[0,11,24,11,4,19],[0,11,24,11,11,19],[0,11,24,12,8,19],[0,11,24,12,9,19],[0,11,24,20,20,19],[0,11,24,20,24,19],[0,11,24,24,20,19],[0,11,24,24,24,19],[0,16,24,23,18,19],[0,16,24,24,18,19],[0,17,24,4,19,19],[0,17,24,11,19,19],[0,17,24,23,19,19],[0,17,24,24,19,19],[0,20,24,4,4,19],[0,20,24,4,20,19],[0,20,24,10,9,19],[0,20,24,11,4,19],[0,20,24,11,20,19],[0,20,24,18,17,19],[0,20,24,20,20,19],[0,20,24,20,24,19],[0,20,24,24,4,19],[0,20,24,24,20,19],[0,20,24,24,24,19],[0,23,24,10,8,19],[0,23,24,10,9,19],[0,23,24,12,9,19],[0,23,24,23,20,19],[0,23,24,23,24,19],[0,23,24,24,4,19],[0,23,24,24,11,19],[0,23,24,24,20,19],[0,23,24,24,24,19],[0,24,24,2,17,19],[0,24,24,3,8,19],[0,24,24,4,4,19],[0,24,24,4,11,19],[0,24,24,4,20,19],[0,24,24,4,24,19],[0,24,24,10,8,19],[0,24,24,11,4,19],[0,24,24,11,11,19],[0,24,24,11,20,19],[0,24,24,11,24,19],[0,24,24,12,9,19],[0,24,24,20,20,19],[0,24,24,20,24,19],[0,24,24,23,20,19],[0,24,24,23,24,19],[0,24,24,24,4,19],[0,24,24,24,11,19],[0,24,24,24,20,19],[0,24,24,24,24,19],[4,4,4,4,4,4],[4,4,4,4,4,11],[4,4,4,4,4,24],[4,4,10,4,4,8],[4,4,11,4,4,11],[4,4,11,4,4,20],[4,4,11,4,4,24],[4,4,24,4,4,24],[4,10,8,4,4,11],[4,10,8,4,4,20],[4,10,8,4,4,24],[4,11,4,4,4,11],[4,11,4,4,4,20],[4,11,4,4,4,24],[4,11,11,4,4,11],[4,11,11,4,4,20],[4,11,11,4,4,24],[4,11,20,4,4,11],[4,11,20,4,4,24],[4,11,24,4,4,11],[4,11,24,4,4,20],[4,11,24,4,4,24],[4,24,4,4,4,24],[4,24,11,4,4,24],[4,24,24,4,4,24],[4,8,4,4,10,20],[4,8,10,4,10,8],[4,8,11,4,10,11],[4,8,11,4,10,20],[4,8,11,4,10,24],[4,8,19,4,10,17],[4,8,20,4,10,20],[4,8,24,4,10,11],[4,8,24,4,10,20],[4,8,24,4,10,24],[4,4,4,4,11,11],[4,4,4,4,11,20],[4,4,4,4,11,24],[4,4,11,4,11,11],[4,4,11,4,11,20],[4,4,11,4,11,24],[4,4,20,4,11,11],[4,4,20,4,11,20],[4,4,20,4,11,24],[4,4,24,4,11,11],[4,4,24,4,11,20],[4,4,24,4,11,24],[4,10,8,4,11,11],[4,10,8,4,11,20],[4,10,8,4,11,24],[4,11,4,4,11,24],[4,11,11,4,11,11],[4,11,11,4,11,20],[4,11,11,4,11,24],[4,11,20,4,11,11],[4,11,20,4,11,20],[4,11,20,4,11,24],[4,11,24,4,11,11],[4,11,24,4,11,20],[4,11,24,4,11,24],[4,19,17,4,11,11],[4,19,17,4,11,24],[4,20,4,4,11,24],[4,20,11,4,11,20],[4,20,11,4,11,24],[4,20,20,4,11,11],[4,20,20,4,11,24],[4,20,24,4,11,11],[4,20,24,4,11,20],[4,20,24,4,11,24],[4,24,4,4,11,24],[4,24,11,4,11,24],[4,24,20,4,11,24],[4,24,24,4,11,11],[4,24,24,4,11,20],[4,24,24,4,11,24],[4,4,4,4,24,24],[4,4,11,4,24,24],[4,4,24,4,24,24],[4,10,8,4,24,24],[4,11,11,4,24,24],[4,11,20,4,24,24],[4,11,24,4,24,24],[4,24,24,4,24,24],[4,4,20,10,8,20],[4,10,8,10,8,20],[4,11,4,10,8,20],[4,11,11,10,8,20],[4,11,20,10,8,20],[4,11,24,10,8,20],[4,18,17,10,8,20],[4,19,17,10,8,20],[4,20,4,10,8,20],[4,20,20,10,8,20],[4,24,4,10,8,20],[4,24,11,10,8,20],[4,24,20,10,8,20],[4,24,24,10,8,20],[4,11,4,11,4,20],[4,11,11,11,4,20],[4,11,20,11,4,20],[4,11,24,11,4,20],[4,18,17,11,4,20],[4,20,11,11,4,20],[4,20,20,11,4,20],[4,20,20,11,4,24],[4,20,24,11,4,20],[4,20,24,11,4,24],[4,8,11,11,10,20],[4,8,20,11,10,20],[4,8,24,11,10,20],[4,9,20,11,10,20],[4,9,20,11,10,24],[4,4,11,11,11,11],[4,4,11,11,11,20],[4,4,11,11,11,24],[4,4,20,11,11,20],[4,4,20,11,11,24],[4,4,24,11,11,24],[4,10,8,11,11,20],[4,10,8,11,11,24],[4,11,11,11,11,11],[4,11,11,11,11,20],[4,11,11,11,11,24],[4,11,20,11,11,20],[4,11,24,11,11,11],[4,11,24,11,11,20],[4,11,24,11,11,24],[4,19,17,11,11,11],[4,19,17,11,11,24],[4,20,11,11,11,11],[4,20,11,11,11,20],[4,20,19,11,11,16],[4,20,20,11,11,11],[4,20,20,11,11,24],[4,20,24,11,11,11],[4,20,24,11,11,20],[4,20,24,11,11,24],[4,24,11,11,11,11],[4,24,11,11,11,20],[4,24,20,11,11,20],[4,24,24,11,11,11],[4,24,24,11,11,20],[4,24,24,11,11,24],[4,17,19,11,19,16],[4,17,20,11,19,11],[4,17,20,11,19,24],[4,17,24,11,19,11],[4,17,24,11,19,20],[4,17,24,11,19,24],[4,4,11,11,20,20],[4,4,11,11,20,24],[4,4,20,11,20,11],[4,4,20,11,20,24],[4,4,24,11,20,24],[4,11,11,11,20,20],[4,11,24,11,20,20],[4,19,17,11,20,24],[4,20,19,11,20,16],[4,20,20,11,20,11],[4,20,20,11,20,24],[4,20,24,11,20,11],[4,20,24,11,20,20],[4,20,24,11,20,24],[4,24,24,11,20,20],[4,4,11,11,24,24],[4,4,20,11,24,24],[4,4,24,11,24,11],[4,4,24,11,24,20],[4,4,24,11,24,24],[4,10,8,11,24,24],[4,11,4,11,24,24],[4,11,11,11,24,24],[4,11,20,11,24,24],[4,11,24,11,24,11],[4,11,24,11,24,20],[4,11,24,11,24,24],[4,19,17,11,24,24],[4,20,4,11,24,24],[4,20,11,11,24,24],[4,20,19,11,24,16],[4,20,20,11,24,24],[4,20,24,11,24,11],[4,20,24,11,24,24],[4,24,4,11,24,24],[4,24,11,11,24,24],[4,24,20,11,24,24],[4,24,24,11,24,11],[4,24,24,11,24,20],[4,24,24,11,24,24],[4,8,11,23,10,24],[4,8,24,23,10,23],[4,8,24,23,10,24],[4,10,8,23,24,24],[4,23,4,23,24,24],[4,23,11,23,24,24],[4,23,24,23,24,23],[4,23,24,23,24,24],[4,24,4,23,24,24],[4,24,11,23,24,24],[4,24,24,23,24,23],[4,24,24,23,24,24],[4,24,24,24,4,24],[4,8,11,24,10,24],[4,8,24,24,10,24],[4,11,11,24,11,24],[4,11,24,24,11,24],[4,20,24,24,11,24],[4,23,24,24,11,24],[4,24,24,24,11,24],[4,4,24,24,24,24],[4,11,24,24,24,24],[4,23,24,24,24,24],[4,24,24,24,24,24],[8,10,8,10,8,10],[8,10,8,11,11,10],[8,10,8,11,23,10],[8,10,8,11,24,10],[8,10,8,12,9,10],[8,10,8,18,16,10],[8,10,8,19,17,10],[8,10,8,20,20,10],[8,10,8,23,23,10],[8,10,8,23,24,10],[8,10,8,24,24,10],[8,12,8,10,9,10],[8,12,8,12,9,10],[8,12,8,18,16,10],[8,12,8,19,17,10],[8,12,8,20,20,10],[8,12,8,23,23,10],[8,12,8,24,20,10],[8,12,8,24,23,10],[8,12,9,12,9,10],[8,12,9,18,16,10],[8,12,9,18,17,10],[8,12,9,19,17,10],[8,12,9,23,11,10],[8,12,9,23,23,10],[8,12,9,23,24,10],[8,12,9,24,11,10],[8,12,9,24,23,10],[8,12,9,24,24,10],[8,8,11,23,12,10],[8,9,11,11,12,10],[8,9,11,23,12,10],[8,9,11,24,12,10],[8,11,11,11,11,10],[8,11,11,11,24,10],[8,11,11,19,17,10],[8,11,11,20,20,10],[8,11,11,24,11,10],[8,11,11,24,20,10],[8,11,11,24,24,10],[8,16,11,23,19,10],[8,20,11,11,20,10],[8,20,11,18,16,10],[8,20,11,18,17,10],[8,20,11,19,17,10],[8,20,11,20,20,10],[8,20,11,24,20,10],[8,23,11,18,16,10],[8,23,11,19,17,10],[8,23,11,23,20,10],[8,23,11,23,24,10],[8,23,11,24,20,10],[8,23,11,24,24,10],[8,24,11,11,24,10],[8,24,11,18,16,10],[8,24,11,19,17,10],[8,24,11,20,20,10],[8,24,11,23,11,10],[8,24,11,23,20,10],[8,24,11,23,24,10],[8,24,11,24,11,10],[8,24,11,24,20,10],[8,24,11,24,24,10],[8,18,16,18,16,10],[8,18,16,18,17,10],[8,18,16,23,20,10],[8,18,16,23,23,10],[8,18,16,23,24,10],[8,18,16,24,20,10],[8,18,16,24,23,10],[8,18,16,24,24,10],[8,19,16,18,17,10],[8,19,16,20,20,10],[8,19,16,23,20,10],[8,19,16,23,23,10],[8,19,16,24,20,10],[8,19,17,23,23,10],[8,19,17,23,24,10],[8,19,17,24,24,10],[8,20,20,20,20,10],[8,20,20,24,11,10],[8,20,20,24,20,10],[8,20,20,24,24,10],[8,8,23,23,10,10],[8,8,23,24,10,10],[8,9,23,23,12,10],[8,9,23,24,12,10],[8,11,23,24,23,10],[8,11,23,24,24,10],[8,16,23,23,18,10],[8,16,23,24,18,10],[8,16,23,23,19,10],[8,17,23,23,19,10],[8,17,23,24,19,10],[8,20,23,24,23,10],[8,20,23,24,24,10],[8,23,23,23,23,10],[8,23,23,23,24,10],[8,23,23,24,23,10],[8,23,23,24,24,10],[8,24,23,23,24,10],[8,24,23,24,23,10],[8,24,23,24,24,10],[8,8,24,24,10,10],[8,9,24,24,12,10],[8,11,24,24,11,10],[8,11,24,24,20,10],[8,11,24,24,23,10],[8,11,24,24,24,10],[8,16,24,24,18,10],[8,17,24,24,19,10],[8,20,24,24,20,10],[8,20,24,24,23,10],[8,20,24,24,24,10],[8,23,24,24,23,10],[8,23,24,24,24,10],[8,24,24,24,24,10],[8,10,9,11,11,12],[8,10,9,12,9,12],[8,10,9,18,16,12],[8,10,9,23,23,12],[8,12,9,10,9,12],[8,12,9,12,9,12],[8,12,9,18,16,12],[8,12,9,23,23,12],[8,18,16,10,9,12],[8,18,16,11,20,12],[8,18,16,11,23,12],[8,18,16,11,24,12],[8,18,16,12,9,12],[8,18,16,18,16,12],[8,18,16,23,23,12],[8,19,16,11,20,12],[8,19,16,12,9,12],[8,19,16,23,23,12],[8,16,20,23,18,12],[8,20,20,10,9,12],[8,20,20,11,11,12],[8,20,20,11,20,12],[8,20,20,11,24,12],[8,24,20,11,11,12],[8,24,20,11,20,12],[8,24,20,11,24,12],[8,24,20,12,9,12],[8,8,23,23,12,12],[8,9,23,11,10,12],[8,9,23,11,12,12],[8,9,23,23,12,12],[8,16,23,23,18,12],[8,16,23,23,19,12],[8,17,23,23,18,12],[8,20,23,18,16,12],[8,23,23,10,9,12],[8,23,23,12,9,12],[8,23,23,18,16,12],[8,23,23,23,23,12],[8,24,23,11,23,12],[8,24,23,11,24,12],[8,24,23,12,9,12],[8,24,23,18,16,12],[8,24,23,23,23,12],[9,12,9,12,9,12],[9,12,9,18,16,12],[9,12,9,23,23,12],[9,12,9,23,24,12],[9,12,9,24,24,12],[9,9,11,11,12,12],[9,9,11,23,12,12],[9,9,11,24,12,12],[9,20,11,11,20,12],[9,20,11,11,24,12],[9,20,11,18,16,12],[9,20,11,24,20,12],[9,20,11,24,24,12],[9,23,11,18,16,12],[9,23,11,23,20,12],[9,23,11,23,24,12],[9,23,11,24,20,12],[9,23,11,24,24,12],[9,24,11,11,24,12],[9,24,11,18,16,12],[9,24,11,23,20,12],[9,24,11,23,24,12],[9,24,11,24,20,12],[9,24,11,24,24,12],[9,18,16,23,23,12],[9,18,16,23,24,12],[9,18,16,24,24,12],[9,9,23,23,12,12],[9,9,23,24,12,12],[9,16,23,23,18,12],[9,16,23,24,18,12],[9,20,23,24,23,12],[9,20,23,24,24,12],[9,23,23,23,23,12],[9,23,23,23,24,12],[9,23,23,24,23,12],[9,23,23,24,24,12],[9,24,23,23,24,12],[9,24,23,24,23,12],[9,24,23,24,24,12],[9,9,24,24,12,12],[9,16,24,24,18,12],[9,20,24,24,20,12],[9,20,24,24,23,12],[9,20,24,24,24,12],[9,23,24,24,23,12],[9,23,24,24,24,12],[9,24,24,24,24,12],[11,11,11,11,11,11],[11,11,11,11,11,20],[11,11,11,11,11,24],[11,11,20,11,11,20],[11,11,20,11,11,24],[11,11,24,11,11,24],[11,20,11,11,11,24],[11,20,20,11,11,20],[11,20,20,11,11,24],[11,20,24,11,11,24],[11,24,11,11,11,24],[11,24,20,11,11,24],[11,24,24,11,11,24],[11,11,11,11,20,20],[11,11,11,11,20,24],[11,11,20,11,20,20],[11,11,24,11,20,24],[11,20,11,11,20,24],[11,20,24,11,20,24],[11,24,24,11,20,20],[11,24,24,11,20,24],[11,11,11,11,24,24],[11,11,20,11,24,24],[11,11,24,11,24,24],[11,20,20,11,24,24],[11,20,24,11,24,24],[11,24,24,11,24,24],[11,11,20,20,24,24],[11,11,24,20,24,24],[11,20,11,20,24,24],[11,20,24,20,24,24],[11,24,24,20,24,24],[11,23,24,23,20,23],[11,23,24,23,20,24],[11,24,24,23,20,24],[11,23,11,23,24,24],[11,23,20,23,24,24],[11,23,24,23,24,23],[11,23,24,23,24,24],[11,24,11,23,24,24],[11,24,20,23,24,24],[11,24,24,23,24,23],[11,24,24,23,24,24],[11,24,24,24,11,24],[11,24,24,24,20,24],[11,11,24,24,24,24],[11,20,24,24,24,24],[11,23,24,24,24,24],[11,24,24,24,24,24],[23,23,23,23,23,23],[23,23,23,23,23,24],[23,23,24,23,23,24],[23,24,23,23,23,24],[23,24,24,23,23,24],[23,23,23,23,24,24],[23,23,24,23,24,24],[23,24,24,23,24,24],[23,24,23,24,23,24],[23,24,24,24,23,24],[23,23,24,24,24,24],[23,24,24,24,24,24],[24,24,24,24,24,24]]
def gencover(k,T):
 A,os,F=witness_sets((6,6,6),k);GG=orbit_data(A,os);groups={canon(z,GG) for z in F}
 assert len(F)==167689 and len(GG)==24 and len(groups)==7403
 ff=strong(A,os);left={o for o in groups if not isinstance(ff(o),int)}
 eq={canon(o,GG)for o in T}
 assert eq==left and len(left)==len(T)==1048
 print('VERIFIED COVERAGE',len(F),len(GG),len(groups),len(left),flush=True)
if __name__=='__main__':
 k=6710886
 aa=argparse.ArgumentParser();aa.add_argument('--cover',action='store_true');aa.add_argument('--division',type=int,default=1);aa.add_argument('--shard',type=int,default=0);aa.add_argument('--cap',type=int,default=100000);aa.add_argument('--key',type=int);args=aa.parse_args()
 if args.cover:gencover(k,TICKETS);sys.exit(0)
 A,_,G=restore(0,(6,6,6),k);os=[choices(A,G,i,s)for i,s in G];f=strong(A,os)
 count=0;peak=0;t=time.monotonic()
 for i,o in enumerate(TICKETS):
  if i%args.division!=args.shard or (args.key is not None and i!=args.key):continue
  r,c=fastgate(A,os,f,o,args.cap);assert r is False,(i,r,c)
  count+=1;peak=max(peak,c.get('node',0))
  if count%100==0:print('progress',count,round(time.monotonic()-t,1),flush=True)
 print('STRICT',args.shard,args.division,count,peak,flush=True)
