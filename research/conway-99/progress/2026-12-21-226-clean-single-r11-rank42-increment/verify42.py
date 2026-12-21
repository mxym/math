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

PARTS=((1,1,1,1),(2,1,1),(2,2),(3,1),(4,))

def reps_general(part,t,mode):
 B20=core(part); AUT=autom(part); X=set(range(4,12))
 AUT=[f for f in AUT if f[2]==2]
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
    if rr!=s or sr[0]!=sr[1] or ci!=[1,1]:return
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

def cs_extras(S,C,F,Gm):
 if any(C[k,x]for k in (33,35)for x in S):return
 C=np.asarray(C,int);A0=list(range(29,32))+[32,34]; Yh=range(12,16);Yz=range(16,20)
 Q0=tuple(y for y in Yz if not any(C[y,s]for s in S))
 if len(Q0)<2:return
 G0=27*np.eye(36,dtype=int)-9*C+1
 H0=693*np.eye(36,dtype=int)-7-11*G0
 Hm=blare(H0)
 if Gm is None or Hm is None:return
 dg=Gm[0][-1][1];dh=Hm[0][-1][1]
 cache={}
 def proj(z):
  if z not in cache:
   g=[1-9*(z>>j&1)for j in range(36)];h=[-7-11*x for x in g]
   u=appear(Gm,g);v=appear(Hm,h)
   if u is None or v is None:cache[z]=None
   else:
    Gd=cross_real(Gm,u,u,28);Hd=cross_real(Hm,v,v,378)
    cache[z]=(fast_prep(Gm,u,g),fast_prep(Hm,v,h),Gd,Hd) if Gd>=0 and Hd>=0 else None
  return cache[z]
 H=[sum(1<<i for i,v in enumerate(row)if v)for row in C]
 for Q in I.combinations(Q0,2):
  W=[]
  Ap=[x for x in A0 if C[0,x]];Aq=[x for x in A0 if C[1,x]]
  for p,q in I.product(Ap,Aq):
   for mate in [-1]+[y for y in Yz if y not in Q]:
    for Y in I.combinations(Yh,1 if mate>=0 else 2):
     ids=(3,p,q)+Y+((mate,)if mate>=0 else())
     z=sum(1<<i for i in ids)
     if any(F[i,j]<=0 for i,j in I.combinations(ids,2)):continue
     if any((v&z).bit_count()>2-int(z>>i&1)for i,v in enumerate(H)):continue
     pinfo=proj(z)
     if pinfo is not None:W.append((ids,int(mate>=0),pinfo))
  for (A,a,u),(B,b,v) in I.combinations(W,2):
   if not(a or b) or len(set(A)&set(B))>2:continue
   if cross_fast(dg,u[0],v[0],1)**2>u[2]*v[2] or cross_fast(dh,u[1],v[1],-18)**2>u[3]*v[3]:continue
   D=np.zeros((38,38),int);D[:36,:36]=C
   for j,P in enumerate((A,B),36):
    for i in P:D[j,i]=D[i,j]=1
   J=12*np.eye(38,dtype=int)+2-D-D@D
   if J.min()<0:continue
   yield D,J,Q,(a,b)

def cs_context(S,C,F,Q,V,rank=42):
 N=38
 Y=list(range(12,20));TT=set(S)|set(range(24,29))|{33,35}
 Bneg=set(Q)|{36,37};A=[tuple(x for x in I.chain(range(4,12),range(24,36))if C[p,x])for p in range(2)]
 LL=np.zeros(N,dtype=int)
 for x in I.chain(*A):
  if x not in TT:LL[x]=5-sum(C[x,j]for j in TT|Bneg|set(range(20,24)))
 for x in Y:
  if x not in Bneg:LL[x]=4-int(x<16)-sum(C[x,j]for j in TT|Bneg|set(range(20,24)))
 if (LL<0).any() or sum(LL[x]for x in I.chain(*A))!=20:return None
 for i in range(2):
  if sum(LL[x]for x in A[i])!=10:return None
 Wing=[]
 for p in range(2):
  q=[x for x in A[p]if x not in TT]
  assert len(q)==5
  E=[(x,z)for x,z in I.combinations(q,2)if F[x,z]>0 and LL[x]>0 and LL[z]>0]
  rr=[]
  for T in I.combinations(E,5):
   if all(sum(x in z for z in T)==LL[x]for x in q):rr.append(tuple(T))
  if not rr:return None
  Wing.append(rr)
 WB=np.zeros((N,2),dtype=int)
 for x in range(36):
  for w in range(2):
   Y0=list(range(12+4*w,16+4*w));HH=w+2;MM=[20+w,22+w]
   if x<4:WB[x,w]=6*int(x==HH)
   elif 20<=x<24:WB[x,w]=int((x-20)%2!=w)
   else:
    own=12<=x<20 and (x-12)//4==w; Bpos=12<=x<20
    WB[x,w]=(1 if own else 2 if Bpos else 1)-C[x,MM].sum()-C[x,Y0].sum()
  WB[x,1]-=C[x,36:38].sum()
 for x,v in enumerate(V,36):WB[x]=(v,1-v)
 if (WB<0).any():return None
 WE=np.zeros((3,3),dtype=int);WE[1,1]=2;WE[2,2]=2*(sum(V)-1);WE[1,2]=WE[2,1]=2-sum(V)
 for w in range(2):WE[0,1+w]=WE[1+w,0]=10-LL[12+4*w:16+4*w].sum()
 if (WE<0).any():return None
 E=np.zeros((41,41),dtype=int);E[:38,:38]=C;E[:38,38]=E[38,:38]=LL
 E[:38,39:41]=WB;E[39:41,:38]=WB.T;E[38:41,38:41]=WE
 v=np.array([1]*38+[5,6,4],dtype=int)
 G=27*np.diag(v)-9*E+np.outer(v,v)
 H=693*np.diag(v)-7*np.outer(v,v)-11*G
 BL=blare(G);BH=blare(H)
 if BL is None or BH is None:return None
 b=G%7
 rb,U=elim(b,True)
 if rb>rank:return None
 return LL,Wing,WB,E,v,G,H,BL,BH,b,rb,U

def cs_l_search(S,C,F,Q,V,z0,rank=42):
 N=38;Y=range(12,20)
 LL,Wing,WB,E,v,G,H,BL,BH,b,rb,U=z0
 I0=[i for i in range(41)if not any(U[k,i]==1 and np.flatnonzero(U[k])[-1]==i for k in range(len(U)))]
 assert len(I0)==rb
 P=b[np.ix_(I0,I0)]%7;Inv=np.eye(rb,dtype=int)
 for i in range(rb):
  k=i+int(np.flatnonzero(P[i:,i])[0]);P[[k,i]]=P[[i,k]];Inv[[k,i]]=Inv[[i,k]]
  z=iv[P[i,i]];P[i]=P[i]*z%7;Inv[i]=Inv[i]*z%7
  k1=P[:,i].copy();k1[i]=0
  P=(P-k1[:,None]*P[i,None,:])%7;Inv=(Inv-k1[:,None]*Inv[i,None,:])%7
 Y0=[set(range(12,16)),set(range(16,20))-set(Q)]
 Nbit=[sum(1<<k for k in range(N)if C[i,k])for i in range(N)]
 Fbad=[sum(1<<j for j in range(N)if i!=j and not F[i,j])for i in range(N)]
 GG=BL[0][-1][1];HH=BH[0][-1][1]
 props={};cache={}
 def pack(z):
  if z in props:return props[z]
  I0z=tuple(j for j in range(N)if z>>j&1);k=[sum(j in y for j in I0z)for y in Y0]
  Gz=[1-9*(z>>j&1)for j in range(N)]+[32,6-9*(2-k[0]),4-9*(2-k[1])]
  Hz=[int(693*int(j==38)-7*v[j]-11*Gz[j])for j in range(41)]
  t=appear(BL,Gz);w=appear(BH,Hz)
  if t is None or w is None or cross_real(BL,t,t,28)<0 or cross_real(BH,w,w,378)<0:props[z]=None;return None
  Fg=fast_prep(BL,t,Gz);Fh=fast_prep(BH,w,Hz)
  g=np.array(Gz,int)%7;gx=g[I0];gy=Inv@gx%7;gu=U@g%7
  if (rank-rb)<2 and np.any(gu):props[z]=None;return None
  Oo=0;Tw=0
  for i,j in I.combinations(I0z,2):
   if F[i,j]==1:Oo|=1<<(N*i+j)
   else:Tw|=1<<(N*i+j)
  prop=(Fg,Fh,gx,gy,gu,Oo,Tw,tuple(j for j in I0z if 12<=j<20))
  props[z]=prop;return prop
 def pair(z,w):
  x,y=sorted((z,w))
  if (x,y) in cache:return cache[x,y]
  Ux,Vx,ax,bx,cx,*_=props[x];Uy,Vy,ay,by,cy,*_=props[y]
  t=(cross_fast(GG,Ux,Uy,1+27*int(x==y)),cross_fast(HH,Vx,Vy,378 if x==y else -18),(int(x!=y)-int(ax@by))%7)
  cache[x,y]=t
  return t
 e0,e1=map(lambda x:sorted(set(I.chain.from_iterable(x))),Wing)
 cands={}
 for a,b in I.product(e0,e1):
  S0=a+b;zz=sum(1<<v for v in S0)
  if any(Fbad[v]&zz for v in S0):continue
  n0=sum(4<=i<12 for i in S0)
  for k0 in range(max(0,n0-2),min(2,n0)+1):
   k1=n0-k0
   for q0,q1 in I.product(I.combinations(sorted(Y0[0]),k0),I.combinations(sorted(Y0[1]),k1)):
    zs=zz|sum(1<<j for j in q0+q1)
    if any(Fbad[i]&zs for i in S0+q0+q1):continue
    if any((nb&zs).bit_count()>2-int(zs>>i&1)for i,nb in enumerate(Nbit)):continue
    if pack(zs) is not None:cands.setdefault((a,b),[]).append(zs)
 def admit(z,L,one,two,rem):
  pa=props[z];ys=pa[-1]
  if any(not rem[y]for y in ys) or two&pa[6]:return False
  for u in L:
   if (u&z).bit_count()>2 or props[u][5]&pa[5]:return False
  T=L+(z,);Q=[[pair(u,w)for w in T]for u in T]
  p=blare([[x[0]for x in v]for v in Q])
  if p is None or len(p[0])+len(BL[0])>44:return False
  if blare([[x[1]for x in v]for v in Q]) is None:return False
  U0=len(U);k=len(T)
  S0=[[0]*U0+[int(props[w][4][i])for w in T]for i in range(U0)]
  S0+=[list(props[u][4])+[x[2]for x in row]for u,row in zip(T,Q)]
  return rb+rank_py(S0)<=rank
 def dfs(a,b,L,one,two,rem):
  if not a:
   if any(rem):return None
   possible=cs_w_candidates(S,C,F,Q,V,z0,L)
   print("W DARK CS",bool(possible),flush=True)
   return L if possible else None
  def opts(x):
   return [(y,z)for y in b for z in cands.get((x,y),())if all(rem[t] for t in props[z][-1])]
  can=[opts(x)for x in a]
  i=min(range(len(a)),key=lambda i:len(can[i]))
  for y,z in can[i]:
   if not admit(z,L,one,two,rem):continue
   rem0=rem.copy();pr=props[z]
   for t in pr[-1]:rem0[t]-=1
   r=dfs(a[:i]+a[i+1:],tuple(w for w in b if w!=y),L+(z,),one|pr[6],two|(one&pr[6]),rem0)
   if r:return r
 for a,b in I.product(*Wing):
  if any(not any((w,x)in cands for x in b)for w in a)or any(not any((w,x)in cands for w in a)for x in b):continue
  rem=[0]*N
  for y in Y:rem[y]=int(LL[y])
  r=dfs(a,b,(),0,0,rem)
  if r:return r

def scan_cs(part,start=1,end=10**9,search=1,stopgen=10**9,jlo=1,jhi=10**9):
 n0=n1=n2=n3=n4=n5=0
 for S,R,J,C0,zc in reps_general(part,3,1):
  n0+=1
  if n0>min(stopgen,jhi):break
  if n0<jlo:continue
  if n0%64==0:print('GEN CS',part,n0,(n1,n2,n3,n4,n5),flush=True)
  for C,F,v in ext_general(3,S,R,J,C0,zc):
   n1+=1
   Gm=blare(27*np.eye(36,dtype=int)-9*C+1)
   if Gm is None:continue
   n2+=1
   for D,J2,Q,X in cs_extras(S,C,F,Gm):
    n3+=1
    z0=cs_context(S,D,J2,Q,X)
    if z0 is None:continue
    n4+=1
    if search and start<=n4<=end:
     print("TRY CS",part,n0,n4,flush=True)
     h=cs_l_search(S,D,J2,Q,X,z0);n5+=1
     print("DONE CS",part,n0,n4,bool(h),flush=True)
     if h:
      print("RESIDUAL CS",tuple(S),R,J,v,Q,X,D.tolist(),h,flush=True)
      raise SystemExit(2)
    if n4%500==0:print("MID CS",part,(n0,n1,n2,n3,n4,n5),flush=True)
 print("END CS",part,(jlo,min(n0,jhi)),(max(0,min(n0,jhi)-jlo+1),n1,n2,n3,n4,n5),flush=True)

def cs_w_candidates(S,C,F,Q,V,z0,L,rank=42,verbose=False):
 LL,wing,WB,E,v,G,H,_,_,_,_,_=z0
 n=43
 B=np.zeros((n,n),dtype=int);B[:38,:38]=C
 for i,z in enumerate(L,38):
  for j in range(38):
   if (z>>j)&1:B[i,j]=B[j,i]=1
 F=12*np.eye(n,dtype=int)+2-B-B@B
 if F.min()<0:return None
 # All the original singletons, then L as individuals, then W_h and W_z' sums.
 G=np.zeros((n+2,n+2),dtype=int)
 G[:n,:n]=27*np.eye(n,dtype=int)-9*B+1
 G[:38,n:]=z0[5][:38,39:41];G[n:,:38]=G[:38,n:].T
 for i,z in enumerate(L,38):
  for a in range(2):
   t=2-sum((z>>j)&1 for j in range(12+4*a,16+4*a))
   G[i,n+a]=G[n+a,i]=(6-2*a)-9*t
 G[n:,n:]=z0[5][39:41,39:41]
 v=np.array([1]*n+[6,4],dtype=int)
 H=693*np.diag(v)-7*np.outer(v,v)-11*G
 GL=blare(G);HL=blare(H)
 if GL is None or HL is None:return None
 M=G%7;r,U=elim(M,True)
 if r>rank:return None
 Ip=[j for j in range(len(M))if not any(np.flatnonzero(x)[-1]==j for x in U)]
 P=M[np.ix_(Ip,Ip)]%7;inv=np.eye(r,dtype=int)
 for i in range(r):
  k=i+int(np.flatnonzero(P[i:,i])[0]);P[[k,i]]=P[[i,k]];inv[[k,i]]=inv[[i,k]]
  z=iv[P[i,i]];P[i]=P[i]*z%7;inv[i]=inv[i]*z%7
  k1=P[:,i].copy();k1[i]=0
  P=(P-k1[:,None]*P[i,None,:])%7;inv=(inv-k1[:,None]*inv[i,None,:])%7
 neg={2,*Q,*S,33,35,*range(20,29),36,37}
 NB=[sum(1<<i for i,z in enumerate(row)if z)for row in B]
 Fbad=[sum(1<<j for j,k in enumerate(row)if i!=j and k<=0)for i,row in enumerate(F)]
 cap=(set(range(20,24)))
 output=[]
 for which in (0,1):
  own=2+which
  opp=5-own
  Ap=[x for x in range(20,36)if C[x,0]and (x not in cap or C[x,opp])]
  Aq=[x for x in range(20,36)if C[x,1]and (x not in cap or C[x,opp])]
  ownY=tuple(range(12+4*which,16+4*which));oppY=tuple(range(16-4*which,20-4*which))
  ownV=(36,37)if which==1 else ()
  oppV=()if which==1 else (36,37)
  candidates=set()
  for a,b in I.product(Ap,Aq):
   k=int(a in cap)+int(b in cap)
   if k>1:continue
   for ownMate in ownY+ownV+(-1,):
    ownW=int(ownMate not in ownY)
    crossW=1-k-ownW
    if crossW<0:continue
    crossY=2-k-crossW
    for other in (oppV+(-1,))if crossW else (-2,):
     for YY in I.combinations(oppY,crossY):
      inds=(own,a,b)+tuple(x for x in (ownMate,other)if x>=0)+YY
      m=4-len(set(inds)&neg)
      if not 0<=m<=5:continue
      for LL0 in I.combinations(range(38,n),m):
       J=inds+LL0;bits=sum(1<<i for i in J)
       if any(Fbad[i]&bits for i in J):continue
       if any((b&bits).bit_count()>2-int(bits>>i&1)for i,b in enumerate(NB)):continue
       more=[0,0];more[which]=int(ownMate==-1);more[1-which]=int(other==-1)
       g=[1-9*(bits>>i&1)for i in range(n)]+[int(v[n+i])+27*int(i==which)-9*more[i]for i in range(2)]
       h=[int(693*int(i==n+which)-7*v[i]-11*g[i])for i in range(len(g))]
       gg=appear(GL,g);hh=appear(HL,h)
       if gg is None or hh is None or cross_real(GL,gg,gg,28)<0 or cross_real(HL,hh,hh,378)<0:continue
       u=np.array(g,dtype=int)%7
       flux=U@u%7
       if np.any(flux):
        if r+2>rank:continue
       elif r+(int(28-u[Ip]@inv@u[Ip])%7!=0)>rank:continue
       candidates.add((bits,tuple(more)))
  if verbose:print('WINGS',which,len(candidates),'r',r,flush=True)
  if not candidates:return None
  for i in range(n):
   req=(int(v[n+which])-int(G[i,n+which]))//9
   if sum((bits>>i)&1 for bits,_ in candidates)<req:return None
  output.append(candidates)
 return output

if __name__=='__main__':
 import sys
 MAXJ=29
 p,*args=map(int,sys.argv[1:])
 scan_cs(PARTS[p],*args)
