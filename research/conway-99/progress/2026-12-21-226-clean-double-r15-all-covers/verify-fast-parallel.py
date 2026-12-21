import numpy as np,itertools as I
from collections import Counter
def core(part):
 A=np.zeros((20,20),int)
 def e(i,j):A[i,j]=A[j,i]=1
 for i,j in I.product(range(2),range(2,4)):e(i,j)
 for i in range(4):
  for j in range(4):e(i,4+i*4+j)
 p=list(range(4));i=0
 for s in part:p[i:i+s]=list(range(i+1,i+s))+[i];i+=s
 for i in range(4):e(4+i,12+i);e(4+i,16+p[i]);e(8+i,12+i);e(8+i,16+i)
 return A

def js(part,S):
 B=core(part);S=tuple(S);X=range(4,12);R=set(X)-set(S);cc=[sum(x//4-1==i for x in S)for i in (0,1)]
 for rs in I.permutations(R):
  for wgs in set(I.permutations([0]*(4-cc[0])+[1]*(4-cc[1]))):
   rows=[(x,y,g)for x,y,g in zip(S,rs,wgs)];cnt=[0,0];same=[0,0];ok=1
   for x,y,g in rows:
    nx=(x//4-1==g)+(y//4-1==g)
    if nx==2:ok=0;break
    cnt[g]+=int(nx==0);same[g]+=int(x//4-1==g)
   if not ok or cnt!=[1,1] or same[0]!=same[1]or max(same)>1:continue
   B2=np.zeros((28,28),int);B2[:20,:20]=B
   for p,h in I.product(range(2),range(2)):
    i=20+2*p+h;B2[i,p]=B2[p,i]=B2[i,2+h]=B2[2+h,i]=1
   for t,(x,y,g)in enumerate(rows):
    for i in [x,y,g]:B2[24+t,i]=B2[i,24+t]=1
   K=12*np.eye(28,dtype=int)+2-B2-B2@B2
   if K.min()<0:continue
   yield tuple(rows),B2,K


def autom(p):
 B=core(p);aut=[]
 for pex,hex in I.product(range(2),repeat=2):
  cf=[pex,1-pex,2+hex,3-hex]
  for f4 in I.permutations(range(4)):
   f=[-1]*20;f[:4]=cf
   for j,k in enumerate(f4):f[4+j]=4+4*pex+k
   for a in (2,3,1):
    for j in range(4+4*a,8+4*a):
     bs=[i for i in range(4,20)if f[i]>=0 and B[j,i]]
     w=[k for k in range(4+4*cf[a],8+4*cf[a])if all(B[k,f[i]]for i in bs)]
     if len(w)!=1:break
     f[j]=w[0]
   if min(f)>=0 and len(set(f))==20 and np.array_equal(B,B[np.ix_(f,f)]):aut.append(f)

 return aut

def reps(p):
 aut=autom(p);di=set()
 for S in I.combinations(range(4,12),4):
  for rows,B,K in js(p,S):
   key=min(tuple(sorted((f[x],f[y],f[g])for x,y,g in rows))for f in aut)
   if key not in di:di.add(key);yield S,rows,B,K



def stab(p,rows):
  dic={t:i for i,t in enumerate(rows)};out=[]
  for f in autom(p):
    rs=[(f[x],f[y],f[g])for x,y,g in rows]
    if any(t not in dic for t in rs):continue
    out.append((tuple(dic[t]for t in rs)+tuple(4+2*f[a]+f[b]-2 for a,b in I.product(range(2),range(2,4))),f))
  return out
def vkey(v,st):
  cc=[]
  for perm,f in st:
    a=[None]*8
    for i,(x,y,z) in enumerate(v):a[perm[i]]=tuple(sorted((f[x],f[y])))
    cc.append(tuple(a))
  return min(cc)
def extend(S,rows,B):
 S=set(S);M=range(20,24);X=range(4,12)
 av=sum(1<<x for x in X);L=[[i for i in X if i//4-1==g]for g in range(2)]
 HH=[sum(1<<j for j in range(28)if B[i,j])for i in range(28)]
 Q=12*np.eye(28,dtype=int)+2-B-B@B
 WW=[]
 for i,(x,y,g) in enumerate(rows):
  H=(x//4-1==g)+(y//4-1==g);G=1-g if H else g
  WW.append((G,24+i, int(bool(H))))
 for i in M: WW.append((1-(i-20)//2,i,1))
 candidates=[]
 for g,a,mix in WW:
  cand=[]
  for x,y in (I.product(L[0],L[1])if mix else I.combinations(L[1-g],2)):
   z=(1<<g)|(1<<a)|(1<<x)|(1<<y)
   if any(Q[i,j]<=0 for i,j in I.combinations((g,a,x,y),2)):continue
   if any((nb&z).bit_count()>2-int(z>>i&1)for i,nb in enumerate(HH)):continue
   cand.append((x,y,z))
  candidates.append(cand)
 order=sorted(range(8),key=lambda i:len(candidates[i]))
 rr=[[int(v)for v in r]for r in Q]
 cnt={x:2 for x in X};ans=[None]*8
 def rec(k):
  if k==8:yield tuple(ans);return
  i=order[k];g,a,mix=WW[i]
  for x,y,z in candidates[i]:
   if cnt[x]==0 or cnt[y]==0:continue
   w=(g,a,x,y);ps=list(I.combinations(w,2))
   if any(rr[l][r]<=0 for l,r in ps):continue
   if any((z&ans[j][2]).bit_count()>2 for j in order[:k]):continue
   for l,r in ps:rr[l][r]-=1;rr[r][l]-=1
   cnt[x]-=1;cnt[y]-=1;ans[i]=(x,y,z)
   yield from rec(k+1)
   cnt[x]+=1;cnt[y]+=1
   for l,r in ps:rr[l][r]+=1;rr[r][l]+=1
 for v in rec(0):yield v,WW

def base36(S,r,B,v,W):
 C=np.zeros((36,36),int);C[:28,:28]=B
 for a,(_,_,z)in enumerate(v,28):
  for j in range(28):
   if z>>j&1:C[j,a]=C[a,j]=1
 K=12*np.eye(36,dtype=int)+2-C-C@C
 return C,K
def adeck(S,r,C,K,W):
 ST=set(S)|set(range(24,MAXJ));A0=[[],[]];deg={}
 for x in I.chain(range(4,12),range(24,36)):
  if x in ST:continue
  A0[0 if C[0,x]else 1].append(x)
  deg[x]=5-C[x,list(ST)].sum()-C[x,20:24].sum()
 if sum(deg.values())!=40 or max(deg.values())>4:return None
 lss=[]
 for s in A0:
  E=[(x,y)for x,y in I.combinations(s,2)if K[x,y]>0]
  if len(E)<10:return None
  dd={x:0 for x in s}
  for x,y in E:dd[x]+=1;dd[y]+=1
  if any(dd[x]<deg[x]for x in s):return None
  o=[]
  for ex in I.combinations(E,len(E)-10):
   d=dict(dd)
   for x,y in ex:d[x]-=1;d[y]-=1
   if all(d[x]==deg[x]for x in s):o.append(tuple(e for e in E if e not in ex))
  if not o:return None
  lss.append(o)
 return lss

def les(adeck,B,F):
 X=set(range(4,12));Y=list(range(12,20))
 nz=[sum(1<<j for j in range(36)if B[i,j])for i in range(36)]
 K=[sum(1<<j for j in range(36)if j!=i and F[i,j]==0)for i in range(36)]
 YB=[[]for _ in range(5)]
 for a,b in I.product(range(3),repeat=2):
  for A,C in I.product(I.combinations(Y[:4],a),I.combinations(Y[4:],b)):
   s=A+C;bb=sum(1<<j for j in s)
   if any(K[j]&bb for j in s):continue
   YB[a+b].append((bb,s))
 def proj(xy):
  if any(F[x,y]<=0 for x,y in I.combinations(xy,2)):return ()
  w=sum(1<<x for x in xy);f=0
  for x in xy:f|=K[x]
  m=(w&255*16).bit_count();v=[]
  for wb,y in YB[m]:
   if f&wb:continue
   z=w|wb
   if any((nb&z).bit_count()>2-int(z>>i&1)for i,nb in enumerate(nz)):continue
   v.append((z,y))
  return v
 ch0=sorted(set(I.chain.from_iterable(adeck[0])));ch1=sorted(set(I.chain.from_iterable(adeck[1])))
 ss={(a,b):proj(a+b)for a,b in I.product(ch0,ch1)}
 def matching(a,b):
  t=[sum(1<<j for j,e in enumerate(b)if ss[c,e])for c in a]
  if any(v==0 for v in t):return False
  t.sort(key=int.bit_count);tab=[0]*1024;tab[0]=1
  for i in range(1,1<<10):
   z=t[i.bit_count()-1]&i
   while z:
    j=z&-z;z-=j
    if tab[i^j]:tab[i]=1;break
  return tab[-1]>0
 return [(a,b)for a,b in I.product(*adeck)if matching(a,b)],ss

iv=[0,1,4,5,2,3,6]
def elim(M,full=False):
 C=np.array(M,int)%7;i=0;q=[];n=C.shape[1]
 for j in range(n):
  a=np.flatnonzero(C[i:,j])
  if not len(a):continue
  k=i+a[0];C[[k,i]]=C[[i,k]];C[i]=C[i]*iv[C[i,j]]%7
  C[i+1:]=(C[i+1:]-C[i+1:,j,None]*C[i,None,:])%7
  i+=1;q.append(j)
 if not full:return i
 U=np.zeros((n-len(q),n),int)
 for k,j in enumerate(sorted(set(range(n))-set(q))):
  U[k,j]=1
  for c in range(i-1,-1,-1):U[k,q[c]]=-(U[k]@C[c])%7
 return i,U

def rank_py(M):
 if not M:return 0
 Z=[list(x)for x in M];n=len(Z);r=0
 for j in range(len(Z[0])):
  z=next((k for k in range(r,n)if Z[k][j]),None)
  if z is None:continue
  Z[z],Z[r]=Z[r],Z[z]
  v=Z[r];a=iv[v[j]]
  for k in range(r+1,n):
   t=Z[k][j]*a%7
   if t:Z[k]=[(c-t*d)%7 for c,d in zip(Z[k],v)]
  r+=1
  if r==n:return r
 return r
def blare(M):
    """Exact positive pivots for an integer PSD matrix; zero row may be residual."""
    R=[list(map(int,row)) for row in M];T=list(range(len(R)));steps=[];prev=1
    while T:
        if any(R[i][i]<0 for i in T): return None
        j=next((i for i in T if R[i][i]),None)
        if j is None:
            if any(R[i][k] for i,k in I.combinations(T,2)): return None
            break
        T.remove(j);d=R[j][j];b=[(i,R[i][j])for i in T]
        for g,(i,x) in enumerate(b):
            for k,y in b[g:]:
                q,r=divmod(d*R[i][k]-x*y,prev)
                assert r==0
                R[i][k]=R[k][i]=q
        steps.append((j,d,prev,b));prev=d
    return steps,T
def appear(B,v):
    steps,T=B;p=[];v=list(map(int,v))
    for j,d,prev,b in steps:
        w=v[j];p.append(w)
        for i,x in b:
            v[i],r=divmod(d*v[i]-w*x,prev);assert r==0
    return tuple(p) if not any(v[i]for i in T) else None
def cross_real(B,px,py,s):
    for (_,d,prev,_),x,y in zip(B[0],px,py):
        s,r=divmod(d*s-x*y,prev);assert r==0
    return s

from operator import mul
def fast_prep(B,p,v):
 if p is None:return None
 steps=B[0];D=steps[-1][1] if steps else 1
 sol={}
 for (i,d,prev,b),x in zip(reversed(steps),reversed(p)):
  q,r=divmod(D*x-sum(sol[j]*w for j,w in b if j in sol),d)
  assert r==0
  sol[i]=q
 J=[i for i,d,prev,b in steps]
 return tuple(sol[j]for j in J),tuple(v[j]for j in J)
def cross_fast(D,a,b,s):
 return D*s-sum(map(mul,a[0],b[1]))
def lconfig(S,C,F,decks,pp,rank=38,maxout=1):
 G=np.zeros((39,39),int);G[:36,:36]=27*np.eye(36,dtype=int)-9*C+1
 LL=np.zeros(36,int);TT=set(S)|set(range(24,MAXJ))
 WB=np.zeros((2,36),int)
 for x in range(36):
  if 12<=x<20:LL[x]=3-C[x,list(S)].sum()
  elif 4<=x<12 or MAXJ<=x<36:
   if x not in TT:LL[x]=5-C[x,list(TT)].sum()-C[x,20:24].sum()
  for w in range(2):
   Y=list(range(12+4*w,16+4*w));HH=w+2;MM=[20+w,22+w]
   if x<4:WB[w,x]=6*int(x==HH)
   elif 20<=x<24:WB[w,x]=int((x-20)%2!=w)
   else:
    own= (12<=x<20 and (x-12)//4==w)
    Bpos=12<=x<20
    WB[w,x]=(1 if own else 2 if Bpos else 1)-C[x,MM].sum()-C[x,Y].sum()
 G[:36,36]=G[36,:36]=10-9*LL
 for w in range(2):
  G[:36,37+w]=G[37+w,:36]=6-9*WB[w]
  G[37+w,36]=G[36,37+w]=60-9*(20-LL[12+4*w:16+4*w].sum())
  G[37+w,37+w]=180
 G[36,36]=370;G[37,38]=G[38,37]=18
 b=G%7
 BL=blare(G)
 if BL is None:return None
 Bcollapse=np.zeros((31,39),int)
 Icollapse=list(range(12))+list(range(20,37))
 for i,j in enumerate(Icollapse):Bcollapse[i,j]=1
 for w in range(2):
  Bcollapse[29+w,37+w]=1;Bcollapse[29+w,12+4*w:16+4*w]=1
 GC=Bcollapse@G@Bcollapse.T
 BC=blare(GC);assert BC is not None
 C0=GC%7;C0r,U0r=elim(C0,True)
 IC=[i for i in range(31)if not any(np.flatnonzero(v)[-1]==i for v in U0r)]
 assert len(IC)==C0r
 CI=C0[np.ix_(IC,IC)].copy();CInv=np.eye(C0r,dtype=int)
 for i in range(C0r):
  j=i+int(np.flatnonzero(CI[i:,i])[0]);CI[[j,i]]=CI[[i,j]];CInv[[j,i]]=CInv[[i,j]]
  scale=iv[CI[i,i]];CI[i]=CI[i]*scale%7;CInv[i]=CInv[i]*scale%7
  ci0=CI[:,i].copy();ci0[i]=0;CI=(CI-ci0[:,None]*CI[i,None,:])%7;CInv=(CInv-ci0[:,None]*CInv[i,None,:])%7
 Ccache={};Cords={};CadjR={};Cadj7={}
 def early(v):
  codes=tuple(sorted(z&~(255<<12)for z in v))
  if codes in Ccache:return Ccache[codes]
  for z in codes:
   if z in Cords:continue
   gz=[1-9*(z>>i&1)for i in Icollapse[:-1]]+[37,-8,-8]
   a=np.array(gz,int)%7;Cords[z]=(appear(BC,gz),tuple(int(x)for x in (U0r@a)%7),a[IC],CInv@a[IC]%7)
  if any(Cords[z][0] is None for z in codes):Ccache[codes]=False;return False
  D=[];E=[];n=len(U0r)
  for i,a in enumerate(codes):
   v=Cords[a];e=[];d=[]
   for j,b in enumerate(codes):
    if j<i:e.append(E[j][i]);d.append(D[j][i]);continue
    w=Cords[b]
    ck=(a,b)
    if ck not in CadjR:
     CadjR[ck]=cross_real(BC,v[0],w[0],1+27*int(a==b))
     Cadj7[ck]=(int(a!=b)-int(v[2]@w[3]))%7
    e.append(CadjR[ck]);d.append(Cadj7[ck])
   E.append(e);D.append(d)
  R=blare(E)
  if R is None or len(BC[0])+len(R[0])>44:Ccache[codes]=False;return False
  C7=[[0]*n+[Cords[z][1][j] for z in codes]for j in range(n)]+[list(Cords[z][1])+D[j]for j,z in enumerate(codes)]
  Ccache[codes]=rank_py(C7)+C0r<=rank
  return Ccache[codes]
 nB=[1]*36+[10,6,6];nr0=np.array(nB,int)
 H0=693*np.diag(nr0)-7*np.outer(nr0,nr0)-11*G
 BH=blare(H0)
 if BH is None:return None
 HHr={};Hpd={};FHr={};FGr={};GD=BL[0][-1][1];HD=BH[0][-1][1]
 base_rank=len(BL[0])

 rb,U=elim(b,True);g=(rank-rb)//2
 if rb>rank:return None
 I0=[i for i in range(39)if not any(U[:,i]) or False] if False else [i for i in range(39)if not any(U[k,i]==1 and np.flatnonzero(U[k])[-1]==i for k in range(len(U)))]
 assert len(I0)==rb
 P=b[np.ix_(I0,I0)]%7;Inv=np.eye(rb,dtype=int)
 for i in range(rb):
  k=i+int(np.flatnonzero(P[i:,i])[0]); P[[k,i]]=P[[i,k]];Inv[[k,i]]=Inv[[i,k]]
  z=iv[P[i,i]];P[i]=P[i]*z%7;Inv[i]=Inv[i]*z%7
  for j in range(rb):
   if j==i:continue
   z=P[j,i];P[j]=(P[j]-z*P[i])%7;Inv[j]=(Inv[j]-z*Inv[i])%7
 rr=[]; nr={};blocks={};rb2={};pd={};
 def gpair(a,b):
  if a>b:a,b=b,a
  if (a,b) not in pd:pd[a,b]=cross_fast(GD,FGr[a],FGr[b],1+27*int(a==b))
  return pd[a,b]
 def hpair(a,b):
  if a>b:a,b=b,a
  if (a,b) not in Hpd:Hpd[a,b]=cross_fast(HD,FHr[a],FHr[b],378 if a==b else -18)
  return Hpd[a,b]
 def gramtest(V):
  Q=blare([[gpair(a,b)for b in V]for a in V])
  return Q is not None and base_rank+len(Q[0])<=44 and blare([[hpair(a,b)for b in V]for a in V]) is not None

 def before(L):
  Treal=blare([[gpair(a,b)for b in L]for a in L]); Hreal=blare([[hpair(a,b)for b in L]for a in L]);assert Treal is not None and Hreal is not None
  nn=len(U);n=nn+len(L)
  W=[lut[z]for z in L]
  S0=np.zeros((n,n),int)
  for i,w in enumerate(W):
   pp=w[2];S0[nn+i,:nn]=pp;S0[:nn,nn+i]=pp
   for j in range(i+1):S0[nn+i,nn+j]=S0[nn+j,nn+i]=cross(L[i],L[j])
  rk,V=elim(S0,True)
  slack=rank-rb-rk;assert slack>=0
  P0=None
  if slack==0 and rk:
   idx=[j for j in range(n)if not any(np.flatnonzero(v)[-1]==j for v in V)]
   assert len(idx)==rk
   H=S0[np.ix_(idx,idx)].copy();Vinv=np.eye(rk,dtype=int)
   for i in range(rk):
    j=i+int(np.flatnonzero(H[i:,i])[0]);H[[j,i]]=H[[i,j]];Vinv[[j,i]]=Vinv[[i,j]]
    q=iv[H[i,i]];H[i]=H[i]*q%7;Vinv[i]=Vinv[i]*q%7
    t=H[:,i].copy();t[i]=0
    H=(H-t[:,None]*H[i,None,:])%7;Vinv=(Vinv-t[:,None]*Vinv[i,None,:])%7
   P0=(idx,Vinv)
  return Treal,Hreal,slack,V,P0
 def admit(z,L,Q):
  Treal,Hreal,slack,V,P0=Q
  for P,re,maxrk in ((Treal,gpair,44-base_rank),(Hreal,hpair,100)):
   p=appear(P,[re(z,a)for a in L])
   if p is None:return False
   k=cross_real(P,p,p,re(z,z))
   if k<0 or (k>0 and len(P[0])>=maxrk):return False
  if slack>=2:return True
  z0=np.array(list(lut[z][2])+[cross(z,a)for a in L],int)
  if np.any((V@z0)%7):return False
  if slack:return True
  if P0 is not None:
   ii,N=P0;x=z0[ii];return (cross(z,z)-int(x@N@x))%7==0
  return cross(z,z)==0
 def cross(a,b):
  if a>b:a,b=b,a
  if (a,b) not in blocks:
   blocks[a,b]=(int(a!=b)-sum(x*y for x,y in zip(nr[a][0],nr[b][1])))%7
  return blocks[a,b]
 U0=tuple(int(x)%7 for x in U.sum(axis=1));Us=tuple(tuple(int(x)for x in z)for z in U.T)
 yc=[3-C[i,list(S)].sum()for i in range(12,20)]
 lut={}
 def data(z,y):
  if z in lut:return lut[z]
  ids=tuple(i for i in range(36)if z>>i&1)
  sy=[1-2*(z>>i&1)for i in range(36)]+[9]+[6-2*(2-sum(1 for k in y if (k-12)//4==w))for w in range(2)]
  proj=tuple(int(x)for x in (U@sy)%7)
  x1=x2=0
  for i,j in I.combinations(ids,2):
   if F[i,j]==1:x1|=1<<(36*i+j)
   else:x2|=1<<(36*i+j)
  out=(z,y,proj,x1,x2);lut[z]=out
  a=tuple(sy[i]for i in I0);nr[z]=a,tuple(int(x)for x in (Inv@a)%7)
  gz=[1-9*(z>>i&1)for i in range(36)]+[37]+[6-9*(2-sum(1 for k in y if (k-12)//4==w))for w in range(2)]
  rb2[z]=appear(BL,gz)
  v=[693*int(i==36)-7*nB[i]-11*gz[i]for i in range(39)]
  HHr[z]=appear(BH,v)
  FGr[z]=fast_prep(BL,rb2[z],gz)
  FHr[z]=fast_prep(BH,HHr[z],v)
  if FGr[z] is not None:assert cross_fast(GD,FGr[z],FGr[z],28)==cross_real(BL,rb2[z],rb2[z],28)
  if FHr[z] is not None:assert cross_fast(HD,FHr[z],FHr[z],378)==cross_real(BH,HHr[z],HHr[z],378)
  return out
 def app(B,v):
  if not any(v):return B
  for k,w in B:
   a=v[k]
   if a:v=tuple((x-a*y)%7 for x,y in zip(v,w))
  if not any(v):return B
  if len(B)>=g:return None
  k=next(i for i,vv in enumerate(v)if vv)
  return B+((k,tuple(iv[v[k]]*x%7 for x in v)),)
 # A candidate mask has fixed left and right A-wing pairs; pools for all
 # decks are materialized once. Pairwise checks are cached on these masks.
 adj=[sum(1<<j for j in range(36)if C[i,j])for i in range(36)];ln=[]
 for i in range(36):
  N=[j for j in range(36)if C[i,j]];d=len(N)+int(LL[i]);q=d-7-sum(int(C[j,k])for j,k in I.combinations(N,2))
  if q>0:ln.append((i,adj[i],q))
 lnNeed=[q for i,ai,q in ln];lnDom=[0]*len(ln)
 cands=[];pool={};hasY=[0]*8;byLeft={};byRight={};allset=0
 for key, vals in pp.items():
  ee=[]
  for z,y in vals:
   if z.bit_count()==8 and not any((z>>j&1)and z&adj[j] for j in range(36)):continue
   d=data(z,y)
   if rb2[z] is None or HHr[z] is None or gpair(z,z)<0 or hpair(z,z)<0:continue
   k=len(cands);bit=1<<k;cands.append(d)
   for j,(p,ai,q)in enumerate(ln):
    if (z>>p&1)and z&ai:lnDom[j]|=bit
   for j in y:hasY[j-12]|=bit
   byLeft[key[0]]=byLeft.get(key[0],0)|bit
   byRight[key[1]]=byRight.get(key[1],0)|bit
   ee.append(k);allset|=bit
  pool[key]=ee
 denied={}
 def compmask(k,domains):
  seen,bad=denied.get(k,(0,0));news=domains&~seen
  seen|=news
  z,y,zz,oo,pp1=cands[k]
  while news:
   b=news&-news;news-=b
   z1,y1,zz1,oo1,pp2=cands[b.bit_length()-1]
   if (oo&oo1 or (z&z1).bit_count()>2 or
       gpair(z,z1)**2>gpair(z,z)*gpair(z1,z1) or
       hpair(z,z1)**2>hpair(z,z)*hpair(z1,z1)):
    bad|=b
  denied[k]=(seen,bad)
  return bad
 # Store pairs in bitsets independent of point-mask domains.
 aa=sorted(set(x for x,y in pp));zz=sorted(set(y for x,y in pp))
 aia={a:i for i,a in enumerate(aa)};ziz={a:i for i,a in enumerate(zz)}
 aadd=[byLeft.get(a,0)for a in aa];zadd=[byRight.get(a,0)for a in zz]
 ai=[-1]*len(cands);zi=[-1]*len(cands)
 for (x,y),V0 in pool.items():
  for k in V0:ai[k]=aia[x];zi[k]=ziz[y]
 def bits(n):
  while n:
   w=n&-n;n-=w;yield w.bit_length()-1
 CC=[(sum(1<<aia[x]for x in A),sum(1<<ziz[y]for y in B))for A,B in decks]
 def dfs(cases,dom,one,two,L,bb):
  if len(L)==10:
   return L if not any(yc) and max(lnNeed,default=0)<=0 else None
  ctest=before(L)
  if ctest[2]<=1:
   zs=[];idx=[]
   for i in bits(dom):
    z=cands[i][0]
    if two&cands[i][4]:continue
    zs.append(list(lut[z][2])+[cross(z,a)for a in L]);idx.append(i)
   if not idx:return None
   Z=np.array(zs,int);keep=~np.any((Z@ctest[3].T)%7,axis=1)
   if ctest[2]==0:
    if ctest[4] is not None:
     pp,ii=ctest[4];X=Z[:,pp];K=(X@ii*X).sum(axis=1)%7
    else:K=np.zeros(len(Z),int)
    keep&=(K==[cross(cands[i][0],cands[i][0])for i in idx])
   dom=sum(1<<i for i,k in zip(idx,keep)if k)
   if not dom:return None
  aDom=[dom&x for x in aadd];zDom=[dom&x for x in zadd]
  aLive=sum(1<<j for j,w in enumerate(aDom)if w);zLive=sum(1<<j for j,w in enumerate(zDom)if w)
  cases=[(A,B)for A,B in cases if A&~aLive==0 and B&~zLive==0]
  if not cases:return None
  c2=[]
  for A,B in cases:
   cc=[aDom[j]for j in bits(A)]
   if any(y<sum(not(b&~hasY[j])for b in cc)or y>sum(bool(b&hasY[j])for b in cc)for j,y in enumerate(yc)):continue
   if any(y>sum(bool(b&lnDom[j])for b in cc)for j,y in enumerate(lnNeed)if y>0):continue
   if len(L)>=5:
    ok=True
    for z in L[-2:]:
     target=-sum(gpair(z,t)for t in L);lo=hi=0
     for D0 in cc:
      vals=[gpair(z,cands[j][0])for j in bits(D0)]
      lo+=min(vals);hi+=max(vals)
     if not(lo<=target<=hi):ok=False;break
    if not ok:continue
   c2.append((A,B))
  cases=c2
  if not cases:return None
  aMust=cases[0][0];zMust=cases[0][1];aMay=zMay=0;cover=0
  for A,B in cases:
   aMust&=A;zMust&=B;aMay|=A;zMay|=B
   aa0=zz0=0
   for j in bits(A):aa0|=aDom[j]
   for j in bits(B):zz0|=zDom[j]
   cover|=aa0&zz0
  aL=[(aDom[j]&cover,j,0,True)for j in bits(aMust)]+[(zDom[j]&cover,j,1,True)for j in bits(zMust)]
  if not aL:aL=[(aDom[j]&cover,j,0,False)for j in bits(aMay)]+[(zDom[j]&cover,j,1,False)for j in bits(zMay)]
  best,jj,ia,mandatory=min(aL,key=lambda z:z[0].bit_count())
  if not mandatory:
   subcases=[(A,B)for A,B in cases if not ((A,B)[ia]>>jj&1)]
   if subcases:
    q=dfs(subcases,cover&~best,one,two,L,bb)
    if q:return q
  for k in bits(best):
   z,y,proj,o,p=cands[k]
   if two&p:continue
   nn=app(bb,proj)
   if nn is None or not early(L+(z,)) or not admit(z,L,ctest):continue
   sa=1<<ai[k];sb=1<<zi[k]
   subcases=[(A^sa,B^sb)for A,B in cases if A&sa and B&sb]
   if not subcases:continue
   more=cover&~(aadd[ai[k]]|zadd[zi[k]])
   more&=~compmask(k,more)
   for j in y:
    yc[j-12]-=1
    if yc[j-12]==0:more&=~hasY[j-12]
   for j,a0 in enumerate(lnDom):
    if a0>>k&1:lnNeed[j]-=1
   q=dfs(subcases,more,one|p,two|(one&p),L+(z,),nn)
   for j,a0 in enumerate(lnDom):
    if a0>>k&1:lnNeed[j]+=1
   for j in y:yc[j-12]+=1
   if q:return q
  return None
 for j,y in enumerate(yc):
  if not y:allset&=~hasY[j]
 return dfs(CC,allset,0,0,(),())



PARTS=((1,1,1,1),(2,1,1),(2,2),(3,1),(4,))
def run(part,start=1,stop=1<<29,count_only=False):
    n28=n36=na=npd=nc=examined=0
    found=[]
    for S,r,B,K in reps(part):
        if sum(x<8 for x in S)!=2:continue
        n28+=1
        keys=set();group=stab(part,r)
        for v,W in extend(S,r,B):
            key=vkey(v,group)
            if key in keys:continue
            keys.add(key);n36+=1
            D,F=base36(S,r,B,v,W);out=adeck(S,r,D,F,W)
            if out is None:continue
            na+=1
            if blare(27*np.eye(36,dtype=int)-9*D+1) is None:continue
            npd+=1
            o,ss=les(out,D,F)
            if not o:continue
            nc+=1
            if count_only or nc<start or nc>stop:continue
            print('TRY',part,nc,len(o),flush=True)
            Q=lconfig(S,D,F,o,ss);examined+=1
            print('DONE',part,nc,bool(Q),flush=True)
            if Q:
                found.append((nc,S,r,v,Q))
                print("RESIDUAL",part,found[-1],flush=True)
            if examined%20==0:print("STEP",part,nc,examined,len(found),flush=True)
    print("END",part,(n28,n36,na,npd,nc),(start,stop,examined,len(found)),flush=True)
    return found


def reps_general(part,t,mode):
 B20=core(part); AUT=autom(part); X=set(range(4,12))
 def bkey(r1,r2,f):
  R1=tuple(sorted((f[a],f[b],f[g])for a,b,g in r1))
  R2=tuple(sorted(tuple(sorted((min(f[a],f[b]),max(f[a],f[b]),f[g])for a,b,g in block))for block in r2))
  return R1,R2
 seen=set();m=32-t
 for S0 in I.combinations(sorted(X),t):
  s=[sum(i//4-1==g for i in S0)for g in (0,1)]
  if mode>=0 and min(s)!=mode:continue
  S=min(tuple(sorted(f[i]for i in S0))for f in AUT)
  if S!=S0:continue
  Y0=sorted(X-set(S));AUS=[f for f in AUT if tuple(sorted(f[i]for i in S))==S]
  P=np.zeros((m,m),int);P[:20,:20]=B20
  def link(B,i,j):B[i,j]=B[j,i]=1
  for p,h in I.product(range(2),range(2)):
   i=20+2*p+h;link(P,i,p);link(P,i,2+h)
  for i in range(t,8-t,2):link(P,24+i,25+i)
  def ok(B):return (12*np.eye(len(B),dtype=int)+2-B-B@B).min()>=0
  def add(B,k,row):
   a,b,g=row
   R=B.copy()
   for i in (a,b,g):link(R,24+k,i)
   return R if ok(R)else None
  opts=[]
  for a in S:
   opts.append([(a,b,g)for b in Y0 for g in (0,1)])
  pair_opts=[]
  for g,h in I.combinations_with_replacement(range(2),2):
   if g==h==0 and s[0]>=3 or g==h==1 and s[1]>=3:continue
   q0=[(a,b,g)for a,b in I.combinations(Y0,2)if int(a//4-1==g)+int(b//4-1==g)==int(g!=h)]
   q1=[(a,b,h)for a,b in I.combinations(Y0,2)if int(a//4-1==h)+int(b//4-1==h)==int(g!=h)]
   pair_opts.extend((r,s)for r,s in I.product(q0,q1)if g<h or r<=s)
  pair_opts=sorted(pair_opts)
  sr=[0,0];jr=[0,0];rr=[0,0];ci=[0,0];cnt={a:0 for a in X}
  def r1(B,R):
   i=len(R)
   if i==t:
    yield from r2(B,R,(),0);return
   for a,b,g in opts[i]:
    own=int(a//4-1==g)+int(b//4-1==g)
    if own>1 or cnt[b]>=3 or jr[g]>=4-s[g]:continue
    h=g if own==0 else 1-g
    is_same=(a//4-1==g)
    if rr[h]>=s[h] or sr[g]+is_same>1 or ci[g]+int(h==g)>1:continue
    M=add(B,i,(a,b,g))
    if M is None:continue
    rr[h]+=1;jr[g]+=1;sr[g]+=is_same;ci[g]+=int(h==g);cnt[a]+=1;cnt[b]+=1
    yield from r1(M,R+((a,b,g),))
    rr[h]-=1;jr[g]-=1;sr[g]-=is_same;ci[g]-=int(h==g);cnt[a]-=1;cnt[b]-=1
  def r2(B,R,J,start):
   i=len(J)
   if i==4-t:
    if rr!=s or sr[0]!=sr[1] or ci!=[1,1] or any(cnt[x]==0 for x in Y0):return
    key=min(bkey(R,J,f)for f in AUS)
    if key in seen:return
    seen.add(key)
    yield S,R,J,B,dict(cnt);return
   for pi in range(start,len(pair_opts)):
    L=pair_opts[pi]
    a,b,g=L[0];c,d,h=L[1]
    if jr[g]+1+int(h==g)>4-s[g] or g!=h and jr[h]+1>4-s[h] or g==h and (sr[g]>=1 or ci[g]>=1):continue
    sites=[a,b,c,d]
    if any(cnt[x]+sites.count(x)>3 for x in sites):continue
    M=add(B,t+2*i,L[0])
    if M is None:continue
    M=add(M,t+2*i+1,L[1])
    if M is None:continue
    jr[g]+=1;jr[h]+=1
    if g==h:sr[g]+=1;ci[g]+=1
    for x in sites:cnt[x]+=1
    yield from r2(M,R,J+(L,),pi)
    for x in sites:cnt[x]-=1
    if g==h:sr[g]-=1;ci[g]-=1
    jr[g]-=1;jr[h]-=1
  yield from r1(P,())
def ext_general(t,S,R,J,B,oldcnt):
 m=len(B);X=range(4,12)
 HH=[sum(1<<j for j in range(m)if B[i,j])for i in range(m)]
 Q=12*np.eye(m,dtype=int)+2-B-B@B
 WW=[];L=[[i for i in X if i//4-1==g]for g in range(2)]
 for i,(a,b,g) in enumerate(R):
  own=(a//4-1==g)+(b//4-1==g)
  WW.append((1-g if own else g,24+i,int(bool(own))))
 for i in range(20,24):WW.append((1-(i-20)//2,i,1))
 cand=[]
 for g,a,mix in WW:
  v=[]
  for x,y in (I.product(L[0],L[1])if mix else I.combinations(L[1-g],2)):
   z=(1<<g)|(1<<a)|(1<<x)|(1<<y)
   if any(Q[i,j]<=0 for i,j in I.combinations((g,a,x,y),2)):continue
   if any((nb&z).bit_count()>2-int(z>>i&1)for i,nb in enumerate(HH)):continue
   v.append((x,y,z))
  cand.append(v)
 order=sorted(range(len(cand)),key=lambda i:len(cand[i]));ans=[None]*len(order)
 cnt={x:3-oldcnt[x]for x in X}
 def dfs(k):
  if k==len(order):
   C=np.zeros((36,36),int);C[:m,:m]=B
   for i,(a,b,z)in enumerate(ans,m):
    for j in range(m):
     if z>>j&1:C[i,j]=C[j,i]=1
   yield C,12*np.eye(36,dtype=int)+2-C-C@C,tuple(ans)
   return
  i=order[k];g,a,mix=WW[i]
  for x,y,z in cand[i]:
   if not cnt[x] or not cnt[y]:continue
   pairs=list(I.combinations((g,a,x,y),2))
   if any(Q[i,j]<=0 for i,j in pairs):continue
   if any((z&ans[j][2]).bit_count()>2 for j in order[:k]):continue
   for a0,b0 in pairs:Q[a0,b0]-=1;Q[b0,a0]-=1
   cnt[x]-=1;cnt[y]-=1;ans[i]=(x,y,z)
   yield from dfs(k+1)
   cnt[x]+=1;cnt[y]+=1
   for a0,b0 in pairs:Q[a0,b0]+=1;Q[b0,a0]+=1
 yield from dfs(0)
def scan_general(t,part,mode,start=1,stop=10**9,do_search=1):
 n0=n1=n2=n3=n4=done=0
 for S,R,J,B,zc in reps_general(part,t,mode):
  n0+=1
  for C,F,v in ext_general(t,S,R,J,B,zc):
   n1+=1;A=adeck(S,R,C,F,())
   if A is None:continue
   n2+=1
   if blare(27*np.eye(36,dtype=int)-9*C+1)is None:continue
   n3+=1;dd,ss=les(A,C,F)
   if not dd:continue
   n4+=1
   if do_search and start<=n4<=stop:
    print("TRY",t,part,n4,len(dd),flush=True)
    G=lconfig(S,C,F,dd,ss)
    print("DONE",t,part,n4,bool(G),flush=True);done+=1
    if G:print("RESIDUAL",S,R,J,v,G,flush=True);return
   if n4%500==0:print("MID",t,part,(n0,n1,n2,n3,n4,done),flush=True)
 print("END",t,part,mode,(n0,n1,n2,n3,n4,done),flush=True)
def items(t,part,first,last):
 global MAXJ
 MAXJ=32-t
 count=0
 for S,R,J,B,zc in reps_general(PARTS[part],t,1):
  for C,F,v in ext_general(t,S,R,J,B,zc):
   A=adeck(S,R,C,F,())
   if A is None or blare(27*np.eye(36,dtype=int)-9*C+1)is None:continue
   dd,ss=les(A,C,F)
   if not dd:continue
   count+=1
   if first<=count<=last:yield t,part,count,S,C,F,dd,ss
 assert count>=last
def run_one(z):
 global MAXJ
 t,part,n,S,C,F,dd,ss=z
 MAXJ=32-t
 return part,n,lconfig(S,C,F,dd,ss)
if __name__=='__main__':
 import sys,multiprocessing as M
 ops=list(map(int,sys.argv[2:]));ranges=[tuple(ops[i:i+3])for i in range(0,len(ops),3)]
 print("RANGES",ranges,flush=True)
 T={(p,i)for p,a,b in ranges for i in range(a,b+1)}
 def tasks():
  for p,a,b in ranges:yield from items(3,p,a,b)
 with M.get_context("fork").Pool(int(sys.argv[1])) as P:
  for p,n,r in P.imap_unordered(run_one,tasks(),chunksize=1):
   print("DONE",p,n,bool(r),flush=True)
   assert (p,n)in T
   T.remove((p,n))
   if r:
    print("RESIDUAL",p,n,r,flush=True);raise SystemExit(1)
 assert not T
 print("ALL CLOSED",ranges,flush=True)
