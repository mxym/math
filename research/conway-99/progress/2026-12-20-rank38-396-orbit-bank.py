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

def graph_sym(pi):
 n=12;P=tuple(pi);Q=tuple(range(12));inv=tuple(P.index(i) for i in Q)
 touch={(0,1):Q,(1,0):Q,(1,2):Q,(2,1):Q,(2,0):P,(0,2):inv}
 for a in permutations(range(3)):
  t01,t12,t20=[touch[a[j],a[(j+1)%3]] for j in range(3)]
  for p in permutations(range(6)):
   for e in product(range(2),repeat=6):
    f=tuple(2*p[i//2]+((i&1)^e[i//2]) for i in Q);g=tuple(t01[i] for i in f);h=tuple(t12[i] for i in g)
    if any((g[i]^1)!=g[i^1] or (h[i]^1)!=h[i^1] or t20[h[i]]!=f[P[i]] for i in Q):continue
    yield tuple(a)+tuple(3+12*a[j]+i for j,T in enumerate([f,g,h]) for i in T)

def exportstar(s,orb):
 import json
 pi,orbit_size=symorbs(M396)[orb];bank=fastbank(pi);A,H,W,V,Q,ops,pairs,U,Y,nr,dsc=bank;p=p7(intmat(A,-1,3,4))[0]
 ois=symorbs(M396);assert len(ois)==7 and sum(m for _,m in ois)==4096 and ois[orb]==(pi,orbit_size)
 rank,disc=gramrank(intmat(A,-1,3,4));assert rank in (35,36)
 idx=np.flatnonzero(V[:,s]);w=W[idx];v=V[idx];y=Y[idx];n=len(idx);wide=np.zeros((n,39),dtype=int);wide[:,p]=y
 K=(12*np.eye(39,dtype=np.int16)+2-H-H@H)[s]
 def enc(q):
  ret=[[],[]]
  for v0 in q:
   m=sum(1<<int(i) for i in np.flatnonzero(v0));ret[0].append(m%2**32);ret[1].append(m//2**32)
  return ret
 cap=[u for u in bits(A[s]) if u>=3 and (u-3)//12!=(s-3)//12]; assert len(cap)==2 and H[cap[0],cap[1]]==0 and K[cap[0]]==K[cap[1]]==1
 assert not np.any(V[idx,cap[0]]*V[idx,cap[1]])
 oneK=(K==1)
 data={'s':s,'caps':cap,'idx':idx.tolist(),'w':w.tolist(),'nr':nr[idx].tolist(),'K':K.tolist(),'Y':wide.tolist(),'base':(4*y.sum(1)%7).tolist(),
    'mask':enc(v),'sat':enc(v@(H+np.eye(39,dtype=int))>=2),'one':enc(np.array([oneK.astype(int)])),'forms':[]}
 for k,(_,lf,sq,_,_,unit,sc,dd,J0) in enumerate(ops):
  # Pair off = (unit+e*sc)dd -unit * sum(t_i)-sc*sum t_i[contact(j)], t_i=(unit+sc v_i)J0.
  # Quantize outwards with at most 7 units of uncertainty upon summing 7 terms.
  t=(unit+sc*v).astype(object)@J0;z0=dd*unit-unit*t.sum(1);z1=z0+dd*sc;lin=-sc*t;qs=Q[idx,k]
  bw=max(max(abs(int(a)).bit_length() for a in ar.flat) for ar in (z0,z1,lin,qs));S=1<<max(0,bw-18)
  data['forms'].append({'z0':(z0//S).astype(int).tolist(),'z1':(z1//S).astype(int).tolist(),'f':(lin//S).astype(int).tolist(),'q':((qs+S-1)//S).astype(int).tolist(),'eps':0 if S==1 else 7})
 capmin=min(cap,key=lambda z:int(V[:,z]@V[:,s].astype(np.int64)))
 group=[f for f in graph_sym(pi) if {f[s],f[capmin]}=={s,capmin}]
 assert group
 mp={tuple(z):i for i,z in enumerate(W)};tt=set(np.flatnonzero(V[:,s]*V[:,capmin]).tolist());oc=[]
 while tt:
  u=min(tt);o={mp[tuple(sorted(f[y] for y in W[u]))] for f in group};assert o<=tt;tt-=o;oc.append((u,len(o)))
 assert sum(k for _,k in oc)==int(V[:,capmin]@V[:,s].astype(np.int64))
 od=3*np.eye(39,dtype=np.int64)-H+4;rest=[i for i in range(39) if i not in p];beta=(4-v[:,rest]-y@od[np.ix_(p,rest)])%7
 bp=[] # one more old dependency at rank 35; no isotropic Gram pivot is assumed
 for col in range(len(rest)):
  if np.any(beta[:,col]):bp=[col];break
 if bp:
  a=beta[:,bp[0]];q=next(int(j) for j in np.flatnonzero(a));assert np.array_equal(beta%7,(a[:,None]*pow(int(a[q]),-1,7)*beta[q,:])%7)
 data['old_extra']=beta[:,bp[0]].tolist() if bp else [0]*len(v)
 data['rank']=rank;data['disc']=disc;data['orb']=orb;data['pi']=pi;data['orbit_size']=orbit_size
 if orb in (0,3):assert len(oc)=={0:623,3:620}[orb] and sum(k for _,k in oc)=={0:1214,3:1215}[orb]
 data['classes']=oc;data['capmin']=capmin
 print(json.dumps(data,separators=(',',':')))
exportstar(5,int(sys.argv[1]))
