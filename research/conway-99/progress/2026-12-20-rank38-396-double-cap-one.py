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


import numpy as np,sys,time
from functools import lru_cache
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

from itertools import permutations
def cshape(m): # canonical axis table row-pair tuple
 vals=[]
 for p in permutations(range(6)):
  a=[None]*6
  for i,w in enumerate(m):a[p[i]]=tuple(sorted(p[j] for j in w))
  vals.append(tuple(a))
 return min(vals)
def candidate_shapes():
 shapes=set()
 for a,b in combinations(range(6),2):
  for p in permutations(range(6)):
   tab=[(v,v) for v in p];tab[a]=tab[b]=tuple(sorted((p[a],p[b])))
   if any(i in row for i,row in enumerate(tab)):continue
   flow=[sum(int(not(m>>j&1)) for i,rr in enumerate(tab) if m>>i&1 for j in rr) for m in range(1,63)]
   if min(flow)>=2:shapes.add(tuple(tab))
 orbits=set(cshape(m) for m in shapes)
 return sorted(orbits)
def lift(M):
 # Each split row chooses which target axis gets its bit 0; doubled rows
 # fix the order at source; each destination independently assigns its two
 # incoming source endpoints to indices 2j and 2j+1.
 split=[i for i,w in enumerate(M) if w[0]!=w[1]]
 for bits0 in product(range(2),repeat=len(split)):
  rr=[list(q) for q in M]
  for i,f in zip(split,bits0):
   if f:rr[i]=rr[i][::-1]
  inc=[[] for j in range(6)]
  for i,w in enumerate(rr):
   for j,z in enumerate(w):inc[z].append(2*i+j)
  assert all(len(q)==2 for q in inc)
  for twist in product(range(2),repeat=6):
   p=[0]*12
   for j in range(6):
    for b,t in enumerate(inc[j]):p[t]=2*j+(b^twist[j])
   yield tuple(p)
def symorbs(M):
 aut=[]
 for p in permutations(range(6)):
  if any(tuple(sorted(p[t] for t in w))!=tuple(M[p[i]]) for i,w in enumerate(M)):continue
  for b in product(range(2),repeat=6):aut.append(tuple(2*p[i//2]+((i%2)^b[i//2]) for i in range(12)))
 allp=set(lift(M));orbs=[]
 while allp:
  p=min(allp);o=set()
  for f in aut:
   a=list(range(12))
   for i in range(12):a[f[i]]=f[p[i]]
   o.add(tuple(a))
  assert o<=allp;allp-=o;orbs.append((p,len(o)))
 return orbs
def triH(pi):
 A=[0]*39
 def edge(a,b):
  assert a!=b and not(A[a]>>b&1);A[a]|=1<<b;A[b]|=1<<a
 for a,b in combinations(range(3),2):edge(a,b)
 for q in range(3):
  for i in range(12):
   edge(q,3+12*q+i)
   if i%2==0:edge(3+12*q+i,4+12*q+i)
 for i in range(12):edge(3+i,15+i);edge(15+i,27+i);edge(27+i,3+pi[i])
 return A
def survey():
 M=candidate_shapes();print('shapes-four-doubled',len(M),flush=True)
 for k,t in enumerate(M):
  os=symorbs(t);rr=Counter();ex=[]
  for pi,m in os:
   a=triH(pi);assert eligible(a)
   r,d=gramrank(intmat(a,-1,3,4));rr[r,d in (1,2,4)]+=m
   ex.append((pi,m,r,d))
  print('shape',k,t,'orbits',len(os), 'rank/tab',list(rr.items()),'representatives',ex,flush=True)

M396=((1,2),(3,4),(3,4),(0,5),(0,5),(1,2))
def survey396():
 M=M396;assert min(sum(not(mask>>j&1) for i,p in enumerate(M) if mask>>i&1 for j in p) for mask in range(1,63))>=2
 os=symorbs(M)
 for n,(p,m) in enumerate(os):
  a=triH(p);assert eligible(a);r,d=gramrank(intmat(a,-1,3,4))
  print('396',n,p,'size',m,'rank',r,'disc',d,flush=True)

def matrix(a):return np.array([dots(v,len(a)) for v in a],np.int16)

def fastbank(pi):
 A=triH(pi);n=39;H=matrix(A);I=np.eye(n,dtype=np.int64);K=12*I+2-H-H@H;assert np.min(K)>=0
 pairs=[[v for v in combinations(range(3+12*j,15+12*j),2) if (v[0]-3)//2!=(v[1]-3)//2] for j in range(3)]
 ops=[]
 for s,d,u in [(-9,27,1),(11,44,-2)]:
  T=intmat(A,s,d,u);p=psd_profile(T);assert len(p)==36
  p=np.array(p);op=np.array([i for i in range(n) if i not in p]);D,J=inv(submatrix(T,p));J0=np.zeros((39,39),dtype=object);J0[np.ix_(p,p)]=np.array(J,dtype=object)
  # diagonal gap polynomial alpha + sum linear[p] + sum two[p,q]
  one=J0.sum(1);alpha=(d+u)*D-u*u*one.sum();lf=-2*u*s*one-s*s*J0.diagonal();sq=-2*s*s*J0
  # omitted-column consistency: a mass plus six row contributions
  T=np.array(T,dtype=object);Z=J0@T[:,op]
  ox=u*(Z.sum(0)-D); oz=s*(Z-D*np.eye(n,dtype=int)[:,op])
  ops.append((alpha,lf,sq,ox,oz,u,s,D,J0))
 vals=[];wc=[];qs=[]
 for pair in pairs[0]:
  ix=np.array([pair+b+c for b in pairs[1] for c in pairs[2]],dtype=int)
  ok=np.ones(len(ix),dtype=bool)
  for i,j in combinations(range(6),2):ok &= K[ix[:,i],ix[:,j]]>0
  ix=ix[ok]; v=np.zeros((len(ix),39),np.int16);v[np.arange(len(ix))[:,None],ix]=1;ix=ix[(v@(H+I)<=2).all(1)]
  q=[]
  for a,f,ss,ox,oz,*_ in ops:
   norm=a+f[ix].sum(1)
   for i,j in combinations(range(6),2):norm+=ss[ix[:,i],ix[:,j]]
   mask=(norm>=0)&(oz[ix].sum(1)+ox==0).all(1)
   ix=ix[mask];q=[z[mask] for z in q]+[norm[mask]]
  vals.extend(ix.tolist());qs.extend(zip(*[r.tolist() for r in q]))
 W=np.array(vals,dtype=np.int64);V=np.zeros((len(W),39),dtype=np.int16);V[np.arange(len(W))[:,None],W]=1
 M=intmat(A,-1,3,4);P,_,_=p7(M);r=len(P);dsc=gramrank(M)[1];M0=submatrix(M,P);_,_,uu=p7([r0+[int(i==j) for j in range(r)] for i,r0 in enumerate(M0)])
 J=np.array([u[r:] for u in uu],dtype=np.int16);U=4-V[:,P];Y=U@J%7;nr=(-np.sum(Y*U,axis=1))%7
 return A,H,W,V,np.array(qs,dtype=object),ops,pairs,U,Y,nr,dsc
def conditional(bank,x,px=None):
 A,H,W,V,Q2,ops,pairs,U,Y,nr,dsc=bank;n=len(W)
 # The fixed exterior x has a prescribed contact pair per bank, hence
 # exactly eight far neighbors, after its six already specified old neighbors.
 want=2-V[x]-V[x]@H;assert (want>=0).all() and sum(want)==48
 hits=V@V[x];satY=(V@(H+np.eye(39,dtype=np.int16))>=2)[:,W[x]].any(1)
 ok=(hits<=1)&((V[:,want==0].sum(1))==0)&(~satY)
 idx=np.where(ok)[0]
 # In either exact real projection the Schur Gram on {x,y} must be PSD.
 for k,(_,lf,sq,_,_,unit,scale,dd,J0) in enumerate(ops):
  C=(unit+scale*V[x]).astype(object)@J0
  off=(unit+scale)*dd-unit*C.sum()-scale*C[W[idx]].sum(1)
  idx=idx[off*off<=Q2[x,k]*Q2[idx,k]]
 eps=1 if dsc in (1,2,4) else 3
 norm=lambda xy:(xy[0]*xy[0]+eps*xy[1]*xy[1])%7
 allxy=list(product(range(7),repeat=2));possible=[a for a in allxy if norm(a)==nr[x]]
 if px is None:px=possible[0]
 rr=(3-Y[idx]@U[x])%7; match={}
 for a,b in allxy:match.setdefault((norm((a,b)),(px[0]*a+eps*px[1]*b)%7),[]).append((a,b))
 ss=[];point=[]
 for z,y in enumerate(idx):
  for yy in match.get((nr[y],rr[z]),[]):ss.append(y);point.append(yy)
 return np.array(ss,dtype=np.int32),np.array(point,dtype=np.int16),want,px
def samplebank(uid):
 pi,sz=symorbs(M396)[uid];bank=fastbank(pi);A,H,W,V,Q,ops,pairs,U,Y,nr,d=bank;N=len(W)
 # all complete wing-pair masks are mandatory at multiplicity one.
 hist=Counter(tuple(w[2*b:2*b+2]) for w in W for b in range(3));q=min(hist,key=hist.get);hit=np.where(V[:,q[0]]*V[:,q[1]])[0]
 print('BANK',uid,N,'minport',q,hist[q],flush=True)
 for x in hit[np.linspace(0,len(hit)-1,12,dtype=int)]:
  s,p,b,px=conditional(bank,x);print('ONEFAR',uid,int(x),'word',W[x].tolist(),'norm',int(nr[x]),px,'neighbors',len(set(s)),len(s),'tiny',min(np.count_nonzero(V[s,j]) for j in np.where(b>0)[0]) if len(s) else 0,flush=True)

def pilotstar(uid=5,s=5,ixr=157,start=0,end=100000,batch=1):
 pi,sz=symorbs(M396)[uid];bank=fastbank(pi);A,H,W,V,Q,ops,pairs,U,Y,nr,dsc=bank;n=len(W)
 K=12*np.eye(39,dtype=np.int16)+2-H-H@H
 sv=((s-3)//12);co=s//1
 T=[u for u in bits(A[s]) if u>=3 and (u-3)//12!=sv]
 xx=int(ixr);assert V[xx,s] and sum(V[xx,T])==1
 if V[xx,T[1]]:T=T[::-1]
 t,u=T;zset=np.where((V[:,s]*V[:,u]).astype(bool))[0]
 tail=np.where((V[:,s]*(1-V[:,t])*(1-V[:,u])).astype(bool))[0]
 core=np.array([sum(1<<int(z) for z in w) for w in W],dtype=np.uint64)
 def dotold(i,idx):return (Y[idx]@U[i])%7
 def okwith(i,idx,ee):
  hx=V[idx]@V[i];ok=(hx+ee<=2)&(idx!=i)
  if ee:
   ct=(H+np.eye(39,dtype=np.int16));ok &= ~(np.any((V[idx]@ct)[:,W[i]]>=2,1)) & (V[idx][:,(ct@V[i])>=2].sum(1)==0)
  for j,k in combinations(W[i],2):
   if K[j,k]==1:ok&=~((V[idx,j]==1)&(V[idx,k]==1))
  ids=idx[ok]
  for k,(_,lf,sq,_,_,unit,scale,dd,J0) in enumerate(ops):
   G=(unit+scale*V[i]).astype(object)@J0
   off=(unit+ee*scale)*dd-unit*G.sum()-scale*G[W[ids]].sum(1)
   ids=ids[off*off<=Q[i,k]*Q[ids,k]]
  return ids
 st=time.monotonic()
 zset=okwith(xx,zset,0);tail=okwith(xx,tail,0)
 nx=int(nr[xx]);D=1 if dsc in (1,2,4) else 3
 zw=(4-dotold(xx,zset))%7;gdet=(nx*nr[zset]-zw*zw)%7
 cc=Counter(list(map(int,gdet)));print('star',s,'x',xx,'caps',T,'z',len(zset),'Gdet',cc,'unfixed',len(tail),flush=True)
 zz=zset[np.where(np.isin((D*gdet)%7,[0,1,2,4]))[0]]
 U0=4-np.array(V[:,[int(i) for i in p7(intmat(A,-1,3,4))[0]]],dtype=np.int16)
 assert np.all(U0==U)
 def bm(b):return int.from_bytes(np.packbits(np.asarray(b),bitorder='little').tobytes(),'little')
 def pick8(z):
  va=K[s].copy()-V[xx]-V[z];assert va[s]==8
  aa=tail[(V[tail][:,va==0].sum(1)==0)];aa=okwith(int(z),aa,0)
  # each residue is uniquely fixed by its two scalar products in a nondegenerate span
  nz=int(nr[z]);gz=int((4-Y[z]@U[xx])%7);det=(nx*nz-gz*gz)%7
  ax=(4-dotold(xx,aa))%7;b=(4-dotold(int(z),aa))%7
  if det:
   val=(nz*ax*ax-2*gz*ax*b+nx*b*b)%7
   ii=np.where(val==det*nr[aa]%7)[0];aa=aa[ii];ax=ax[ii];b=b[ii]
   nm=(np.vstack((ax,b)).T@np.array([[nz,-gz],[-gz,nx]],dtype=np.int16))%7
   n0=(nm*pow(det,-1,7))%7;res=np.vstack((ax,b))
  else:
   assert nx!=0
   c0=gz*pow(nx,-1,7)%7;ii=np.where(b==(c0*ax)%7)[0];aa=aa[ii];ax=ax[ii]
   rr=(D*(nx*nr[aa]-ax*ax))%7
   ix,roots=np.where(np.arange(7)[None,:]**2%7==rr[:,None]);aa=aa[ix];ax=ax[ix]
   res=np.vstack((ax,roots)).astype(np.int16)
   n0=(np.vstack((ax,roots*pow(D,-1,7))).T*pow(nx,-1,7)%7).astype(np.int16)
  c=len(aa);slots=[i for i in range(3+12*sv,15+12*sv) if i!=s and va[i]]
  if len(slots)!=8 or any(not V[aa,j].any() for j in slots):return ('slot',c,0)
  # all eight new rows see s but are not near either occupied cap.
  # The old s-star has no cross triangle: exactly eight must pair within the far star.
  counts=V[aa].sum(0)
  if (counts<va).any():return ('count',c,0)
  if not batch:return ('eligible',c,0)
  C=V[aa];G=(4-(Y[aa]@U[aa].T)%7-(n0@res)%7)%7;assert np.all(G==G.T)
  assert np.all(np.diag(G)==4)
  ov=C@C.T;ne=(G==0)&(ov<=2);ed=(G==1)&(ov<=1)
  Kx=K-np.outer(V[xx],V[xx])-np.outer(V[z],V[z]);np.fill_diagonal(Kx,10)
  for i,j in combinations(range(3,39),2):
   if Kx[i,j]<=1:
    cp=np.flatnonzero(C[:,i]*C[:,j])
    if len(cp)>1:ne[np.ix_(cp,cp)]=False;ed[np.ix_(cp,cp)]=False
  sat=(C@(H+np.eye(39,dtype=np.int16))>=2)@C.T>0;ed&=~(sat|sat.T)
  msk=(1<<c)-1;adj=[bm(r) for r in ed];nn=[bm(r) for r in ne];site=[bm(r) for r in C.T];ss=[site[j] for j in slots]
  visits=0;ans=[];seen={}
  def rec(av,ssmask,vv,dep,sol):
   nonlocal visits
   visits+=1
   if dep==4:
    assert not vv.any()
    sel=[xx,int(z)]+[int(aa[u]) for t in sol for u in t]
    aa0=augment(A,[sum(1<<int(p) for p in W[h]) for h in sel],[int(i>=2 and i%2==0 and j==i+1) for i,j in combinations(range(10),2)])
    if not eligible(aa0):return False
    for sc,q,u0 in ((-9,27,1),(11,44,-2)):
     if psd_profile(intmat(aa0,sc,q,u0)) is None:return False
    rank49=gramrank(intmat(aa0,-1,3,4))[0];assert rank49<=38 and (det==0 or rank49==38)
    ans.append(sel);return True
   for j,v0 in enumerate(vv):
    if v0 and (av&site[j]).bit_count()<v0:return False
   choices=min((ss[k]&av for k in bits(ssmask)),key=int.bit_count)
   for a in bits(choices):
    aS=next(i for i in bits(ssmask) if ss[i]>>a&1)
    for b0 in bits(adj[a]&av):
     bS=next((i for i in bits(ssmask) if ss[i]>>b0&1),-1)
     if aS==bS or bS<0:continue
     vv1=vv-C[a]-C[b0]
     if min(vv1)<0:continue
     av1=av&nn[a]&nn[b0]
     for j in np.flatnonzero((vv1==0)&(vv!=0)):av1&=~site[j]
     if rec(av1,ssmask^(1<<aS)^(1<<bS),vv1,dep+1,sol+[(a,b0)]):return True
   return False
  if rec(msk,255,va,0,[]):print('COMPLETE-49',ans,flush=True);return ('held',c,visits)
  return ('dead',c,visits)
 for j,z in enumerate(zz):
  if j<start or j>=end:continue
  a,c,nodes=pick8(int(z));print('zx',j,int(z),a,c,nodes,round(time.monotonic()-st,2),flush=True)
pilotstar(*map(int,sys.argv[1:]))
