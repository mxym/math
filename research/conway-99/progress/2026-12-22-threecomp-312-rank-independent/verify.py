"""Exact 45-site Seidel rank and real Gram check for the three 35-site Conway templates.
Python 3 + NumPy (integer arrays for batching); no symbolic or numeric solver.
"""
import itertools as it
from itertools import product,combinations
import numpy as np
if not hasattr(np, "bitwise_count"):
    # NumPy <2 fallback, exact Hamming weights on nonnegative int64 arrays.
    def _pop(x):
        x=np.ascontiguousarray(x,dtype=np.uint64)
        return np.array([i.bit_count() for i in range(256)],dtype=np.uint8)[x.view(np.uint8).reshape(x.shape+(8,))].sum(axis=-1)
    np.bitwise_count=_pop
GR={"114":[[11,[[0,3],[0,4],[0,6],[6,5],[1,7],[7,3],[1,8],[8,4],[1,5],[2,9],[9,3],[2,10],[10,4],[2,5]],[1,1,1,2,2,2,0,0,0,0,0]],[12,[[0,4],[4,5],[5,1],[0,6],[6,7],[7,1],[0,2],[0,8],[8,3],[1,9],[9,2],[1,3],[2,10],[10,11],[11,3]],[3,3,1,2,0,0,0,0,0,0,0,0]],[12,[[0,5],[0,6],[0,8],[8,7],[1,4],[1,9],[9,6],[1,7],[2,3],[2,10],[10,5],[2,7],[3,11],[11,4],[3,6],[4,5]],[2,2,1,1,1,1,2,2,0,0,0,0]]],"311":[[11,[[0,3],[0,4],[0,6],[6,5],[1,7],[7,3],[1,8],[8,4],[1,5],[2,9],[9,3],[2,10],[10,4],[2,5]],[1,1,2,1,2,2,0,0,0,0,0]],[12,[[0,4],[4,5],[5,1],[0,6],[6,7],[7,1],[0,2],[0,8],[8,3],[1,9],[9,2],[1,3],[2,10],[10,11],[11,3]],[3,3,1,2,0,0,0,0,0,0,0,0]],[12,[[0,5],[0,6],[0,8],[8,7],[1,4],[1,9],[9,6],[1,7],[2,3],[2,10],[10,5],[2,7],[3,11],[11,4],[3,6],[4,5]],[1,1,1,1,2,2,2,2,0,0,0,0]]],"312":[[11,[[0,3],[0,4],[0,6],[6,5],[1,7],[7,3],[1,8],[8,4],[1,5],[2,9],[9,3],[2,10],[10,4],[2,5]],[1,1,2,1,2,2,0,0,0,0,0]],[12,[[0,4],[4,5],[5,1],[0,6],[6,7],[7,1],[0,2],[0,8],[8,3],[1,9],[9,2],[1,3],[2,10],[10,11],[11,3]],[3,3,1,2,0,0,0,0,0,0,0,0]],[12,[[0,5],[0,6],[0,8],[8,7],[1,4],[1,9],[9,6],[1,7],[2,3],[2,10],[10,5],[2,7],[3,11],[11,4],[3,6],[4,5]],[1,1,2,1,1,2,2,2,0,0,0,0]]]}
def getgs(ix):return GR[''.join(str(x) for x in ix)]
def calcgraph(gs):
 n=sum(x[0] for x in gs);A=np.zeros((n,n),dtype=int);r=[];idx=0
 for nn,ed,labels in gs:
  for x,y in ed:A[idx+x,idx+y]=A[idx+y,idx+x]=1
  idx+=nn;r.extend(labels)
 p=np.array([s&1 for s in r]);q=np.array([s>>1 for s in r])
 zp=2-p-A@p;zq=2-q-A@q;zf=12-2*(p+q)-zp-zq
 K=12*np.eye(n,dtype=int)-A+2-A@A-np.outer(p,p)-np.outer(q,q)
 K0=108*K-27*np.outer(zp,zp)-27*np.outer(zq,zq)-2*np.outer(zf,zf)
 return A,p,q,zp,zq,zf,K,K0
def gen(gs,near,inp,tight,unused):
    A,p,q,zp,zq,zf,K,G=inp;k=[zp,zq][near];allsubs=[]
    if near==1:p,q=q,p
    for ni,ed,labs in gs:
        st=sum(num for num,_ in allsubs);end=st+ni
        nr=[0]*ni
        for a,b in ed:nr[a]|=1<<b;nr[b]|=1<<a
        P=sum(1<<i for i in range(ni) if p[st+i]);Q=sum(1<<i for i in range(ni) if q[st+i])
        ineligible=sum(1<<i for i in range(ni) if not k[st+i])
        forbidden=[(1<<i)|(1<<j) for i,j in combinations(range(ni),2) if K[st+i,st+j]==0]
        d={}
        for ss in range(1<<ni):
            w=ss.bit_count();u=(ss&P).bit_count();v=(ss&Q).bit_count()
            if ss&ineligible or w>7 or u>1 or v>2:continue
            if any(ss&z==z for z in forbidden):continue
            if any((ss&m).bit_count()+((P>>i)&1)>2-((ss>>i)&1) for i,m in enumerate(nr)):continue
            d.setdefault((w,u,v),[]).append(ss<<st)
        allsubs.append((ni,d))
    out=[]
    for (aa,va),(bb,vb),(cc,vc) in product(*(d.items() for n,d in allsubs)):
        if aa[0]+bb[0]+cc[0]!=7 or aa[1]+bb[1]+cc[1]!=1 or aa[2]+bb[2]+cc[2]>2:continue
        out.extend(i|j|k for i,j,k in product(va,vb,vc))
    # each mask has exactly one marked p-neighbor anchor; all negative-pair
    # common capacities across distinct components are positive (two hats in one).
    return sorted(out)
from fractions import Fraction
from functools import lru_cache
from math import lcm,gcd
@lru_cache(maxsize=5)
def _invqq(rows):
 n=len(rows); a=[[Fraction(x) for x in row]+[Fraction(i==j) for j in range(n)] for i,row in enumerate(rows)]
 for j in range(n):
  piv=next(k for k in range(j,n) if a[k][j]); a[j],a[piv]=a[piv],a[j];v=a[j][j];a[j]=[t/v for t in a[j]]
  for k in range(n):
   if k!=j and a[k][j]:
    v=a[k][j];a[k]=[u-v*w for u,w in zip(a[k],a[j])]
 Q=np.array(rows,dtype=np.int64)
 assert n==37 and int(np.max(abs(Q)))<=28 and n*28*60000000<2**63
 den=lcm(*(z.denominator for row in a for z in row[n:]))
 R=np.array([[int(z*den) for z in row[n:]] for row in a],dtype=np.int64)
 assert 0<den<40000000 and np.max(abs(R))<=60000000 and np.array_equal(Q@R,den*np.eye(n,dtype=np.int64))
 return den,R
def rational_inv(Q):return _invqq(tuple(tuple(int(x) for x in row) for row in Q))
def psd_exact(A):
 a=[[int(x) for x in row] for row in A]
 while a:
  n=len(a)
  if any(a[i][i]<0 or (a[i][i]==0 and any(a[i])) for i in range(n)):return False
  if not a[0][0]:
   a=[row[1:] for row in a[1:]];continue
  p=a[0][0];A1=[[p*a[i][j]-a[i][0]*a[0][j] for j in range(1,n)] for i in range(1,n)]
  divisor=gcd(*(t for row in A1 for t in row)) if A1 else 0
  a=[[v//divisor for v in row] for row in A1] if divisor>1 else A1
 return True
def psd_fan(M):
 assert not M.sum(axis=0).any()
 # all sums of residual columns vanish, so the first 3 determine the 4th
 a,b,c=map(int,np.diag(M)[:3]);u=int(M[0,1]);v=int(M[0,2]);w=int(M[1,2])
 return min(a,b,c)>=0 and a*b>=u*u and a*c>=v*v and b*c>=w*w and a*b*c+2*u*v*w>=a*w*w+b*v*v+c*u*u

def four(ix,root=0,psd=True):
 gs=getgs(ix);inp=calcgraph(gs);A,p,q,zp,zq,zf,K,G=inp;n=37
 A0=np.block([[A,p[:,None],q[:,None]],[p[None,:],np.array([[0,0]])],[q[None,:],np.array([[0,0]])]])
 Q=27*np.eye(n,dtype=np.int64)-9*A0+1;den,IQ=rational_inv(Q)
 ms=np.array(gen(gs,root,inp,[],False),dtype=np.int64)
 mat=((ms[:,None]>>np.arange(35))&1).astype(np.int64)
 M=1-9*np.column_stack([mat,np.full(len(mat),root==0),np.full(len(mat),root==1)])
 assert M.shape[1]==37 and int(np.max(abs(M)))<=8 and (37*8)**2*60000000+28*den<2**63
 mp=M@IQ; delta=28*den-(mp*M).sum(axis=1);ok=(delta>=0) if psd else np.ones(len(ms),dtype=bool)
 pp=[p,q][root];k=[zp,zq][root];anchors=np.flatnonzero((k*pp)>0);assert len(anchors)==4 and int(max(k))<=2 and all(k[i]==1 for i in anchors)
 def mask(vec):return sum(1<<i for i,x in enumerate(vec) if x)
 K1=mask(k==1);K2=mask(k==2)
 gr=[np.flatnonzero(ok&((ms&(1<<i))!=0)) for i in anchors]
 print('may',ix,root,'k2',K2.bit_count(),'sizes',[len(x) for x in gr],flush=True)
 def pairs(U,V):
  for a in U:
   xx=int(ms[a]);inter=xx&ms[V];un=xx|ms[V]
   keep=((inter&~K2)==0)&((inter&(inter-1))==0)
   # at least all but one doubled negative need occur already
   miss=K2&~un
   keep&=(miss&(miss-1))==0
   if psd:
    dot=den-mp[V]@M[a]
    assert int(np.max(abs(dot),initial=0))<=29*den and int(delta[a])<=28*den and int(np.max(delta[V],initial=0))<=28*den and (29*den)**2<2**63
    keep&=dot*dot<=delta[a]*delta[V]
   for b,x,y in zip(V[keep],un[keep],inter[keep]):yield (int(x),int(y)),(int(a),int(b))
 from collections import defaultdict
 dk=defaultdict(list)
 for key,ab in pairs(gr[0],gr[1]):dk[key].append(ab)
 print('pairkeys',len(dk),flush=True)
 joint=0;fans=[];good=0
 for (u,v),(c,d) in pairs(gr[2],gr[3]):
  need=((K1&~u)|(K2&~v),K2&~u)
  if need not in dk:continue
  for a,b in dk[need]:
   abcd=[a,b,c,d];L0=[int(ms[i]) for i in abcd]
   if any((L0[i]&L0[j]).bit_count()>1 for i,j in [(0,2),(0,3),(1,2),(1,3)]):continue
   joint+=1
   MM=mp[abcd]@M[abcd].T;Z=den*(27*np.eye(4,dtype=np.int64)+1)-MM
   if not psd or psd_fan(Z):
    good+=1;fans.append(L0)
 print('complete',ix,root,'cover',joint,'psd',good,flush=True)
 return gs,inp,fans


def get_perms(gs,flips=(0,1)):
    perms=[]
    for flip in flips:
        for sub in product(*(autos(n,ed,l,flip) for n,ed,l in gs)):
            perm=[];off=0
            for v in sub:perm.extend(off+x for x in v);off+=len(v)
            perms.append((perm,flip))
    return perms
def pkeep(gs,fa):
    perm=get_perms(gs,(0,));masks=set(map(int,fa.ravel()))
    trans=[{v:sum(1<<p[i] for i in range(35) if v>>i&1) for v in masks} for p,f in perm]
    seen=set();ids=[]
    for i,row in enumerate(fa):
        t=tuple(sorted(map(int,row)))
        if t in seen:continue
        ids.append(i);seen.update(tuple(sorted(mp[x] for x in t)) for mp in trans)
    assert len(seen)==len(fa)
    print('p-side orbits',len(ids),'from',len(seen),'group',len(trans),flush=True);return ids
def orbit_subset(gs,S):
    X={tuple(tuple(sorted(v)) for v in s) for s in S}
    perms=get_perms(gs);masks={x for v in X for ss in v for x in ss}
    trans=[({v:sum(1<<p[i] for i in range(35) if v>>i&1) for v in masks},f) for p,f in perms]
    seen=set();reps=[]
    for s in sorted(X):
        if s in seen:continue
        reps.append(s)
        for mp,flip in trans:
            ss=tuple(tuple(sorted(mp[x] for x in a)) for a in s);seen.add(ss[::-1] if flip else ss)
    assert X<=seen
    return reps,len(seen),len(perms)


def autos(n,ed,labs,flip):
    ne=[set() for _ in range(n)]
    for u,v in ed:ne[u].add(v);ne[v].add(u)
    lv=[(q%2)*2+(q//2) if flip else q for q in labs]
    opts=[[j for j in range(n) if len(ne[i])==len(ne[j]) and lv[i]==labs[j] and
            sorted(lv[x] for x in ne[i])==sorted(labs[x] for x in ne[j])] for i in range(n)]
    out=[]
    def rec(mapping,taken):
        if len(mapping)==n:out.append(tuple(mapping[i] for i in range(n)));return
        i=min((i for i in range(n) if i not in mapping),key=lambda i:(sum(j not in taken for j in opts[i]),-len(ne[i]&mapping.keys()),i))
        for j in opts[i]:
            if j not in taken and all((a in ne[i])==(b in ne[j]) for a,b in mapping.items()):
                mapping[i]=j;rec(mapping,taken|{j});del mapping[i]
    rec({},set());return out


from itertools import combinations,product
def rref(M):
 M=[[int(x)%7 for x in row] for row in M];n=len(M);w=len(M[0]);pivs=[];r=0
 for j in range(w):
  t=next((i for i in range(r,n) if M[i][j]),None)
  if t is None:continue
  M[r],M[t]=M[t],M[r];inv=pow(M[r][j],-1,7);M[r]=[(a*inv)%7 for a in M[r]]
  for i in range(n):
   if i!=r and M[i][j]:
    v=M[i][j];M[i]=[(a-v*b)%7 for a,b in zip(M[i],M[r])]
  pivs.append(j);r+=1
  if r==n:break
 return pivs,M
def bits(v):
 while v:
  low=v&(-v);yield low.bit_length()-1;v^=low

from math import isqrt
def skeleton(gs,fans):
 ne=[0]*45;off=0
 def edge(a,b):
  ne[a]|=1<<b;ne[b]|=1<<a
 for n,es,labs in gs:
  for a,b in es:edge(off+a,off+b)
  for i,x in enumerate(labs):
   if x&1:edge(i+off,35)
   if x&2:edge(i+off,36)
  off+=n
 for j,fs in enumerate(fans):
  for i,s in enumerate(fs):
   y=37+4*j+i;edge(35+j,y)
   for x in bits(s):edge(x,y)

 return ne

from fractions import Fraction
from functools import lru_cache
import math
def bareiss_diag(a):
    a=[r[:] for r in a]; n=len(a); prev=1; ds=[1]
    for k in range(n):
        p=a[k][k];ds.append(p)
        if p==0:raise ValueError('Leading block singular')
        for i in range(k+1,n):
            for j in range(k+1,i+1):
                z=(p*a[i][j]-a[i][k]*a[j][k])//prev
                a[i][j]=z;a[j][i]=z
        prev=p
    return ds

@lru_cache(maxsize=None)
def base37(ix):
    gs=getgs(ix);A,p,q,*_=calcgraph(gs)
    H=np.block([[A,p[:,None],q[:,None]],[p[None,:],np.array([[0,0]])],[q[None,:],np.array([[0,0]])]])
    Q=27*np.eye(37,dtype=np.int64)-9*H+1;d,R=rational_inv(Q);det=bareiss_diag(Q.tolist())[-1]
    return d,R,det,Q
@lru_cache(None)
def oldT(ix,sign):
 gs=getgs(ix);Z=skeleton(gs,[(0,)*4,(0,)*4]);low=(1<<35)-1
 mask=low&~Z[35+sign];pos=list(bits(mask));v=np.fromiter((sum(1<<i for i in ll) for ll in combinations(pos,6)),dtype=np.int64)
 V=np.ones(len(v),dtype=bool);N0=np.zeros(len(v),dtype=np.int64);N1=N0.copy();forb=[]
 for i in range(35):
  n=Z[i]&low; c=np.bitwise_count(v&n)+((v>>i)&1)
  V&=c<=2;N0|=((c==2).astype(np.int64)<<i);N1|=((c==1).astype(np.int64)<<i)
  bad=0
  for j in range(i+1,35):
   if (Z[i]&Z[j]).bit_count()==2-int((Z[i]>>j)&1):bad|=1<<j
  forb.append(bad)
  if bad: V&=(((v>>i)&1)==0)|((v&bad)==0)
 opp=Z[36-sign]&low;dc=2-np.bitwise_count(v&opp).astype(np.int32);V&=dc>=0
 return v[V],N0[V],N1[V],dc[V],forb
def test_anchor_ix(ix,fs):
 gs=getgs(ix);ne=skeleton(gs,fs);I=list(range(40))+list(range(41,44))
 Q=[[27*(i==j)+1-9*((ne[i]>>j)&1) for j in range(45)] for i in range(45)]
 d,R0,D0,Q0=base37(ix);X=np.array(Q,dtype=np.int64)[np.ix_(range(37),I[37:])]
 B=R0@X;G=27*np.eye(6,dtype=np.int64)+1;C=d*G-X.T@B
 n6=6;M=[[int(v) for v in row]+[int(i==j) for j in range(n6)] for i,row in enumerate(C)]
 last=1
 for k0 in range(n6):
  pivot=M[k0][k0]
  if not pivot:return None,None,None,0,0,0
  p=M[k0]
  for i in range(n6):
   if i==k0:continue
   w=M[i][k0]
   M[i]=[(pivot*v-w*u)//last for v,u in zip(M[i],p)]
  last=pivot
 detC=last;assert detC>0
 ad=np.array([a[n6:] for a in M],dtype=object)
 assert np.array_equal(C.astype(object)@ad,np.eye(6,dtype=object)*detC)
 B=B.astype(object);w=B@ad
 idx=I
 den=d*detC
 # Q43 inverse times den. Using object arrays only here; d*detC need not divide det43.
 R=np.block([[detC*R0.astype(object)+w@B.T,-d*w],[-d*w.T,d*d*ad]])
 D=int(den);det=D0*detC//(d**6);assert det*(d**6)==D0*detC
 sums=R.sum(axis=1);h0=28*D-sum(sums);hh=[0]*45;tt=[[0]*45 for i in range(45)]
 for i,ix0 in enumerate(I):
  hh[ix0]=int(18*sums[i]-81*R[i,i])
  for j,jx in enumerate(I):tt[ix0][jx]=int(-162*R[i,j])
 r=len(rref([[x%7 for x in z] for z in Q])[0])
 n=45;can=[0]*45
 for i,j in combinations(range(n),2):
  rem=2-((ne[i]>>j)&1)-(ne[i]&ne[j]).bit_count()
  assert rem>=0
  if rem>0:can[i]|=1<<j;can[j]|=1<<i
 geom=pos=zeros=stock=H=0;nb=0
 low=(1<<35)-1;L=15<<37;Rmask=15<<41
 def test(z):
  nonlocal geom,pos,zeros,stock,H
  if any((v&z).bit_count()>2-((z>>i)&1) for i,v in enumerate(ne)):return
  geom+=1;t=list(bits(z));h=h0+sum(hh[i] for i in t)+sum(tt[i][j] for q,i in enumerate(t) for j in t[:q])
  if h<0:return
  pos+=1
  if h==0:zeros+=1
  d,err=divmod(h*det,D);assert not err and d%(3**86)==0;k=isqrt(d)
  if k*k==d or (d%7==0 and isqrt(d//7)**2==d//7):stock+=1;H+=h
 cand=[]
 for deck in (range(37,41),range(41,45)):
  fixed=low&~ne[35 if deck.start==37 else 36]
  for u,v in combinations(deck,2):
   if (ne[u]&ne[v]).bit_count()!=1:continue
   pc=fixed&can[u]&can[v];ex=(Rmask if deck.start==37 else L)&can[u]&can[v]
   cand.append((pc.bit_count(),ex.bit_count(),u,v,pc,ex))
 assert cand
 for _,__,u,v,pc,ext in sorted(cand):
  geom=pos=zeros=stock=H=0
  sign=int(u>=41); fullT,r0,r1,od,ofb=oldT(ix,sign)
  pre=fullT&(~pc&low)==0
  T=fullT[pre];R0_=r0[pre];R1_=r1[pre];od_=od[pre]
  keep=np.ones(len(T),dtype=bool)
  for i in range(35):
   bad=((low&~can[i])&~ofb[i]) & (low^((1<<(i+1))-1))
   if bad:
    keep&= ((T&(1<<i))==0)|((T&bad)==0)
  for j in range(37,45):
   miss=np.bitwise_count(T&ne[j]);keep&=miss<=(1 if j in(u,v) else 2)
  T=T[keep];R0_=R0_[keep];R1_=R1_[keep];od_=od_[keep]
  # Pair capacities and 45 known-site CN bounds after extension by a far zero.
  other=list(bits(ext))
  for k0 in range(3):
   for opts in combinations(other,k0):
    U=(u,v)+opts
    if any(not((can[aa]>>bb)&1) for aa,bb in combinations(U,2)):continue
    nfix=(1<<u)|(1<<v);pc2=low;l0=l1=l2=0
    for j in U:
     nfix|=1<<j; pc2&=can[j];bb=ne[j]&low
     l2|=l1&bb;l1|=l0&bb;l0|=bb
    if l2:continue
    G=(od_==k0)&((T&(~pc2&low))==0)&((R0_&l0)==0)&((R1_&l1)==0)
    for j in opts:G&=np.bitwise_count(T&ne[j])<=1
    masks=T[G]|nfix;geom+=len(masks)
    for zz in masks:
     t=list(bits(int(zz)));h=h0+sum(hh[i] for i in t)+sum(tt[i][j] for k,i in enumerate(t) for j in t[:k])
     if h<0:continue
     pos+=1;d,err=divmod(h*det,D);assert not err and d%(3**86)==0;k=isqrt(d)
     if k*k==d or (d%7==0 and isqrt(d//7)**2==d//7):stock+=1
  if stock==0:return r,u,v,geom,pos,stock
 return r,None,None,geom,pos,stock

from collections import Counter
import hashlib,json,time,sys


def every_near_312():
 ix=(3,1,2);gs,inp,P=four(ix,0);_,_,R=four(ix,1);fa=np.array(P,dtype=np.int64);fb=np.array(R,dtype=np.int64)
 A,p,q,zp,zq,zf,K,_=inp; G=np.block([[A,p[:,None],q[:,None]],[p[None,:],np.array([[0,0]])],[q[None,:],np.array([[0,0]])]])
 Q=27*np.eye(37,dtype=np.int64)-9*G+1;den,IQ=rational_inv(Q)
 sel=pkeep(gs,fa);fa=fa[sel]
 a,ia=np.unique(fa.ravel(),return_inverse=True);ia=ia.reshape(fa.shape)
 b,ib=np.unique(fb.ravel(),return_inverse=True);ib=ib.reshape(fb.shape)
 atext=((a[:,None]>>np.arange(35))&1).astype(np.int64); btext=((b[:,None]>>np.arange(35))&1).astype(np.int64)
 X=1-9*np.column_stack((atext,np.ones(len(a),dtype=int),np.zeros(len(a),dtype=int)));Y=1-9*np.column_stack((btext,np.zeros(len(b),dtype=int),np.ones(len(b),dtype=int)))
 exact=np.array(sorted((1<<i)|(1<<j) for i,j in combinations(range(35),2) if K[i,j]==2),dtype=np.int64)
 xp=X@IQ;yp=Y@IQ;dx=28*den-(xp*X).sum(1);dy=28*den-(yp*Y).sum(1)
 assert 0<=int(min(dx))<=int(max(dx))<=28*den and 0<=int(min(dy))<=int(max(dy))<=28*den
 assert (29*den)**2<2**63 and 37*8*37*8*60000000+28*den<2**63
 gd=np.empty((len(a),len(b)),dtype=bool)
 for i in range(0,len(a),64):
  t=a[i:i+64,None]&b; wt=np.bitwise_count(t);dot=den-xp[i:i+64]@Y.T;assert np.max(abs(dot))<=29*den
  gd[i:i+64]=((wt<2)|((wt==2)&np.isin(t,exact)))&(dot*dot<=dx[i:i+64,None]*dy)
 rows=ia[:,:3];qs=ib[:,:3];P3=(den*(27*np.eye(3,dtype=np.int64)+1))-(xp[rows]@X[rows].transpose(0,2,1));Q3=(den*(27*np.eye(3,dtype=np.int64)+1))-(yp[qs]@Y[qs].transpose(0,2,1));PQ=den-xp@Y.T
 qa=np.empty((len(a),(len(fb)+7)//8),dtype=np.uint8)
 for t in range(0,len(a),8):qa[t:t+8]=np.packbits(gd[t:t+8][:,ib].all(2),axis=1)
 count=Cpass=0;S=[]
 for k,ids in enumerate(ia):
  ixq=np.flatnonzero(np.unpackbits(np.bitwise_and.reduce(qa[ids],axis=0))[:len(ib)])
  count+=len(ixq)
  for z in range(0,len(ixq),256):
   iq=ixq[z:z+256];cross=PQ[ids[:3][None,:,None],qs[iq][:,None,:]];Z=np.empty((len(iq),6,6),dtype=np.int64);Z[:,:3,:3]=P3[k];Z[:,3:,3:]=Q3[iq];Z[:,:3,3:]=cross;Z[:,3:,:3]=cross.transpose(0,2,1)
   # Floating eigenvectors PROPOSE cheap integer certificates only. Nothing
   # is removed for a floating eigenvalue. Every negative quadratic form
   # is recomputed exactly with |w_j|<=1025 and |Zij|<=29*den.
   assert np.max(abs(Z))<=29*den
   vals,vecs=np.linalg.eigh(Z.astype(np.float64)); w=np.rint(1024*vecs[:,:,0]).astype(np.int64);assert np.max(abs(w))<=1025 and 6*6*1025**2*(29*den)<2**63
   negative=((w[:,None,:]@Z@w[:,:,None]).ravel()<0)
   for j in np.flatnonzero(~negative):
    if psd_exact(Z[j]):
     S.append([fa[k].tolist(),fb[iq[j]].tolist()]);Cpass+=1
  if (k+1)%2500==0:print('p-decks',k+1,'per-pair candidates',count,'exact PSD',Cpass,flush=True)
 print('rank-independent frontier',len(ia),len(ib),count,Cpass,flush=True)
 assert (len(ia),len(ib),count,Cpass)==(8115,16230,5894595,352852)
 return S
def full312(argv):
 import hashlib,json,sys
 from collections import Counter
 import multiprocessing as mp,time
 global REPSFULL
 start=time.monotonic();S=every_near_312();REPSFULL,full,order=orbit_subset(getgs((3,1,2)),S);assert (len(REPSFULL),full,order)==(176493,705704,4)
 sig=hashlib.sha256(json.dumps(sorted(REPSFULL),separators=(',',':')).encode()).hexdigest();print('ALL NEAR',len(REPSFULL),full,order,sig,'seconds',round(time.monotonic()-start,2),flush=True)
 assert sig=='8edb3d30847bb140a8ef4e09425e04fb8ba6f92df294d04aa9f645b6fb273647'
 if '--frontier' in argv:return
 workers=int(argv[argv.index('--jobs')+1]) if '--jobs' in argv else 1
 spans=[(j,min(j+200,len(REPSFULL))) for j in range(0,len(REPSFULL),200)]; H=Counter();bad=[];done=0
 if workers>1:
  pool=mp.get_context('fork').Pool(workers);it=pool.imap_unordered(fullcheck,spans)
 else:pool=None;it=map(fullcheck,spans)
 for z,bb in it:
  H.update(z);bad+=bb;done+=sum(z.values())
  if done%5000==0 or bb:print('far-anchors',done,dict(H),'open',bad[:4],flush=True)
 if pool:pool.close();pool.join()
 print('ALL DONE',done,sorted(H.items(),key=str),'open',bad,'seconds',round(time.monotonic()-start,2),flush=True)
 assert done==176493 and not bad and H=={38:1,39:40,40:4348,41:26069,42:146035}
def fullcheck(pair):
 q=Counter();bad=[]
 for j in range(*pair):
  r,u,v,g,p,st=test_anchor_ix((3,1,2),REPSFULL[j]);q[r]+=1
  if u is None or st!=0:bad.append((j,r,u,st))
 return dict(q),bad
if __name__=='__main__':full312(sys.argv[1:])
