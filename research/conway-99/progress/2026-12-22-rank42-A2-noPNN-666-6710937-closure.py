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

def prices(A,opts,weights):
 sx=lambda x:1-2*(x//2%2);masks=[];rows=[];ps=list(combinations(range(12),2))
 caps=tuple(2-(A[x]>>y&1)-pc(A[x]&A[y])for x,y in ps)
 for s in (1,-1,0):
  for f in range(4096):
   T=nodes(12,f);delta=[sum(sx(x)for x in T if x//4==i)for i in range(3)]
   if max(abs(s-v)for v in delta)>1 or any(pc(z&f)>2-(f>>x&1)for x,z in enumerate(A)):continue
   if any(q==0 and (f>>x&f>>y)&1 for (x,y),q in zip(ps,caps)):continue
   m=[f>>x&1 for x in range(12)]
   masks.append((s,f,delta));rows.append([int(s==ss)for ss in (1,-1,0)]+m+[s*u for u in m]+[m[x]*m[y]for x,y in ps])
 nbits=len(rows);allc=(1<<nbits)-1
 bads=[sum(1<<i for i,row in enumerate(rows)if sum(row[j]*p for j,p in yy)<0)for yy in weights]
 forb=[sum(1<<j for j,(s,f,d)in enumerate(masks)if (f>>x&f>>y)&1)for x,y in ps]
 # Per signed class use physical row degree restriction and private cap when far contacts are already fixed.
 good6=[];inc=[];fw=[]
 for g,opts0 in enumerate(opts):
  oc=[];ic=[];fw0=[];sg=1-2*(g%2)
  for ss in opts0:
   classdata=[]
   for j,(s,f,d)in enumerate(masks):
    nc=1+sg*(s-d[g//2])
    if any(pc(z&f)>2 for z in ss):
     classdata.append(None);continue
    if nc==0:
     classdata.append((0,));continue
    a=tuple(sorted({z for z in ss if pc(z&f)<=1 and all(pc(A[y]&f)<2-(f>>y&1)for y in nodes(12,z))}))
    if nc==1:classdata.append(a or None);continue
    if len(a)==0:classdata.append(None);continue
    ok=any(x!=y and not(x&y)for x in a for y in a) # masks never empty, identical masks cannot pair
    classdata.append((0,) if ok else None)
   oc.append(classdata)
   ic.append([sum((z>>x&z>>y)&1 for z in ss)for x,y in ps])
   own=3<<(4*(g//2)+2*(g%2==0))
   fw0.append([sg*sum((z>>x)&1 for z in ss if not z&own) if sg==sx(x)and g//2!=x//4 else 0 for x in range(12)])
  good6.append(oc);inc.append(ic);fw.append(fw0)
 @lru_cache(None)
 def polar(i,o,t):
  u=good6[2*i][o];v=good6[2*i+1][t]
  return sum(1<<q for q,(a,b)in enumerate(zip(u,v))if a and b and any(not(x&y)for x in a for y in b))

 base=[5,5,38]+[5]*12+[3*sx(x)for x in range(12)]+list(caps)
 const=[sum(base[j]*c for j,c in yy)for yy in weights]
 tcost=[[[sum((fw[g][i][j-15]if 15<=j<27 else inc[g][i][j-27]if j>=27 else 0)*c for j,c in yy)for yy in weights]for i in range(len(oo))]for g,oo in enumerate(opts)]
 @lru_cache(None)
 def frag(g,t):
  a=inc[g][t]
  return sum(1<<j for j,v in enumerate(a)if v)
 def instance(o):
  once=0;twice=0
  for g,t in enumerate(o):
   aa=frag(g,t);twice|=once&aa;once|=aa
  needed=polar(0,o[0],o[1])&polar(1,o[2],o[3])&polar(2,o[4],o[5])
  for j,cap in enumerate(caps):
   if cap==0 or (cap==1 and (once>>j)&1)or (cap==2 and (twice>>j)&1):needed&=~forb[j]
  for i,(y,bad)in enumerate(zip(const,bads)):
   if not bad&needed and y<sum(tcost[g][t][i]for g,t in enumerate(o)):return True
  return False
 return instance

PRICES=[[[20,1],[22,-1],[65,-1],[67,1],[72,1],[78,-1]],[[16,1],[18,-1],[27,-1],[29,1],[38,1],[48,-1]],[[23,1],[25,-1],[87,-1],[89,1],[90,1],[92,-1]],[[15,1],[18,-1],[27,-1],[28,1],[39,1],[48,-1]],[[5,3],[14,6],[15,1],[16,1],[17,2],[18,-2],[20,3],[22,-3],[25,-3],[26,3],[27,-2],[29,1],[39,1],[48,-3],[53,-3],[55,-3],[56,-9],[65,-3],[67,3],[72,3],[78,-3],[86,-6],[88,3],[89,-3],[90,3],[91,-3],[92,-6]],[[24,1],[26,-1],[87,-1],[89,1],[90,1],[92,-1]],[[5,4],[16,1],[17,2],[18,-1],[19,2],[21,-2],[23,2],[25,-2],[27,-1],[28,-2],[29,1],[48,-2],[51,-4],[54,-2],[55,-4],[56,-2],[65,-2],[67,2],[72,2],[78,-2],[87,-2],[89,2],[90,2],[92,-2]],[[19,1],[21,-1],[65,-1],[67,1],[72,1],[78,-1]],[[4,1],[5,1],[16,-1],[17,1],[19,1],[21,-1],[23,1],[25,-1],[38,-2],[40,-1],[44,-1],[47,-1],[52,-1],[54,-1],[55,-1],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[89,1],[90,1],[92,-1]],[[4,4],[5,1],[15,2],[16,-3],[18,-1],[19,3],[21,-3],[27,-3],[28,1],[29,1],[38,-2],[40,-4],[41,-4],[45,-4],[48,-2],[52,-1],[53,-1],[56,-1],[65,-3],[67,3],[72,3],[78,-3]],[[5,3],[15,1],[16,1],[17,2],[18,-2],[19,2],[21,-2],[24,2],[26,-2],[27,-2],[29,1],[39,1],[48,-3],[51,-3],[53,-3],[56,-3],[65,-2],[67,2],[72,2],[78,-2],[87,-2],[89,2],[90,2],[92,-2]],[[4,4],[15,1],[16,-2],[18,-2],[19,2],[21,-2],[23,4],[25,-4],[27,-2],[28,1],[29,1],[38,-2],[40,-4],[41,-4],[44,-4],[48,-2],[65,-2],[67,2],[72,2],[78,-2],[87,-4],[89,4],[90,4],[92,-4]],[[7,1],[9,1],[19,-1],[21,1],[23,1],[25,-1],[30,-1],[42,-1],[57,-1],[66,-2],[68,-1],[81,-1],[87,-1],[89,1],[90,1],[92,-1]],[[5,3],[15,1],[16,1],[17,2],[18,-2],[23,3],[25,-3],[27,-2],[29,1],[39,1],[48,-3],[52,-3],[54,-3],[55,-3],[87,-3],[89,3],[90,3],[92,-3]],[[4,1],[5,1],[16,-1],[17,1],[23,1],[25,-1],[38,-2],[41,-1],[44,-1],[47,-1],[54,-1],[55,-1],[87,-1],[89,1],[90,1],[92,-1]],[[4,1],[5,1],[27,-1],[28,-1],[29,1],[38,1],[39,-1],[41,-1],[44,-1],[45,-1],[48,-1],[51,-1],[52,-1],[56,-1]],[[3,1],[5,1],[15,-1],[17,1],[19,1],[21,-1],[23,1],[25,-1],[28,-2],[30,-1],[37,-1],[51,-1],[54,-1],[55,-1],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[89,1],[90,1],[92,-1]],[[5,4],[16,1],[17,2],[18,-1],[19,2],[21,-2],[23,4],[25,-4],[27,-1],[28,-2],[29,1],[48,-2],[51,-4],[54,-4],[55,-4],[65,-2],[67,2],[72,2],[78,-2],[87,-4],[89,4],[90,4],[92,-4]],[[7,1],[9,1],[19,-1],[21,1],[23,1],[24,1],[25,-1],[26,-1],[30,-1],[42,-1],[57,-1],[66,-2],[68,-1],[82,-1],[87,-2],[89,2],[90,2],[92,-2]],[[7,1],[9,1],[19,-1],[21,1],[23,1],[24,1],[25,-1],[26,-1],[30,-1],[42,-1],[57,-1],[66,-2],[69,-1],[81,-1],[87,-2],[89,2],[90,2],[92,-2]],[[5,4],[15,2],[17,2],[18,-1],[19,4],[21,-4],[24,2],[26,-2],[27,-2],[29,1],[38,-2],[39,1],[48,-2],[51,-4],[53,-4],[56,-4],[65,-4],[67,4],[72,4],[78,-4],[87,-2],[89,2],[90,2],[92,-2]],[[5,4],[15,2],[17,2],[18,-1],[19,2],[21,-2],[23,4],[25,-4],[27,-2],[29,1],[38,-2],[39,1],[48,-2],[51,-4],[54,-4],[55,-4],[65,-2],[67,2],[72,2],[78,-2],[87,-4],[89,4],[90,4],[92,-4]],[[5,1],[28,-1],[29,1],[48,-1],[51,-1],[52,-1],[56,-1]],[[4,1],[5,3],[15,1],[17,2],[18,-1],[19,2],[21,-2],[24,3],[26,-3],[27,-2],[29,1],[38,-1],[40,-1],[46,-1],[48,-2],[51,-3],[53,-3],[56,-3],[65,-2],[67,2],[72,2],[78,-2],[87,-3],[89,3],[90,3],[92,-3]],[[4,2],[5,2],[15,1],[16,-1],[17,1],[18,-1],[19,1],[21,-1],[23,2],[25,-1],[26,-1],[27,-2],[29,1],[38,-1],[40,-2],[44,-2],[45,-2],[46,-1],[48,-2],[51,-2],[54,-1],[55,-2],[56,-2],[65,-1],[67,1],[72,1],[78,-1],[87,-2],[88,1],[89,1],[90,1],[91,1],[92,-2]],[[4,2],[5,2],[15,1],[16,-1],[17,1],[20,1],[22,-1],[23,1],[26,-1],[27,-2],[29,1],[38,-1],[39,-1],[41,-2],[44,-1],[45,-2],[46,-2],[48,-1],[52,-2],[54,-1],[55,-1],[56,-2],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[88,1],[91,1],[92,-1]],[[4,1],[5,1],[17,1],[18,-1],[19,1],[21,-1],[23,1],[26,-1],[27,-1],[29,1],[38,-1],[41,-1],[44,-1],[45,-1],[48,-1],[51,-1],[54,-1],[56,-1],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[88,1],[91,1],[92,-1]],[[5,4],[15,2],[17,2],[18,-1],[19,2],[21,-2],[24,4],[26,-4],[27,-2],[29,1],[38,-2],[39,1],[48,-2],[51,-4],[53,-4],[56,-4],[65,-2],[67,2],[72,2],[78,-2],[87,-4],[89,4],[90,4],[92,-4]],[[4,1],[5,1],[16,-1],[17,1],[19,1],[21,-1],[23,1],[25,-1],[38,-2],[40,-1],[43,-1],[45,-1],[55,-1],[56,-1],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[89,1],[90,1],[92,-1]],[[4,1],[5,1],[16,-1],[17,1],[19,1],[20,1],[21,-1],[22,-1],[23,1],[26,-1],[38,-2],[41,-1],[44,-1],[45,-1],[46,-1],[51,-1],[54,-1],[56,-1],[65,-2],[67,2],[72,2],[78,-2],[87,-1],[88,1],[91,1],[92,-1]],[[4,1],[27,-1],[29,1],[39,-1],[41,-1],[44,-1],[45,-1]],[[4,4],[15,1],[16,-2],[18,-2],[20,2],[22,-2],[23,4],[25,-4],[27,-2],[28,1],[29,1],[38,-2],[41,-4],[42,-4],[44,-4],[48,-2],[65,-2],[67,2],[72,2],[78,-2],[87,-4],[89,4],[90,4],[92,-4]],[[4,4],[15,1],[16,-2],[18,-2],[19,4],[21,-4],[27,-2],[28,1],[29,1],[38,-2],[40,-4],[43,-4],[45,-4],[48,-2],[65,-4],[67,4],[72,4],[78,-4]],[[4,1],[5,1],[17,1],[18,-1],[19,1],[21,-1],[24,1],[26,-1],[27,-1],[29,1],[38,-1],[41,-1],[45,-1],[46,-1],[48,-1],[51,-1],[53,-1],[56,-1],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[89,1],[90,1],[92,-1]],[[4,2],[5,1],[15,1],[16,-1],[18,-1],[20,1],[22,-1],[23,2],[25,-2],[27,-2],[29,1],[41,-2],[42,-2],[44,-2],[48,-2],[51,-1],[54,-1],[55,-1],[65,-1],[67,1],[72,1],[78,-1],[87,-2],[89,2],[90,2],[92,-2]],[[4,1],[5,1],[17,1],[18,-1],[23,1],[25,-1],[27,-1],[29,1],[38,-1],[41,-1],[44,-1],[45,-1],[48,-1],[52,-1],[54,-1],[55,-1],[87,-1],[89,1],[90,1],[92,-1]],[[4,1],[5,1],[17,1],[18,-1],[19,1],[21,-1],[23,1],[25,-1],[27,-1],[29,1],[38,-1],[41,-1],[44,-1],[45,-1],[48,-1],[51,-1],[54,-1],[55,-1],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[89,1],[90,1],[92,-1]],[[5,3],[15,1],[16,1],[17,2],[18,-2],[19,2],[21,-2],[23,3],[25,-3],[27,-2],[29,1],[39,1],[48,-3],[51,-3],[54,-3],[55,-3],[65,-2],[67,2],[72,2],[78,-2],[87,-3],[89,3],[90,3],[92,-3]],[[5,3],[15,1],[16,1],[17,2],[18,-2],[19,2],[21,-2],[24,3],[26,-3],[27,-2],[29,1],[39,1],[48,-3],[51,-3],[53,-3],[56,-3],[65,-2],[67,2],[72,2],[78,-2],[87,-3],[89,3],[90,3],[92,-3]],[[5,3],[15,1],[16,1],[17,2],[18,-2],[19,3],[21,-3],[24,2],[26,-2],[27,-2],[29,1],[39,1],[48,-3],[51,-3],[53,-3],[56,-3],[65,-3],[67,3],[72,3],[78,-3],[87,-2],[89,2],[90,2],[92,-2]],[[4,1],[18,-1],[27,-1],[29,1],[40,-1],[44,-1],[45,-1],[48,-1]],[[4,2],[5,2],[15,1],[16,-1],[17,1],[18,-1],[19,1],[20,1],[21,-1],[22,-1],[23,2],[25,-1],[26,-1],[27,-2],[29,1],[38,-1],[41,-2],[44,-2],[45,-2],[46,-1],[48,-2],[51,-2],[54,-1],[55,-2],[56,-2],[65,-2],[67,2],[72,2],[78,-2],[87,-2],[88,1],[89,1],[90,1],[91,1],[92,-2]],[[4,4],[15,1],[16,-2],[18,-2],[19,2],[21,-2],[24,4],[26,-4],[27,-2],[28,1],[29,1],[38,-2],[40,-4],[45,-4],[46,-4],[48,-2],[65,-2],[67,2],[72,2],[78,-2],[87,-4],[89,4],[90,4],[92,-4]],[[4,4],[15,2],[16,-2],[17,-1],[19,2],[21,-2],[23,2],[25,-2],[27,-4],[28,1],[29,2],[39,-2],[40,-2],[41,-4],[44,-4],[48,-1],[65,-2],[67,2],[72,2],[78,-2],[87,-2],[89,2],[90,2],[92,-2]],[[4,1],[5,1],[16,-1],[17,1],[19,1],[21,-1],[23,1],[25,-1],[38,-2],[40,-1],[43,-1],[44,-1],[51,-1],[54,-1],[55,-1],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[89,1],[90,1],[92,-1]],[[7,1],[9,1],[19,-1],[21,1],[24,1],[26,-1],[30,-1],[42,-1],[57,-1],[66,-2],[69,-1],[82,-1],[87,-1],[89,1],[90,1],[92,-1]],[[4,4],[15,1],[16,-2],[18,-2],[19,2],[21,-2],[23,4],[25,-4],[27,-2],[28,1],[29,1],[38,-2],[40,-4],[44,-4],[47,-4],[48,-2],[65,-2],[67,2],[72,2],[78,-2],[87,-4],[89,4],[90,4],[92,-4]],[[4,1],[5,1],[16,-1],[17,1],[19,1],[20,1],[21,-1],[22,-1],[24,1],[25,-1],[38,-2],[40,-1],[45,-1],[47,-1],[52,-1],[53,-1],[55,-1],[56,-1],[65,-2],[67,2],[72,2],[78,-2],[87,-1],[88,1],[91,1],[92,-1]],[[4,2],[5,2],[16,-1],[17,1],[18,-1],[19,1],[21,-1],[24,1],[25,-1],[27,-1],[28,-1],[29,1],[38,-1],[41,-2],[44,-1],[45,-2],[47,-1],[48,-2],[51,-2],[53,-2],[55,-1],[56,-2],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[88,1],[91,1],[92,-1]],[[5,4],[15,2],[17,2],[18,-1],[19,4],[21,-4],[23,2],[25,-2],[27,-2],[29,1],[38,-2],[39,1],[48,-2],[51,-4],[55,-4],[56,-4],[65,-4],[67,4],[72,4],[78,-4],[87,-2],[89,2],[90,2],[92,-2]],[[4,4],[15,1],[16,-2],[18,-2],[23,4],[25,-4],[27,-2],[28,1],[29,1],[38,-2],[41,-4],[44,-4],[45,-4],[48,-2],[87,-4],[89,4],[90,4],[92,-4]],[[4,2],[5,2],[15,1],[16,-1],[17,1],[18,-1],[19,1],[20,1],[21,-1],[22,-1],[23,1],[24,1],[25,-2],[27,-2],[29,1],[38,-1],[40,-2],[44,-2],[45,-2],[47,-1],[48,-2],[52,-2],[53,-1],[55,-2],[56,-2],[65,-2],[67,2],[72,2],[78,-2],[87,-2],[88,1],[89,1],[90,1],[91,1],[92,-2]],[[4,2],[5,2],[16,-1],[17,1],[18,-1],[20,1],[22,-1],[24,1],[25,-1],[27,-1],[28,-1],[29,1],[38,-1],[41,-2],[44,-1],[45,-2],[47,-1],[48,-2],[52,-2],[53,-2],[55,-1],[56,-2],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[88,1],[91,1],[92,-1]],[[4,1],[5,1],[16,-1],[17,1],[19,1],[21,-1],[23,1],[26,-1],[38,-2],[40,-1],[44,-1],[45,-1],[46,-1],[51,-1],[54,-1],[56,-1],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[88,1],[91,1],[92,-1]],[[5,4],[15,2],[17,2],[18,-1],[19,4],[21,-4],[23,4],[25,-4],[27,-2],[29,1],[38,-2],[39,1],[48,-2],[51,-4],[54,-4],[55,-4],[65,-4],[67,4],[72,4],[78,-4],[87,-4],[89,4],[90,4],[92,-4]],[[5,1],[28,-1],[29,1],[48,-1],[51,-1],[52,-1],[55,-1]],[[4,1],[5,1],[16,-1],[17,1],[19,1],[21,-1],[24,1],[26,-1],[38,-2],[40,-1],[45,-1],[46,-1],[51,-1],[53,-1],[55,1],[56,-1],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[89,1],[90,1],[92,-1]],[[4,3],[5,2],[17,2],[18,-3],[19,2],[21,-2],[23,3],[25,-1],[26,-2],[27,-3],[29,3],[38,-2],[41,-3],[44,-3],[45,-3],[48,-3],[51,-2],[54,-2],[56,-2],[65,-2],[67,2],[72,2],[78,-2],[87,-3],[88,2],[89,1],[90,1],[91,2],[92,-3]],[[4,4],[15,1],[16,-2],[18,-2],[23,4],[25,-4],[27,-2],[28,1],[29,1],[38,-2],[41,-4],[44,-4],[47,-4],[48,-2],[87,-4],[89,4],[90,4],[92,-4]],[[4,3],[15,2],[16,-2],[17,-1],[18,-1],[19,2],[21,-2],[24,3],[26,-3],[27,-3],[28,1],[29,1],[40,-3],[45,-3],[46,-3],[48,-2],[65,-2],[67,2],[72,2],[78,-2],[87,-3],[89,3],[90,3],[92,-3]],[[4,4],[15,1],[16,-2],[18,-2],[19,4],[21,-4],[23,4],[25,-4],[27,-2],[28,1],[29,1],[38,-2],[40,-4],[43,-4],[44,-4],[48,-2],[65,-4],[67,4],[72,4],[78,-4],[87,-4],[89,4],[90,4],[92,-4]],[[4,2],[5,2],[15,1],[16,-1],[17,1],[19,1],[21,-1],[23,1],[26,-1],[27,-2],[29,1],[38,-1],[39,-1],[40,-2],[44,-1],[45,-2],[46,-2],[48,-1],[52,-2],[54,-1],[55,-1],[56,-2],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[88,1],[91,1],[92,-1]],[[4,2],[5,2],[15,1],[16,-1],[17,1],[18,-1],[19,1],[21,-1],[23,1],[24,1],[25,-2],[27,-2],[29,1],[38,-1],[40,-2],[44,-2],[45,-2],[47,-1],[48,-2],[51,-2],[53,-1],[55,-2],[56,-2],[65,-1],[67,1],[72,1],[78,-1],[87,-2],[88,1],[89,1],[90,1],[91,1],[92,-2]],[[4,2],[5,1],[17,1],[18,-2],[23,2],[25,-1],[26,-1],[27,-2],[29,2],[38,-1],[41,-2],[44,-2],[45,-2],[48,-2],[54,-1],[55,-1],[56,-1],[87,-2],[88,1],[89,1],[90,1],[91,1],[92,-2]],[[4,3],[15,2],[16,-2],[17,-1],[18,-1],[20,2],[22,-2],[23,3],[25,-3],[27,-3],[28,1],[29,1],[41,-3],[42,-3],[44,-3],[48,-2],[65,-2],[67,2],[72,2],[78,-2],[87,-3],[89,3],[90,3],[92,-3]],[[4,1],[5,1],[16,-1],[17,1],[19,1],[21,-1],[24,1],[25,-1],[38,-2],[40,-1],[45,-1],[47,-1],[51,-1],[53,-1],[55,-1],[56,-1],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[88,1],[91,1],[92,-1]]]

import argparse
def canon(o,gg):
 W=[]
 for dest,ix in gg:
  z=[0]*6
  for g in range(6):z[dest[g]]=ix[g][o[g]]
  W.append(tuple(z))
 return min(W)
# Listed actual survivors may use any representatives; --cover proves the list is complete.
import zlib,base64
raw=zlib.decompress(base64.b64decode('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'));TICKETS=[tuple(raw[i:i+6])for i in range(0,len(raw),6)]
def gencover(k,T):
 A,os,F=witness_sets((6,6,6),k);GG=orbit_data(A,os);groups={canon(z,GG) for z in F}
 assert len(F)==303896 and len(GG)==8 and len(groups)==38316
 ff=strong(A,os);left={o for o in groups if not isinstance(ff(o),int)}
 assert len(left)==3996
 fpr=prices(A,os,PRICES);left={o for o in left if not fpr(o)}
 eq={canon(o,GG)for o in T}
 assert eq==left and len(left)==len(T)==1942
 print('VERIFIED COVERAGE',len(F),len(GG),len(groups),len(left),flush=True)
if __name__=='__main__':
 k=6710937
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
