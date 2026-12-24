#!/usr/bin/env python3
# All old C8 embeddings and source phases over the entire rooted 99 coordinates.
# Uses exact Python integers and NumPy 2.x; no optimizer. This is a necessary rooted catalogue.
import itertools,collections
C=itertools.combinations
P=range(4,14); pairs=list(C(P,2))
def canonseq(seq):
 mp={};r=[]
 for j in seq:
  if j//2 not in mp:mp[j//2]=(2*len(mp)+4,j%2)
  z,k=mp[j//2];r.append(z+(k^(j%2)))
 return tuple(r)
def order(s):return itertools.product(*((z,z[::-1])for z in s))
def cmin(s):return min(canonseq(sum(z,()))for z in order(s))
def hist(s):return tuple(sum(u.count(q)for u in s)for q in P)
S=collections.defaultdict(list);Pset=set()
for a in pairs:
 for b in pairs:
  for c in pairs:
   if c[0]//2==c[1]//2:continue
   z=(a,b,c);k=hist(z)
   if max(k)>2:continue
   S[k].append(z);Pset.add(cmin(z))
print('all positive shapes',sum(map(len,S.values())),'histograms',len(S),'positive orbits',len(Pset),'raw negative mates',sum(len(S[hist((a[:2],a[2:4],a[4:]))])for a in Pset),flush=True)
R=list(k for k in C(range(14),2)if k[0]//2!=k[1]//2); rb={k:1<<i for i,k in enumerate(R)}
def B(x,y):return rb[min(x,y),max(x,y)]
def mask(m):return sum(B(x,y)for x,y in m)
def histp(mask0,u):return sum(bool(mask0&B(j,u))for j in range(14)if j//2!=u//2)
nearR=[sum(B(j,u)for j in range(14)if j//2!=u//2)for u in range(14)]
def dm(SG,T,mt):
 ideal=mask(C(SG,2));a,b=mt
 z=[]
 if a//2!=b//2:z.append((ideal|B(a,b),1))
 for i,j in C(SG,2):
  for k,l in ((a,b),(b,a)) if a!=b else ((a,b),):
   z.append(((ideal^B(i,j))|B(i,k)|B(j,l),0))
 return z
def phase(gp,gn):
 # f near +0,2; -1,3
 A=[0,2]+list(gp);M0=[1,3]+list(gn);T=sorted(set(range(14))-set(A)-set(M0))
 Gp=nearR[gp[0]]|nearR[gp[1]]
 Gn=nearR[gn[0]]|nearR[gn[1]]
 cp=B(*gn);cn=B(*gp)
 return gp,gn,Gp,Gn,cp,cn,[(dm(M0,T,mt),dm(A,T,mt))for mt in itertools.combinations_with_replacement(T,2)]
PH=[]
for aa,bb in C(range(2,7),2):
 for i,j in itertools.product(range(2),repeat=2):
  gp=(2*aa+i,2*bb+j);PH.append(phase(gp,tuple(x^1 for x in gp)))
def old(p,n):
 fp=B(1,3)|B(*p[2])|sum(B(i,j)for i,row in zip([1,3],p)for j in row)
 fn=B(0,2)|B(*n[2])|sum(B(i,j)for i,row in zip([0,2],n)for j in row)
 return fp,fn
def test(fp,fn,Q):
 gp,gn,Gp,Gn,cp,cn,msets=Q
 if fp&cp or fn&cn:return
 mustp=cp if not cp&fn else 0;mustn=cn if not cn&fp else 0
 for AP,AM in msets:
  PS=[(v,t,(v&fp).bit_count())for v,t in AP if not(v&fn or (v&~fp)&Gp or (fp&~v)&Gn or mustp&~v or (cn&fp)&v)]
  if not PS:continue
  MS=[(v,t,(v&fn).bit_count())for v,t in AM if not(v&fp or (v&~fn)&Gn or (fn&~v)&Gp or mustn&~v or (cp&fn)&v)]
  for v,t,a in PS:
   for w,u,b in MS:
    if t+u>1 or a+b!=7:continue
    gpos=(v&~fp)|(fn&~w);gneg=(w&~fn)|(fp&~v)
    assert gpos.bit_count()==gneg.bit_count()==6
    if any((gpos&nearR[k]).bit_count()>2 for k in range(14)if k not in gp+gn):continue
    yield v,w,gpos,gneg
 return
M=[53,77,83,106,154,166,169,212]
X=[[v>>i&1 for v in M]for i in range(8)]
def ends(i,j,rev=False):
 x=list(zip(*X)) if rev else X
 return [v for v in range(8) if x[i][v] and x[j][v]]
def spareR(a,b,c,d,rev):
 x=list(zip(*X)) if rev else X
 grp=collections.defaultdict(list)
 for i in range(8):
  if i in (a,b):continue
  grp[x[i][c],x[i][d]].append(i)
 assert [len(grp[k])for k in [(1,1),(1,0),(0,1),(0,0)]]==[1,2,2,1]
 for k,l in itertools.product(itertools.permutations(grp[1,0]),itertools.permutations(grp[0,1])):
  yield (a,b,grp[1,1][0],*k,*l,grp[0,0][0])
CORE=set();MPs=collections.defaultdict(list)
for a in [0]:
 for b in range(8):
  if a==b or len(ends(a,b))!=1:continue
  for c,d in itertools.permutations(range(8),2):
   if [X[a][c],X[a][d],X[b][c],X[b][d]]!=[1,0,0,1] or len(ends(c,d,True))!=1:continue
   for aa,bb in itertools.product(spareR(a,b,c,d,False),spareR(c,d,a,b,True)):
    co=tuple(sum(X[i][j]<<k for k,j in enumerate(bb)) for i in aa);CORE.add(co);MPs[co].append((aa,bb))
print('C8 physical core matrices up to F+ transitivity',len(CORE),flush=True)
from functools import cache
CC=sorted(CORE);NC=len(CC);ALL=(1<<NC)-1
Cmat=[]
for c in CC:
 co=list(c)+[sum(((v>>j)&1)<<i for i,v in enumerate(c))for j in range(8)]
 Cmat.append(co)
@cache
def maskrule(i,J,relation,k):
 def fn(deg):return deg==k if relation==0 else deg>=k if relation==1 else deg<=k
 return sum((1<<m)for m,co in enumerate(Cmat)if fn((co[i]&J).bit_count()))
@cache
def defpair(t,i,j):
 return sum(1<<m for m,co in enumerate(Cmat) if (co[i+8*t]&co[j+8*t]).bit_count()==1)
@cache
def edges(ij,jj):
 i,k=ij;j,l=jj
 return sum(1<<m for m,co in enumerate(Cmat) if (co[i]&((1<<j)|(1<<l))).bit_count()<=1 and (co[k]&((1<<j)|(1<<l))).bit_count()<=1 and (co[j+8]&((1<<i)|(1<<k))).bit_count()<=1 and (co[l+8]&((1<<i)|(1<<k))).bit_count()<=1)
def inds(q):
 while q:
  z=q&-q;yield z.bit_length()-1;q-=z
@cache
def oldlab(gp,S):
 a,b=gp;k=a^1;l=b^1
 ff=list(inds(S))
 br=lambda z,t:z in R[t]
 c=[t for t in ff if br(k,t)and br(l,t)];a1=[t for t in ff if br(k,t)and not br(l,t)];b1=[t for t in ff if br(l,t)and not br(k,t)];u=[t for t in ff if not br(k,t) and not br(l,t)]
 assert len(c)==len(u)==1 and len(a1)==len(b1)==2
 return (a,b)+tuple(14+t for t in c+a1+b1+u)
@cache
def getcm(gp,gn,sp,sn):
 L=oldlab(gp,sp)+oldlab(gn,sn);k0=ALL
 for j in range(14):
  if j in gp+gn:continue
  a=[i for i in range(2,8)if (1<<(L[i]-14))&nearR[j]]
  b=[i for i in range(2,8)if (1<<(L[i+8]-14))&nearR[j]]
  if len(a)!=2:continue
  if len(b)!=2:return L,0
  k0&=defpair(0,*a)&defpair(1,*b)&edges(tuple(a),tuple(b))
 return L,k0
nb=lambda v: ((1<<(v^1))|(nearR[v]<<14)) if v<14 else sum(1<<t for t in R[v-14])
Nbb=[nb(v) for v in range(98)]
def validcouple(A,cm,GP,GN,jp,jn):
 # host bitsets of g near +- and J defined on host
 jmask=jp|jn
 J=[sum((1<<i)for i in range(8)if (1<<A[i+8*sd])&jmask)for sd in (0,1)]
 assert sum(q.bit_count()for q in J)==5
 for i,la in enumerate(A):
  om=J[1-i//8];ng=GN if i<8 else GP
  if (1<<la)&jmask:
   # g opposite sign:  opposite-neighbors in J + near G same original f sign <=4
   other=(GP if i<8 else GN)&Nbb[la]
   if other: cm&=maskrule(i,om,2,4-other.bit_count())
  else:
   cm&=maskrule(i,om,2,2)
   # private: g-old opposite sign neighbors from its near positions demanded
   lo=(ng&Nbb[la]).bit_count()
   if lo: cm&=maskrule(i,om,1,lo) if lo==1 else maskrule(i,om,0,lo)
  if not cm:return 0
 return cm
@cache
def edgeflag(i,j):
 return sum(1<<m for m,c in enumerate(CC)if c[i]>>j&1)
@cache
def sparse_edges(Jpairs,cm):
 # group masks by on/off states of  edges between the J vertices
 K={0:cm}
 for t,(i,j) in enumerate(Jpairs):
  f=edgeflag(i,j);Q={}
  for z,m in K.items():
   if m&f:Q[z|(1<<t)]=m&f
   if m&~f:Q[z]=m&~f
  K=Q
 return K

@cache
def ipair(L):
 h={}
 for t in [98]+list(range(14)):
  if t in L:continue
  st = (1<<14)-1 if t==98 else Nbb[t]
  for sd in (0,1):
   ix=tuple(i for i in range(8)if (1<<L[i+8*sd])&st)
   if len(ix)==2:
    assert (sd,ix)not in h
    h[sd,ix]=t
 return h
@cache
def hkind(k,jp,jn):
 JJ=(jp,jn);results=[];old=set()
 for q in range(16):
  sd=q//8
  if JJ[sd]>>(q%8)&1:continue
  z=Cmat[k][q]&JJ[1-sd]
  if z.bit_count()!=2:continue
  key=(sd,z)
  if key in old:return None
  old.add(key);results.append((sd,q,tuple(inds(z))))
 return tuple(results)
@cache
def possdef(s,allowed,need):
 if need&~allowed or need.bit_count()>2:return 0
 full=0
 for i,j in C(list(inds(allowed)),2):
  if not need&~((1<<i)|(1<<j)):full|=defpair(s,i,j)
 return full
def passold(A,T,k,jA,jT):
 z=hkind(k,*jT);know=ipair(A);m=ALL
 if z is None:return 0
 for s,index,ij in z:
  d=s;pid=tuple(sorted(A.index(T[k1+(1-s)*8])-8*d for k1 in ij));u=T[index]
  assert all(0<=a<8 for a in pid)
  if (s,pid)in know and know[s,pid]!=u:return 0
  m&=defpair(s,*pid)
  if not m:return 0
  # On the other shore every neighbor is private to A, and near incidences fixed.
  # Root u is private to T and cannot coincide with any member of A.
  o=1-s;need=0;allowed=255^jA[o]
  for i in (0,1):
   if Nbb[u]&(1<<A[8*o+i]):need|=1<<i
   else:allowed&=~(1<<i)
  m&=possdef(o,allowed,need)
  if not m:return 0
 return m
def paired(A,B,F,G,jp,jn):
 jA=tuple(sum(1<<i for i in range(8)if z&(1<<A[8*s+i]))for s,z in enumerate([jp,jn]))
 jB=tuple(sum(1<<i for i in range(8)if z&(1<<B[8*s+i]))for s,z in enumerate([jn,jp]))
 flags=0;G2={}
 for j in inds(G):
  mask=passold(A,B,j,jA,jB)&F
  if mask:G2[mask]=G2.get(mask,0)|(1<<j)
 for allowF,whichG in G2.items():
  for i in inds(allowF&~flags):
   if passold(B,A,i,jB,jA)&whichG:flags|=1<<i
 return flags
import sys
import json,zlib,base64


from functools import lru_cache
@lru_cache(maxsize=32)
def prep(L,G):
 # Cache only small root-specific C8 embeddings for this pair; avoid global caches of all 34×34 matrices.
 s=L[:8],L[8:],G[:8],G[8:];ab,an,bp,bn=map(set,s);dp=(ab-bn)|(bp-an);dn=(an-bp)|(bn-ab)
 V=tuple(range(14))+(98,)+tuple(sorted((ab|an|bp|bn)-set(range(14))));ix={v:i for i,v in enumerate(V)};n=len(V)
 sh=lambda z:sum(1<<ix[x]for x in z)
 Pd=sh(dp);Nd=sh(dn);ss=tuple(map(sh,(ab,an,bp,bn)))+(Pd,Nd)
 near0=[]
 for v in V:
  if v==98:near0.append(16383)
  elif v<14:near0.append((1<<(v^1))|(1<<14)|sum(1<<ix[u]for u in V[15:]if v in R[u-14]))
  else:near0.append(sum(1<<u for u in R[v-14]))
 # Unknown edges only occur among unequal-sign different owners on far stations.
 A=[ix[v]for v in L];B=[ix[v]for v in G];ia={v:i for i,v in enumerate(A)};ib={v:i for i,v in enumerate(B)}
 un=[];p2=[]
 for i in range(n):
  side=Pd if Nd>>i&1 else Nd if Pd>>i&1 else 0
  if i<15 or not side:continue
  ul=tuple(j for j in range(i+1,n)if side>>j&1 and not(i in ia and j in ia or i in ib and j in ib))
  if ul:un.append((i,ul))
  p2.append(i)
 # Fiber intersection edges need to agree. Handled already in edgeloop. Within D no same-shore edge is possible
 # if it lies inside either source, because its sign is the source sign at every D-private site.
 @cache
 def c0(h,k):
  K,A0=(ia,A) if h==0 else (ib,B)
  out=[]
  for i in range(n):
   if i not in K:out.append(0);continue
   z=K[i];h0=z//8;rv=Cmat[k][z]
   out.append(sum(1<<A0[8*(1-h0)+x]for x in inds(rv)))
  return out
 return V,ss,n,near0,un,p2,c0
def rootfields(L,G,kf,kg):
 V,ss,n,nr,un,p2,c0=prep(L,G);Pd,Nd=ss[-2:]
 E=[a|b|c for a,b,c in zip(nr,c0(0,kf),c0(1,kg))]
 # The common J faces were checked; own signs already enforce D independence.
 if any((E[i]&E[j]).bit_count()>2-(E[i]>>j&1)for i in range(15,n)for j in range(i)):return
 rem=[4-(E[i]&(Nd if Pd>>i&1 else Pd)).bit_count() if i in p2 else 0 for i in range(n)]
 if min(rem)<0:return
 knownu=[sum(1 for i,l in un if k in l)+sum(len(l)for i,l in un if i==k)for k in range(n)]
 if any(z>k for z,k in zip(rem,knownu)):return
 def dfs(idx):
  if idx==len(un):
   if not any(rem):yield V,tuple(E),ss
   return
  i,cols=un[idx];nr=rem[i]
  if nr<0 or nr>len(cols):return
  for j in cols:knownu[j]-=1
  force=tuple(j for j in cols if rem[j]>knownu[j]);free=tuple(j for j in cols if rem[j]>0 and j not in force)
  cnt=nr-len(force)
  if 0<=cnt<=len(free):
   for t in C(free,cnt):
    add=force+t;bits=sum(1<<j for j in add);E[i]|=bits;rem[i]-=nr
    for j in add:E[j]|=1<<i;rem[j]-=1
    if all((E[h]&E[k]).bit_count()<=2-(E[h]>>k&1)for h in (i,)+add for k in range(n)if h!=k):
     yield from dfs(idx+1)
    for j in add:E[j]^=1<<i;rem[j]+=1
    E[i]^=bits;rem[i]+=nr
  for j in cols:knownu[j]+=1
 yield from dfs(0)
def edgeloop(fp,fn,L,Lg,pr,jn,cmo,cg):
 jA=tuple(sum(1<<i for i in range(8)if z&(1<<L[8*sd+i]))for sd,z in enumerate([pr,jn]))
 jB=tuple(sum(1<<i for i in range(8)if z&(1<<Lg[8*sd+i]))for sd,z in enumerate([jn,pr]))
 psh=tuple(inds(pr));nsh=tuple(inds(jn))
 ff=tuple((L.index(i),L.index(j)-8)for i in psh for j in nsh);gg=tuple((Lg.index(j),Lg.index(i)-8)for i in psh for j in nsh)
 a,b=sparse_edges(ff,cmo),sparse_edges(gg,cg)
 for k in a.keys()&b.keys():
  for kg in inds(b[k]):
   m=passold(L,Lg,kg,jA,jB)&a[k]
   for kf in inds(m):
    if passold(Lg,L,kf,jB,jA)&(1<<kg):
     yield kf,kg


from functools import lru_cache
from itertools import permutations,product

import numpy as np
@cache
def totalmap(near):
 a=[0]*99
 for i,co in enumerate(near):a[co]=2*i;a[co^1]=2*i+1
 for k,(x,y)in enumerate(R):a[14+k]=14+B(a[x],a[y]).bit_length()-1
 a[98]=98;return tuple(a)
GRS=[]
CASES=((0,1,2,3),(1,0,3,2),(2,3,0,1),(3,2,1,0))
FQ=((0,2),(1,3),(4,6),(5,7))
for a,b,c,d in CASES:
 GRS.append(np.array([totalmap(x+y+tuple(v^e for v,e in zip(z,k)))for x in permutations(FQ[a])for y in permutations(FQ[c])for z in permutations((8,10,12))for k in product(range(2),repeat=3)],dtype=np.int16))
@lru_cache(None)
def canonicalizers(V,S):
 raw=[tuple(V[i]for i in inds(z))for z in S[:4]]
 A1=tuple(sorted(v for v in raw[0]if v<14));A2=tuple(sorted(v for v in raw[2]if v<14))
 ex=tuple(i for i in range(0,14,2)if i//2 not in [q//2 for q in A1+A2])
 base=totalmap(A1+A2+ex);BB=np.array([[base[x]for x in a]for a in raw],dtype=np.int16)
 data=[]
 for z,(a,b,c,d) in enumerate(CASES):
  ar=GRS[z][:,BB[[a,b,c,d]]]
  lo=np.bitwise_or.reduce(np.left_shift(np.uint64(1),ar.astype(np.uint64)),axis=2)
  hi=np.bitwise_or.reduce(np.left_shift(np.uint64(1),(ar-64).astype(np.uint64)),axis=2)
  data.append(np.stack((hi,lo),axis=2).reshape(192,8))
 vs=np.concatenate(data)
 for ii in range(8):
  if ii==0:mask=np.ones(768,bool)
  vmin=vs[mask,ii].min();mask&=(vs[:,ii]==vmin)
 ti=np.where(mask)[0];v=vs[ti[0]]
 word0=tuple(int(v[2*j])<<64 |int(v[2*j+1])for j in range(4));opts=set()
 A=tuple(range(14))+(98,)+tuple(sorted({i for w in word0 for i in inds(w) if i>=14}))
 AI={v:i for i,v in enumerate(A)}
 for z in ti:
  o=GRS[z//192][z%192];opts.add(tuple(AI[int(o[base[v]])]for v in V))
 sx=tuple(sum(1<<AI[i] for i in inds(w))for w in word0)
 return A,sx+((sx[0]&~sx[3])|(sx[2]&~sx[1]),(sx[1]&~sx[2])|(sx[3]&~sx[0])),tuple(opts)
def canboard(V,ad,ss):
 A,T,opts=canonicalizers(V,ss)
 best=None
 for p in opts:
  em=0
  for i in range(15,len(V)):
   h=p[i]-15;adj=ad[i]>>15
   for j in inds(adj&((1<<(i-15))-1)):
    m=p[j+15]-15;u,v=max(h,m),min(h,m);em|=1<<(u*(u-1)//2+v)
  if best is None or em<best:best=em
 return (A,T,best)
def uncan(key):
 V,ss,m=key;n=len(V);ad=[]
 for v in V:
  if v==98:ad.append(16383)
  elif v<14:ad.append((1<<(v^1))|(1<<14)|sum(1<<j for j,u in enumerate(V[15:],15)if v in R[u-14]))
  else:ad.append(sum(1<<i for i in R[v-14]))
 for i,j in C(range(n-15),2):
  if m>>(j*(j-1)//2+i)&1:ad[i+15]|=1<<(j+15);ad[j+15]|=1<<(i+15)
 return V,tuple(ad),ss

from time import monotonic
cnt=collections.Counter();cases={};tt=monotonic()
for ind,ss in enumerate(sorted(Pset)):
 if not int(sys.argv[1])<=ind<int(sys.argv[2]):continue
 pos=(ss[:2],ss[2:4],ss[4:])
 for neg in S[hist(pos)]:
  fp,fn=old(pos,neg)
  if fp&fn:continue
  L,cm=getcm((0,2),(1,3),fp,fn)
  if not cm:continue
  vvs=[]
  for q in PH:
   gp,gn=q[:2];GP=sum(1<<u for u in gp);GN=sum(1<<u for u in gn)
   for v,w,gpos,gneg in test(fp,fn,q):
    jp=(fp&~v)<<14;jn=(fn&~w)<<14
    cmo=validcouple(L,cm,GP,GN,jp,jn)
    if not cmo:continue
    Lg,cg=getcm(gp,gn,gpos,gneg)
    if not cg:continue
    cg=validcouple(Lg,cg,5,10,jn,jp)
    if not cg:continue

    for kf,kg in edgeloop(fp,fn,L,Lg,jp,jn,cmo,cg):
     cnt['pair']+=1
     for V,ad,ssg in rootfields(L,Lg,kf,kg):
      cnt['glue']+=1;cases[canboard(V,ad,ssg)]=1
 if True:print('root',ind,cnt,len(cases),round(monotonic()-tt,1),flush=True)
print('all old source pairs',cnt,len(cases),flush=True)

import numpy as np
import json,zlib,base64
# The certificate replays exact signed prices over all possible exterior columns.
@lru_cache(maxsize=16)
def columns_base(V,ss):
 n=len(V);m=n-15;rem=V[15:];full=np.arange(1<<m,dtype=np.uint64)
 cs=[np.bitwise_count(full&np.uint64(x>>15)).astype(np.int16)for x in ss]
 keep=np.full(len(full),True)
 for j,x in enumerate(cs):keep&=x<=(2 if j<4 else 4)
 bs=full[keep];cs=[x[keep]for x in cs]
 neararray=[(1<<(v^1))|(1<<14)|sum(1<<j for j,u in enumerate(rem,15)if v in R[u-14])for v in range(14)]
 out=[];sid=[]
 for k,pr in enumerate(R):
  if k+14 in rem:continue
  h=sum(1<<i for i in pr);t0=[(x&h).bit_count() for x in ss]
  ok=np.full(len(bs),True)
  for j in range(0,6,2):
   ok&=(cs[j]+t0[j])==(cs[j+1]+t0[j+1]);ok&=(cs[j]+t0[j])<=(2 if j<4 else 4)
  d=(bs[ok]<<np.uint64(15))|np.uint64(h)
  for i,z in enumerate(neararray):d=d[np.bitwise_count(d&np.uint64(z))<=(2-(h>>i&1))]
  out.append(d);sid.extend([len(out)-1]*len(d))
 return np.concatenate(out),np.array(sid,np.int16),len(out)
@lru_cache(maxsize=1)
def pairindex(n): 
 pairs=tuple((i,j)for i in range(n)for j in range(i,n))
 rm=np.array([(1<<i)|(1<<j)for i,j in pairs],np.uint64)
 return pairs,rm
def win(columns,rows,prices,b,start,ng):
 # rows gives positive/negative weights on pair incidences.
 if not prices:return 0
 cost=np.zeros(len(columns),np.int32);tot=0
 assert sum(abs(v)for v in prices.values())<1000000
 for i,w in prices.items(): 
  r=rows[i];cost+=int(w)*((columns&r)==r).astype(np.int32);tot+=int(w)*b[i]
 return int(np.minimum.reduceat(cost,start).sum()-tot)
def verify(V,ad,ss,price=None,ret=False,trim=None):
 n=len(V);Z,g,ng=columns_base(V,ss);ps,rm=pairindex(n);b=[];ban=[0]*n
 for i,j in ps:
  v=14-ad[i].bit_count()if i==j else 2-(ad[i]>>j&1)-(ad[i]&ad[j]).bit_count()
  assert v>=0;b.append(v)
  if not v:ban[i]|=1<<j;ban[j]|=1<<i
 sel=np.ones(len(Z),bool)
 for i in range(n):
  Zi=(Z>>np.uint64(i))&np.uint64(1)
  if i>=15:sel&=np.bitwise_count(Z&np.uint64(ad[i]))+Zi<=2
  if ban[i]:sel&=(Zi==0)|((Z&np.uint64(ban[i]))==0)
 zz=Z[sel];gg=g[sel]
 if trim is not None:zz,gg=trim(zz,gg)
 sizes=np.bincount(gg,minlength=ng)

 if ret:return zz,gg,ng,sizes
 if isinstance(price,list):
  assert price[0]=='empty' and len(price)==2 and 0<=price[1]<ng and not sizes[price[1]]
  return 0,len(zz)
 assert min(sizes)>0 and all(int(i)in range(len(b))and type(w)is int for i,w in price.items())
 assert all(isinstance(i,str)and str(int(i))==i for i in price)
 st=np.r_[0,np.cumsum(sizes)[:-1]];gap=win(zz,rm,{int(i):w for i,w in price.items()},b,st,ng)
 assert gap>0
 return gap,len(zz)
I=inds;cmask=lambda xx:sum(1<<i for i in xx)
from itertools import permutations as perm
def highword(code,a,b):
 return (code&a,code&b)
def hdeck(V,ad,ss,Z,g):
 HOld=[];Ds=[];masks=[]
 n=len(V);H=[]
 for a,b in ((ss[0],ss[1]),(ss[2],ss[3])):
  N=set()
  for i,ai in enumerate(ad):
   if (a|b)>>i&1:continue
   if (ai&a).bit_count()==2:
    assert (ai&b).bit_count()==2
    N.add(i)
  H.append(N);oh=cmask(N)
  fixed=[highword(ad[i],a,b)for i in N];aa={i for i,j in fixed};bb={j for i,j in fixed}
  assert len(aa)==len(bb)==len(N)
  old=list(set((int(x)&a,int(x)&b) for x in Z if (int(x)&a).bit_count()==2))
  allow={(i,j)for i,j in old if i not in aa and j not in bb}
  def defec(s1,s2):
   return {((1<<i)|(1<<j)) for i,j in C(list(I(s1)),2)if (ad[i]&ad[j]&s2).bit_count()==1}
  V1=sorted(defec(a,b)-aa);V2=sorted(defec(b,a)-bb)
  assert len(V1)==len(V2)==8-len(N)
  candidates=[]
  for ord0 in perm(V2):
   edge=tuple(zip(V1,ord0))
   if all(v in allow for v in edge):candidates.append(edge)
  Ds.append(candidates)
  masks.append((a,b))
 return H,Ds,masks
def gettrim(V,ad,ss,p,q):
 mats=[]
 for tr,(a,b)in zip((p,q),[(ss[0],ss[1]),(ss[2],ss[3])]):
  allow={i|j for i,j in tr}
  old=cmask(i for i,x in enumerate(ad)if not((a|b)>>i&1)and(x&a).bit_count()==2)
  eh=sum((ad[i]&old).bit_count()for i in I(old))//2
  mats.append((a|b,a,allow,old,eh))
 def tt(Z,gg):
  ok=np.ones(len(Z),bool)
  for s,a,d,hh,e in mats:
   hh=np.uint64(hh);keep=(np.bitwise_count(Z&np.uint64(a))!=2)
   c=np.logical_or.reduce([Z&np.uint64(s)==np.uint64(t)for t in d]) if d else np.zeros(len(Z),bool)
   ok&=keep|(c&(np.bitwise_count(Z&hh)<=1-e))
  return Z[ok],gg[ok]
 return tt

from pathlib import Path
import hashlib
# argv: first front, one-past-last front, prices.b85
blob=Path(sys.argv[3]).read_text().strip();data=json.loads(zlib.decompress(base64.b85decode(blob)))
assert len(data)==len(cases)
fixes={} if len(sys.argv)==4 else json.loads(zlib.decompress(base64.b85decode(Path(sys.argv[4]).read_text().strip())))
assert set(fixes)==(set()if sys.argv[1]=='0'else {'439','641'})
expected={(0,50):(199069,20310,2279),(50,97):(539295,48790,3166)}
old,gl,sz=expected[int(sys.argv[1]),int(sys.argv[2])]
assert (old,gl)==(cnt['pair'],cnt['glue']) and (sz<0 or sz==len(cases))
gaps=collections.Counter();columns=[];refined=collections.Counter()
for j,k in enumerate(sorted(cases)):
 V,ad,ss=uncan(k)
 if str(j)in fixes:
  assert isinstance(data[j],list)and data[j][0]=='hold'
  sd,arr=fixes[str(j)];assert sd in(0,1)
  Z,g,ng,sz=verify(V,ad,ss,ret=True);H,Ds,_=hdeck(V,ad,ss,Z,g)
  assert len(arr)==len(Ds[sd]);menu=sorted(set(v for d in Ds[1-sd]for v in d));refined['cases']+=1
  for sig,rr in zip(Ds[sd],arr):
   nested=isinstance(rr,list)and rr[0]=='otherdeck'
   if nested:assert len(rr[1])==len(Ds[1-sd])
   for sig2,rec in zip(Ds[1-sd] if nested else [menu],rr[1]if nested else[rr]):
    tr=gettrim(V,ad,ss,*( (sig,sig2)if sd==0 else(sig2,sig) ))
    margin,c=verify(V,ad,ss,rec,trim=tr);gaps[margin]+=1;columns.append(c);refined['leaves']+=1
 else:
  g,c=verify(V,ad,ss,data[j]);gaps[g]+=1;columns.append(c)
 if (j+1)%500==0:print('verified',j+1,'of',len(cases),flush=True)
print('PASS',len(data),'true rooted candidates; empty-bucket certificates',gaps[0],'strict positive-gap certificates',sum(gaps.values())-gaps[0],'gap histogram',sorted(gaps.items()),'column range',min(columns),max(columns),'fixed cases and branches',dict(refined))
