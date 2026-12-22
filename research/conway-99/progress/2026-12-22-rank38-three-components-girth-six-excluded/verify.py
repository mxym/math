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
 Q=27*np.eye(n,dtype=np.int64)-9*A0+1;assert psd_exact(Q);den,IQ=rational_inv(Q)
 ms=np.array(gen(gs,root,inp,[],False),dtype=np.int64)
 mat=((ms[:,None]>>np.arange(35))&1).astype(np.int64)
 M=1-9*np.column_stack([mat,np.full(len(mat),root==0),np.full(len(mat),root==1)])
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
    assert np.max(abs(dot),initial=0)<=29*den and np.max(delta[V],initial=0)<=28*den and delta[a]<=28*den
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
def r7(D):
 M=np.array(D,dtype=int)%7;a,b=M.shape;r=0;I=[]
 for j in range(b):
  nz=np.flatnonzero(M[r:,j])
  if not len(nz):continue
  k=r+nz[0];M[[r,k]]=M[[k,r]]
  z=pow(int(M[r,j]),-1,7);M[r]=(M[r]*z)%7
  for i in range(a):
   if i!=r:M[i]=(M[i]-M[i,j]*M[r])%7
  I.append(j);r+=1
  if r==a:break
 return I,M

def redd(y):
 # batch row-reduce at most 3 rows over 7 columns using canonical leading pivots
 y=np.asarray(y,dtype=np.int16)%7; nn,m,k=y.shape; a=np.zeros(nn,dtype=int); inds=np.arange(nn); inv=np.array([0,1,4,5,2,3,6],dtype=np.int16)
 for j in range(k):
  can=(np.arange(m)[None,:]>=a[:,None]) & (y[:,:,j]!=0); active=inds[can.any(axis=1)]
  if not len(active):continue
  r=a[active];ix=np.argmax(can[active],axis=1)
  tmp=y[active,r].copy();y[active,r]=y[active,ix];y[active,ix]=tmp
  pr=(y[active,r]*inv[y[active,r,j],None])%7
  v=y[active,:,j].copy();v[np.arange(len(active)),r]=0
  y[active]=(y[active] - v[:,:,None]*pr[:,None,:])%7
  y[active,r]=pr;a[active]+=1
 return y,a
def classfans(ix,rr):
 gs,inp,fans=four(ix,rr);A,p,q,*_=inp
 A0=np.block([[A,p[:,None],q[:,None]],[p[None,:],np.array([[0,0]])],[q[None,:],np.array([[0,0]])]])
 Q=27*np.eye(37,dtype=int)-9*A0+1
 inds,echelon=r7(Q); fi=[i for i in range(37) if i not in inds]; ker=np.zeros((7,37),dtype=int);ker[:,fi]=np.eye(7,dtype=int); ker[:,inds]=-echelon[:len(inds),fi].T
 assert not (ker@Q%7).any()
 fa=np.array(fans,dtype=np.int64);masks=np.unique(fa.ravel());vv=1-9*np.column_stack([((masks[:,None]>>np.arange(35))&1),np.full(len(masks),rr==0),np.full(len(masks),rr==1)])
 vv=(vv@ker.T)%7; zz=vv[np.searchsorted(masks,fa[:,:3])]; out=[]
 for i in range(0,len(fa),8192):
  z,dim=redd(zz[i:i+8192]); rows=np.sum(z*(7**np.arange(7))[None,None,:],axis=2);out.append(rows)
 arr=np.vstack(out);ua,counts=np.unique(arr,axis=0,return_counts=True);
 print('subspaces',ix,rr,len(ua),[(i,int(counts[(ua!=0).sum(axis=1)==i].sum()),int(sum((ua!=0).sum(axis=1)==i))) for i in range(4)],flush=True)
 return ua,counts,arr,fa,ker,inp,Q

def plane_codes(ua):
  pows=7**np.arange(7)
  assert ((ua!=0).sum(axis=1)==3).all()
  U=(ua[:,:,None]//pows)%7;R=[]
  for x in range(3):
   for post in it.product(range(7),repeat=2-x):
    coeff=np.zeros(3,dtype=int);coeff[x]=1;coeff[x+1:]=post;ii=[i for i in range(3) if i!=x];bas=np.eye(3,dtype=int)[ii];bas[:,x]=-coeff[ii]
    yy=bas[None]@U;zz,_=redd(yy);rows=zz@pows;R.append(rows[:,0]+7**7*rows[:,1])
  return np.array(R)
def chooseplanes(ua,ub,c,d):
 from collections import defaultdict
 A=plane_codes(ua);B=plane_codes(ub);tab=defaultdict(list)
 for k in range(len(ub)):
  for t in B[:,k]:tab[int(t)].append(k)
 match=[]
 for k in range(len(ua)):
  match.append(sorted(set(j for t in A[:,k] for j in tab[int(t)])))
 print('match',sum(map(len,match)),sum(int(c[k])*sum(int(d[j]) for j in js) for k,js in enumerate(match)),flush=True)
 return match

def allmatch(ua,ub,c,d):
 aa=np.flatnonzero((ua!=0).sum(axis=1)==3);bb=np.flatnonzero((ub!=0).sum(axis=1)==3)
 pp=chooseplanes(ua[aa],ub[bb],c[aa],d[bb]);ret=[[] for _ in ua]
 for i,li in zip(aa,pp):ret[i]=list(bb[li])
 othera=np.flatnonzero((ua!=0).sum(axis=1)<3);otherb=np.flatnonzero((ub!=0).sum(axis=1)<3)
 pw=7**np.arange(7)
 for i,ar in enumerate(ua):
  bs=np.arange(len(ub)) if i in othera else otherb
  if not len(bs): continue
  y=np.concatenate([np.broadcast_to((ar[:,None]//pw)%7,(len(bs),3,7)),(ub[bs,:,None]//pw)%7],axis=1)
  _,ds=redd(y);ret[i].extend(bs[ds<=4].tolist())
 return ret
def join(ix):
 ua,c,ra,fa,ker,inp,Q=classfans(ix,0);ub,d,rb,fb,_,_,_=classfans(ix,1)
 match=allmatch(ua,ub,c,d)
 a,ia=np.unique(fa.ravel(),return_inverse=True);ia=ia.reshape(fa.shape)
 b,ib=np.unique(fb.ravel(),return_inverse=True);ib=ib.reshape(fb.shape)
 aa=np.array([((a>>i)&1) for i in range(35)]).T
 bb=np.array([((b>>i)&1) for i in range(35)]).T
 assert int(inp[2]@inp[3])==8 and int(inp[1]@inp[4])==8 # no edge between the two near-zero decks
 X=1-9*np.column_stack([aa,np.ones(len(a),dtype=int),np.zeros(len(a),dtype=int)])
 Y=1-9*np.column_stack([bb,np.zeros(len(b),dtype=int),np.ones(len(b),dtype=int)])
 A,p,q,zp,zq,zf,K,_=inp;den,IQ=rational_inv(Q)
 exact=sorted((1<<i)|(1<<j) for i,j in combinations(range(35),2) if K[i,j]==2)
 gd=np.zeros((len(a),len(b)),dtype=bool);dX=28*den-((X@IQ)*X).sum(axis=1);dY=28*den-((Y@IQ)*Y).sum(axis=1);assert 0<=min(dX)<=max(dX)<=28*den and 0<=min(dY)<=max(dY)<=28*den
 for i in range(0,len(a),64):
  t=a[i:i+64,None]&b; cnt=np.bitwise_count(t)
  val=den-(X[i:i+64]@IQ)@Y.T;assert np.max(abs(val))<=29*den
  gd[i:i+64]=((cnt<2)|((cnt==2)&np.isin(t,exact))) & (val*val<=dX[i:i+64,None]*dY)
 group=lambda vv,res: {tuple(row):np.flatnonzero((res==row).all(axis=1)).astype(np.int32) for row in vv}
 def group(vv,res):
  from collections import defaultdict
  dd=defaultdict(list)
  for i,row in enumerate(res):dd[tuple(row)].append(i)
  return [np.array(dd[tuple(row)],dtype=np.int32) for row in vv]
 ga,gb=group(ua,ra),group(ub,rb)
 ns=[0,0,0,0]; matches=[];buf=[]
 I,_=r7(Q);J=[j for j in range(37) if j not in I];ii,inv=r7(np.hstack([Q[np.ix_(I,I)],np.eye(30,dtype=int)]));inv=inv[:,30:];assert np.array_equal(inv@Q[np.ix_(I,I)]%7,np.eye(30,dtype=int))
 def flush():
  nonlocal buf
  z=np.vstack(buf);buf=[];pids,qids=z.T;ns[0]+=len(z)
  px=ia[pids];qy=ib[qids];ok=np.ones(len(z),dtype=bool)
  for i in range(4):
   for j in range(4):ok&=gd[px[:,i],qy[:,j]]
  pids=pids[ok];qids=qids[ok];ns[1]+=int(ok.sum())
  for j in range(0,len(pids),400):
   pid=pids[j:j+400];qid=qids[j:j+400];B=np.concatenate([X[ia[pid]],Y[ib[qid]]],axis=1)
   invsub=B[:,:,I]@inv%7
   R=(B[:,:,J]-invsub@Q[np.ix_(I,J)])%7;invG=(27*np.eye(8,dtype=int)+1-invsub@B[:,:,I].transpose(0,2,1))%7
   kergram=np.zeros((len(pid),15,15),dtype=np.int16);kergram[:,7:,7:]=invG;kergram[:,7:,:7]=R;kergram[:,:7,7:]=R.transpose(0,2,1);_,rk=redd(kergram);keep=(rk<=8);ns[2]+=int(keep.sum())
   if np.any(keep):
    BV=B[keep];zz=den*(27*np.eye(8,dtype=np.int64)+1)-(BV@IQ)@BV.transpose(0,2,1);assert not zz[:,:,:4].sum(axis=2).any() and not zz[:,:,4:].sum(axis=2).any();II=[0,1,2,4,5,6];ok2=np.array([psd_exact(v[np.ix_(II,II)]) for v in zz]);ns[3]+=int(ok2.sum())
    for a0,b0 in zip(pid[keep][ok2],qid[keep][ok2]):matches.append([fa[a0].tolist(),fb[b0].tolist()])
 for i,js in enumerate(match):
  if not js:continue
  pr=ga[i];qr=np.concatenate([gb[j] for j in js]);buf.append(np.stack([np.repeat(pr,len(qr)),np.tile(qr,len(pr))],axis=1))
  if len(buf)>=16:flush()
 if buf:flush()
 print('JOINT',ix,ns,flush=True)
 return matches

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
def orbit_seeds(gs,seeds):
    def normalize(fs):return tuple(tuple(sorted(a)) for a in fs)
    seeds0=set(map(normalize,seeds)); seedleft=set(seeds0); reps=[]
    perms=[]
    for flip in (0,1):
        for sub in product(*(autos(n,ed,l,flip) for n,ed,l in gs)):
            perm=[];offset=0
            for ar in sub:perm.extend(offset+a for a in ar);offset+=len(ar)
            perms.append((perm,flip))
    while seedleft:
        s=min(seedleft);reps.append(s);orb=set()
        for perm,flip in perms:
            pz=[]
            for deck in s:
                ar=tuple(sorted(sum(1<<perm[i] for i in range(35) if (v>>i)&1) for v in deck));pz.append(ar)
            orb.add(tuple(pz[::-1] if flip else pz))
        assert orb<=seeds0
        seedleft-=orb
    return reps,len(perms)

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
def check_far(gs,fans):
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
 # Get exactly known remaining pair capacities and adjacency's Seidel matrix.
 n=45;M=[[int(i!=j)-2*((ne[i]>>j)&1) for j in range(n)] for i in range(n)]
 I,RR=rref(M);r=len(I);J=[i for i in range(n) if i not in I];assert r==38,r
 K=[]
 for j in J:
  row=[0]*n;row[j]=1
  for t,i in enumerate(I):row[i]=-RR[t][j]%7
  assert all(sum(x*y for x,y in zip(row,rw))%7==0 for rw in M)
  K.append(row)
 Q=[[M[i][j] for j in I]+[int(ii==jj) for jj in range(r)] for ii,i in enumerate(I)]
 piv,T=rref(Q);assert piv==list(range(r));Ti=[a[r:] for a in T]
 can=[0]*45
 for i,j in combinations(range(n),2):
  rem=2-((ne[i]>>j)&1)-(ne[i]&ne[j]).bit_count()
  if rem<0:return(0,0,0,0) # already too many witnessed common neighbors
  if rem>0:can[i]|=1<<j;can[j]|=1<<i
 tot=lin=quad=0;nb=0
 low=(1<<35)-1;L=15<<37;R=15<<41
 def test(z):
  nonlocal tot,lin,quad
  if any((a&z).bit_count()>2-((z>>i)&1) for i,a in enumerate(ne)):return
  tot+=1;idx=list(bits(z));V=[1-2*((z>>i)&1) for i in range(45)]
  if any((sum(row)-2*sum(row[i] for i in idx))%7 for row in K):return
  lin+=1
  if r==38:
   U=[V[i] for i in I]
   if sum(y*sum(x*a for x,a in zip(U,t)) for y,t in zip(U,Ti))%7:return
  quad+=1
 def tails(z,cp,l,r,stage):
  if l<0 or r<0 or l>2 or r>2:return
  if not l and not r:test(z);return
  opts=cp&(L if l else R)
  while opts:
   b=opts&-opts;opts^=b;i=b.bit_length()-1
   # Use increasing order within each deck; all R bits remain when drawing L.
   tails(z|b,can[i]&((opts|R) if l else opts)&cp,l-(l>0),r-(l==0),stage+1)
 def rec(z,pc,ext,k):
  nonlocal nb
  if not k:
   nb+=1
   tails(z,ext,2-(z&ne[35]).bit_count(),2-(z&ne[36]).bit_count(),0);return
  while pc.bit_count()>=k:
   b=pc&-pc;pc^=b;i=b.bit_length()-1
   rec(z|b,pc&can[i],ext&can[i],k-1)
 rec(0,low,L|R,6)
 return (nb,tot,lin,quad)


def run(key):
 ix=tuple(map(int,key));gs=getgs(ix);seeds=join(ix);reps,g=orbit_seeds(gs,seeds);stats=[check_far(gs,r) for r in reps]; cap=max(x[-1] for x in stats); linear_cap=max(x[-2] for x in stats)
 expected={'114':(64,1,5),'311':(108,14,7),'312':(4,1,4)}[key]
 assert (len(seeds),len(reps),cap)==expected and cap<54 and linear_cap=={'114':27,'311':37,'312':26}[key] and linear_cap<54
 print('RESULT',key,'seeds',len(seeds),'automorphisms',g,'orbits',len(reps),'far linear upper',linear_cap,'far full upper',cap,flush=True)
 print('orbit rows (negative six-subsets, geometric rows, linear mod-7 rows, final mod-7 rows):',stats,flush=True)
if __name__=='__main__':
 import sys
 keys=sys.argv[1:] or ['312','114','311']
 assert all(k in {'312','114','311'} for k in keys)
 for k in keys:run(k)

