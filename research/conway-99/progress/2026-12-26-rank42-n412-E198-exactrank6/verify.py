import numpy as np,itertools as I
from functools import cache
from collections import Counter,defaultdict
def adj3(T):
 a,f,e=map(int,T[0]);_,b,d=map(int,T[1]);_,_,c=map(int,T[2])
 return np.array([[b*c-d*d,e*d-f*c,f*d-b*e],[e*d-f*c,a*c-e*e,e*f-a*d],[f*d-b*e,e*f-a*d,a*b-f*f]],dtype=np.int64)
@cache
def unit_tv(d):
 return np.array([x for x in I.product(range(-1,2),repeat=d)if x>(0,)*d],np.int64)
def proj_mat(R):
 d=len(R);tv=unit_tv(d)
 ns=np.sum((tv@R)*tv,axis=1)
 if np.any(ns<R[0,0])or np.any(ns==24):return False
 u=tv[ns==22]
 if len(u):
  G=u@R@u.T
  m=np.abs(G-np.diag(np.diag(G)))
  if np.any((m==6)|(m==7)|(m>9)):return False
 if np.count_nonzero(ns==32)>1:return False
 u22=tv[ns==22];u26=tv[ns==26]
 if len(u22)and len(u26):
  a=np.abs(u22@R@u26.T)
  if np.any((a>=8)&(a<=11)):return False
 if len(u26)>1:
  a=np.abs(u26@R@u26.T);np.fill_diagonal(a,0)
  if np.any((a>=10)&(a<=13)):return False
 return True
def prefix3(D):
 for a in range(22,64,2):
  if a==24:continue
  if 3**10*a**5>4**10*D:break
  for f in range(a//2+1):
   for b in range(a,100,2):
    B=a*b-f*f
    if 3**6*B**4>4**6*a**3*D:break
    if b==24 or B%7 not in (0,1,2,4):continue
    for e in range(a//2+1):
     for d in range((2*f*e-B)//(2*a)-1,(2*f*e+B)//(2*a)+2):
      v=a*d-f*e
      if 2*abs(v)>B:continue
      for c in range(a,160,2):
       td=B*c-a*d*d-b*e*e+2*f*e*d
       if td<=0 or 4*a*td<3*B*B:continue
       if 27*td**3>64*B**2*D:break
       if c==24 or td%7:continue
       if any(t%7 not in (0,1,2,4)for t in [a*c-e*e,b*c-d*d]):continue
       T=np.array([[a,f,e],[f,b,d],[e,d,c]],np.int64)
       if proj_mat(T):yield T,td
from math import isqrt
def e4(T,td,D):
 a,f,e=map(int,T[0]);_,b,d=map(int,T[1]);_,_,c=map(int,T[2]);B=a*b-f*f;ad=adj3(T);v=a*d-f*e
 raws=[]
 for g in range(a//2+1):
  for h in range((2*f*g-B)//(2*a)-1,(2*f*g+B)//(2*a)+2):
   w=a*h-f*g
   if 2*abs(w)>B:continue
   z=B*e*g+v*w
   for j in range((2*z-a*td)//(2*a*B)-1,(2*z+a*td)//(2*a*B)+2):
    if 2*abs(a*B*j-z)<=a*td:raws.append((g,h,j))
 R=np.array(raws,np.int64);AR=R@ad;ok=np.all(AR%7==0,axis=1)
 R=R[ok];AR=AR[ok];CC=np.sum(AR*R,axis=1);D4max=isqrt(4*td*D//3)
 for di in range(a,120,2):
  if di==24:continue
  D4=td*di-CC;mask=(4*B*D4>=3*td**2)&(D4<=D4max)&(D4%49==0)
  if np.all(D4>D4max):break
  V=np.empty((4,4),np.int64);V[:3,:3]=T;V[3,3]=di
  for i in range(3):mask &= np.isin((T[i,i]*di-R[:,i]**2)%7,(0,1,2,4))
  for i,j in I.combinations(range(3),2):
   a1=int(T[i,i]);b1=int(T[j,j]);c1=int(T[i,j]);si=R[:,i];sj=R[:,j]
   mask &= ((a1*b1-c1*c1)*di-a1*sj*sj-b1*si*si+2*c1*si*sj)%7==0
  for r,det4 in zip(R[mask],D4[mask]):
   V[:3,3]=V[3,:3]=r
   if proj_mat(V):yield V.copy(),int(det4)

def minor_rank_p(G):
 n=len(G);A=[list(map(lambda v:int(v)%7,r))for r in G];p=0;cols=[]
 for k in range(n):
  ix=next((i for i in range(p,n)if A[i][k]),None)
  if ix is None:continue
  A[p],A[ix]=A[ix],A[p];q=pow(A[p][k],-1,7);A[p]=[x*q%7 for x in A[p]]
  for i in range(n):
   if i!=p:
    e=A[i][k];A[i]=[(x-e*y)%7 for x,y in zip(A[i],A[p])]
  cols.append(k);p+=1
 return cols
def extend5(G,td,d4,Dmax,restrict=None):
 T=G[:3,:3];ad=adj3(T);cg=G[3,:3];v0=ad@cg
 a,f,e=map(int,G[0,:3]);_,b,d=map(int,G[1,:3]);B=a*b-f*f;v=a*d-e*f
 I0=minor_rank_p(G);assert len(I0)<=2
 MC=G[:,I0].T%7
 C=np.array(list(I.product(range(7),repeat=len(I0))),dtype=int)
 K=(C@MC)%7 if len(I0) else np.zeros((1,4),dtype=int)
 rr=[]
 for row in K:
  g0,h0,j0,k0=map(int,row)
  for g in range(g0,a//2+1,7):
   hmin=-((B-2*f*g)//(2*a));hmax=(2*f*g+B)//(2*a)
   for h in range(hmin+(h0-hmin)%7,hmax+1,7):
    w=a*h-f*g;z=B*e*g+v*w
    jmin=-((a*td-2*z)//(2*a*B));jmax=(2*z+a*td)//(2*a*B)
    for j in range(jmin+(j0-jmin)%7,jmax+1,7):
     off=int(v0[0])*g+int(v0[1])*h+int(v0[2])*j
     kmin=-((d4-2*off)//(2*td));kmax=(2*off+d4)//(2*td)
     for k in range(kmin+(k0-kmin)%7,kmax+1,7):rr.append((g,h,j,k))
 if not rr:return
 R=np.array(rr,np.int64)
 # adj(G) via Schur complement. Top block=(det G * adj(T)+uu^T)/dt.
 A=np.empty((4,4),np.int64);A[:3,:3]=(d4*ad+np.outer(v0,v0))//td;A[3,3]=td;A[:3,3]=A[3,:3]=-v0
 CC=np.sum((R@A)*R,axis=1)
 F=np.empty((5,5),np.int64);F[:4,:4]=G
 for y in range(a,150,2):
  if y==24:continue
  d5=y*d4-CC
  if np.all(d5>Dmax):break
  mask=(4*td*d5>=3*d4*d4)&(d5<=Dmax)&(d5%686==0)
  if restrict is not None:mask&=np.isin(d5,restrict)
  if not np.any(mask):continue
  F[4,4]=y
  for r,d5i in zip(R[mask],d5[mask]):
   F[4,:4]=F[:4,4]=r
   if len(minor_rank_p(F))!=2:continue
   if any((G[i,i]*y-r[i]*r[i])%7 not in (0,1,2,4)for i in range(4)):continue
   if proj_mat(F): yield F.copy(),int(d5i)

def psd(a):
# rational-free recursive PSD test, scaling the Schur complement by positive diagonal.
 while a:
  ix=next((i for i,row in enumerate(a)if row[i]>0),None)
  if ix is None:return all(x==0 for row in a for x in row)
  v=a[ix];d=v[ix];I=[i for i in range(len(a))if i!=ix]
  a=[[d*a[i][j]-v[i]*v[j]for j in I]for i in I]
  if any(row[i]<0 for i,row in enumerate(a)):return False
 return True


from math import comb,isqrt
from collections import Counter
def divs(m):
 for k in range(1,isqrt(m)+1):
  if m%k==0:
   yield k
   if k*k!=m:yield m//k
def pmul(a,b):
 x=[0]*(len(a)+len(b)-1)
 for i,s in enumerate(a):
  for j,t in enumerate(b):x[i+j]+=s*t
 return x
def charK(h,p,c,d,t):
 a=[d,p,1];b=[t,c,h];u=[0]+pmul(a,a);v=pmul(b,b)
 for j,z in enumerate(v):u[j]-=z
 # polynomial in z obtained from y=z+49
 return [sum(u[k]*comb(k,j)*49**(k-j) for k in range(j,6))for j in range(6)]
def herm(f):
 s=[5]
 for j in range(1,9):
  if j<=5:s.append(-sum(f[i]*s[j-i]for i in range(1,j))-j*f[j])
  else:s.append(-sum(f[i]*s[j-i]for i in range(1,6)))
 return [[s[i+j]for j in range(5)]for i in range(5)]
def test5(D,ell,sig,ct,keep):
 N=443;dK=D*ell
 assert dK%7**6==0
 m=dK//7**6
 for k in divs(abs(m)):
  for eps in [-1,1]:
   x=k*eps;y=(m//k)*eps
   if (x-y)%2:continue
   for h in range(-isqrt(5*N),isqrt(5*N)+1):
    if (44+h)%14!=7:continue
    p=(h*h-N)//2
    d=49*((x-y)//2-49-p)
    if 5**4*d*d>25*N**4:continue
    cm=isqrt(100*N**3//125);rem=(-1-h-p)%49
    for c in range(-cm+(rem+cm)%49,cm+1,49):
     if c%2!=p%2:continue
     t=343*(-(x+y)//2-7*h-c//7)
     if 5**5*t**2>N**5 or t%2!=d%2:continue
     f=[1,-h,p,-c,d,-t]
     assert sum(f[j]*7**(5-j)for j in range(6))==343*x
     assert sum(f[j]*(-7)**(5-j)for j in range(6))==343*y
     ct['arith']+=1
     if not psd(herm(f)):continue
     ct['real']+=1
     s=[v for v in charK(h,p,c,d,t)if v];assert s[0]==-dK
     if sum(v*w<0 for v,w in zip(s,s[1:]))!=sig:continue
     ct['sig']+=1;keep.append((D,ell,sig,h,p,c,d,t))

Gkeep=[];qs=np.triu_indices(5);JJ=np.array(list(I.product((1,-1),repeat=4)),np.int64);JJ=np.column_stack((np.ones(len(JJ),int),JJ));Dsign=JJ[:,qs[0]]*JJ[:,qs[1]]
def keys(G):
 ds=np.diag(G);pats=[]
 for j in I.permutations(range(5)):
  if tuple(ds[list(j)])!=tuple(sorted(ds)):continue
  pats.append(G[np.ix_(j,j)][qs])
 K=(np.array(pats)[:,None,:]*Dsign[None,:,:]).reshape(-1,15)
 # exact lex ordering natural elements small; bytes after +100
 return min(bytes(x) for x in (K+100).astype(np.uint8))
def unpack(r):
 g=np.zeros((5,5),np.int64);g[qs]=r;g+=g.T.copy();g[np.diag_indices(5)]//=2;return g
def symdet(G):
 if len(G)==0:return 1
 return sum((-1)**j*int(G[0,j])*symdet(np.delete(G[1:],j,axis=1))for j in range(len(G)))
def allsh(g):
 Z=np.array([x for x in I.product(range(-2,3),repeat=5)if x>(0,)*5],np.int64)
 ns=np.sum((Z@g)*Z,axis=1)
 ix=np.where(ns<=32)[0];return Z[ix],ns[ix]
def screen(g):
 z,v=allsh(g);n=len(v)
 if any(v<g[0,0])or 24 in v:return 'short'
 if sum(v==32)>1:return '032'
 H=z@g@z.T;N=np.abs(H);chk={j:np.where(v==j)[0]for j in (22,26,28,30,32)}
 s22=chk[22];m=N[np.ix_(s22,s22)];np.fill_diagonal(m,0)
 if np.any((m==6)|(m==7)|(m>9)):return '22_22'
 for a,b,lo,hi in [(22,26,8,11),(26,26,10,13)]:
  M=N[np.ix_(chk[a],chk[b])]
  if np.any((M>=lo)&(M<=hi)):return '22_26'
 if any(m[i,j]>=8 and m[i,k]>=8 and m[j,k]>=8 for i,j,k in I.combinations(range(len(s22)),3)):return 'tri'
 X=[z[i]-(1 if H[i,j]>0 else -1)*z[j] for i,j in I.combinations(s22,2)if abs(int(H[i,j]))==8]
 if any(abs(int(x@g@y))not in (7,28) for x,y in I.combinations(X,2)):return '028'
 # all unit fields: same parity forces even each coordinate difference; support equal, signs may differ. If support symmetric diff <8 yet not zero impossible. Strong restrictions for parity-congruent unit axes: if different unit fields same parity, their half-sum/half-difference are nonzero integral neutral both; squares add to their common norm <44, contradict common min22.
 # parity distance for known unit weights in n=35 >=8 and <=2*n-a-b.
 unit=[i for i,k in enumerate(v)if k in(22,26,30,32)]
 for i,j in I.combinations(unit,2):
  if sum((z[i]-z[j])%2)==0:return 'equalpar' # sum above hypothesis even => same population and no distinct equal sum/dif sign 
  if v[i]+v[j]>62:return 'nearpar'
 return None

def ddet(a):
 if not a:return 1
 return sum((-1)**j*int(x)*ddet([r[:j]+r[j+1:]for r in a[1:]])for j,x in enumerate(a[0]))
def snf(G):
 from math import gcd
 w=1;ds=[]
 for k in range(1,6):
  m=0
  for rows in I.combinations(range(5),k):
   for cols in I.combinations(range(5),k):m=gcd(m,ddet([[int(G[i,j])for j in cols]for i in rows]))
  assert m%w==0;ds.append(m//w);w=m
 return ds

def nr(f,x):
 n=0
 while len(f)>1:
  q=[f[0]]
  for a in f[1:]:q.append(q[-1]*x+a)
  if q[-1]:break
  f=q[:-1];n+=1
 return n
def specok(g,pp):
 Gd=snf(g);Y=[]
 for d,ell,k,h,p,c,v,t in pp:
  f=[1,-h,p,-c,v,-t];valid=True
  for i in range(23):
   q=nr(f,i)+(nr(f,-i)if i else 0);alpha=abs(i*i-49)
   if not q or not alpha:continue
   for l in [2,3,5,7,11,13,17,19,23,29,31]:
    power=l
    while alpha%power==0:
     if sum((ell*r)%power!=0 for r in Gd)>5-q:valid=False;break
     power*=l
  if valid:Y.append((d,ell,k,h,p,c,v,t))
 return Y

Z=np.array([x for x in I.product(range(-2,3),repeat=5)if x>(0,)*5],np.int64)
pq=np.triu_indices(5);sgn=np.sign
def gdata(g):
 D=symdet(g);gram=g[pq];A=np.array([[(-1)**(i+j)*symdet(np.delete(np.delete(g,j,axis=0),i,axis=1))for j in range(5)]for i in range(5)],np.int64);assert np.array_equal(g@A,D*np.eye(5,dtype=int))
 vns=np.sum((Z@g)*Z,axis=1);vs=Z[vns<=78];ns=vns[vns<=78]
 bounds=np.where(np.isin(ns,(22,26,30,32)),1,ns//14)
 bounds0=np.where(np.isin(np.diag(g),(22,26,30,32)),1,np.diag(g)//14)
 rows=np.array([r for r in I.product(*[range(-int(j),int(j)+1)for j in bounds0])if r>(0,)*5],np.int64)
 rows=rows[np.sum((rows@A)*rows,axis=1)*9<=4*D]
 X=rows@vs.T;rows=rows[np.all(np.abs(X)<=bounds,axis=1)]
 Z22=vs[ns==22];F=Z22@g@Z22.T
 hi=[(i,j,int(np.sign(F[i,j])),abs(int(F[i,j])))for i,j in I.combinations(range(len(Z22)),2)if abs(int(F[i,j]))>=8]
 YY=rows@Z22.T
 if hi:
  # dot9 no opposite; dot8 at most one opposite; exact intersections from support count.
  rows=rows[np.all(np.column_stack([YY[:,i]*YY[:,j]*s>=0 for i,j,s,jv in hi if jv==9]or [np.ones(len(rows),bool)]),axis=1)]
 M=(rows[:,pq[0]]*rows[:,pq[1]]).T
 return D,A,rows,M,vs,ns,Z22,hi


@cache
def all7(k):return np.array(list(I.product(range(7),repeat=k)),np.int64)
def lmod5(g):
 for i,j in I.combinations(range(5),2):
  piv=np.array([i,j]);fr=np.array([z for z in range(5)if z not in piv]);S=g[np.ix_(piv,piv)];a,c=S[0];_,b=S[1];dd=(int(a*b-c*c))%7
  if dd:break
 else:raise AssertionError
 Si=(pow(dd,-1,7)*np.array([[b,-c],[-c,a]]))%7;D=(Si@g[piv])%7
 V=[]
 for k in (0,1):
  U=np.zeros((343,5),np.int64);U[:,fr]=all7(3)
  U[:,piv]=(np.eye(2,dtype=int)[k]-all7(3)@D[:,fr].T)%7
  V.append(U)
 return V,Si

def inspan(mat,rhs,p):
 M=np.column_stack((mat,rhs)).T%p; piv=0
 for j in range(M.shape[1]):
  B=np.where(M[piv:-1,j]!=0)[0]
  if len(B)==0:continue
  ix=int(B[0])+piv;M[[piv,ix]]=M[[ix,piv]];M[piv]=M[piv]*pow(int(M[piv,j]),-1,p)%p
  M[piv+1:]=(M[piv+1:]-np.outer(M[piv+1:,j],M[piv]))%p;piv+=1
 return not np.any(M[-1])
def m2trace(g):
 D,A,R,M,V,N,Z22,hi=gdata(g)
 assert any(jv==9 for i,j,s,jv in hi)
 Y=R@Z22.T;C={};tc=[0]*6;valid=[];jv,si=lmod5(g)
 bmax=[isqrt(56*int(A[i,i])//D)for i in range(5)]
 for h0 in I.product(*[range(-v,v+1)for v in bmax]):
  if h0<=(0,)*5:continue
  h=np.array(h0,np.int64);q=int(h@g@h)
  if q not in (42,56)or np.any(h@g%7):continue
  tc[0]+=1;d=h@g//7;a=3+(q==56)
  R2=np.concatenate((R,-R));DD={tuple(z)for z in R2 if z@h==-a}
  for x in R2[R2@h==a]:
   y=x-d
   if tuple(y)not in DD or tuple(x)>tuple(-y):continue
   tc[1]+=1
   axes=[vs[((vs@x)%7==0)&((vs@y)%7==0)]for vs in jv]
   if any(len(rr)==0 for rr in axes):continue
   Zr=R[np.abs(R@h)<=1];Y=Zr@Z22.T;xx=x@Z22.T;yy=y@Z22.T
   m=(Zr[:,pq[0]]*Zr[:,pq[1]]).T
   add=[];rh=[]
   for i,j,sg,jj in hi:
    if jj==8:
     p=int(xx[i]*xx[j]*sg<0)+int(yy[i]*yy[j]*sg<0)
     add.append((Y[:,i]*Y[:,j]*sg<0).astype(int));rh.append(1-p)
   for nsite in (35,):
    if nsite==34 and any(jj==9 for i,j,s,jj in hi):continue
    eq=np.vstack([m,np.ones(len(Zr),int)]+add);b=np.r_[g[pq]-x[pq[0]]*x[pq[1]]-y[pq[0]]*y[pq[1]],nsite-2,rh]
    tc[2]+=1
    for u,v in I.product(*axes):
     tc[3]+=1;U=Zr@u;V0=Zr@v
     Q=(si[0,0]*U**2+2*si[0,1]*U*V0+si[1,1]*V0**2)%7
     cnts=[(33,0,0,0)]if nsite==35 else [(29,3,0,0),(30,1,1,0),(31,0,0,1)]
     for c in cnts:
      mask=np.isin(Q,[j for j,n in zip([6,1,3,5],c)if n])
      Sc=eq[:,mask];q1=Q[mask];co=np.array(c)
      Sc=np.vstack((Sc,*[(q1==j)for j,n in zip([6,1,3,5],c)if n]));rs=np.r_[b,co[co>0]]
      if len(q1)<3 or np.any((Sc.max(axis=1)<=0)&(rs>0))or np.any((Sc.min(axis=1)>=0)&(rs<0)):continue
      tc[4]+=1
      if any(not inspan(Sc,rs,p)for p in(2,3,5,7,11,13,17,19,23,29)):continue
      tc[5]+=1;key=json.dumps([nsite,h.tolist(),x.tolist(),y.tolist(),u.tolist(),v.tolist(),list(c)],separators=(',',':'))
      price=PRICE[key];w=np.array(price,dtype=object)
      assert w@rs<0 and np.all(w@Sc>=0);valid.append(key)
 return valid,tc


from math import gcd
import json,gzip,base64
def pack(v):return v[qs].astype('<i2').tobytes()
def main():
 global PRICE
 pre=list(prefix3(3310979));groups=[];n4=0
 for part in (0,1,2):
  ps=[]
  for tpos,(tri,td) in enumerate(pre):
   if tpos%3!=part:continue
   for g,d4 in e4(tri,td,3310979):
    n4+=1
    for v,d in extend5(g,td,d4,3310979):ps.append((d,pack(v)))
  groups.append(ps)
 C=Counter(d for ps in groups for d,raw in ps);assert (len(pre),n4,sum(C.values()),len(C),min(C))==(1150,20938,518303,1284,1426880)
 print('physical five-dimensional mother:',len(pre),n4,sum(C.values()),len(C),flush=True)
 P=[];ct=Counter()
 for D in sorted(C):
  for k in range(1,6):
   q=5-k
   M=49**q*(198+49*q)**k//(k**k*D)
   for al in range(686,M+1,686):
    if al==686 and k in (2,3):continue
    test5(D,(-1)**q*al,k,ct,P)
 assert ct=={'arith':4073259,'real':1596,'sig':35}
 DD={d:{p[-1]for p in P if p[0]==d}for d in {p[0]for p in P}};assert len(DD)==20
 print('arithmetic/real/inertia',dict(ct),'different D',len(DD),flush=True)
 seen=set();keep=[];z=unit_tv(5);ct=Counter()
 for ps in groups:
  for d,rg in ps:
   if d not in DD:continue
   ct['d']+=1;g=unpack(np.frombuffer(rg,dtype='<i2'));s=z[np.sum((z@g)*z,axis=1)==22];gg=s@g@s.T;jj=np.abs(gg)
   if any(jj[i,k]>=8 and jj[i,j]>=8 and jj[j,k]>=8 for i,j,k in I.combinations(range(len(s)),3)):continue
   if np.any(jj==9)and 0 not in DD[d]:continue
   xs=[s[i]-(1 if gg[i,j]>0 else -1)*s[j]for i,j in I.combinations(range(len(s)),2)if jj[i,j]==8]
   if any(abs(int(a@g@b))not in(7,28)for a,b in I.combinations(xs,2)):continue
   ct['geometry']+=1;ky=keys(g)
   if ky in seen:continue
   seen.add(ky)
   if screen(g) is None:keep.append((d,g))
 assert (ct['d'],ct['geometry'],len(seen),len(keep))==(2333,1438,128,125)
 good={i:specok(g,[r for r in P if r[0]==d])for i,(d,g) in enumerate(keep)};good={i:v for i,v in good.items() if v}
 assert len(good)==sum(map(len,good.values()))==18
 print('det labelled/short geometry/monomial/finite small vectors/Smith',ct['d'],ct['geometry'],len(seen),len(keep),len(good),flush=True)
 prices=json.loads(gzip.decompress(base64.b64decode('H4sIAAAAAAACA61VW47DMAi8S7+NZLDjOHuVqidZ7d0XBuJtmvSpVdoKxzYMw0C/T5Ocvs7nMqUzJ+KEn3wZq5xYF4QVCbZ1XdOkZsXBEra9L0UvZLzOcDScpFhfP4Kjdu296KwR6wjj9k10akuiadbV3PWnduxwSZzVjZgzWhRBVY8IsxgYkvoHB4ADTg4AsaSAN9jgKzb4mI0cyT16PgnuBPhWC/uWDOFUlG1e8OmWp75oSgaqQBzhjAPpjuSSTpzzqg0H6J6jkrLWhtNaIEAwJ1Nqak92Juy9MtaH5DEZL4cWzchCF0ikIXTZha5Nv3rBNGDnZ0+c9BTNJmUVDuuBBZe6aUvaRqQAzX8ijUKsctd8JNrCYDcgm3DumIiXRfFmbM/eY++YoJ661R/sEziBwqgNTx5NQEPogTezwrt72+sHdfEMBQgaMMsOjTZoUfUabOW/mC8HYpXp5go4/UYzu8oNMS9hqRgW4pVAr8hBVWIRuI+79p2yMKoSfCJ3977nAR1p8qvJ7RhbaFFrWtvTDuYCXX4GxEloVyS0Jz2a75IAWcjRmBgIZCtQAPIxIamOMeH2bR38Y68KujvAdIxtmtZ51Y+GxUMAPiwkDjYA4P9rzzGoSLYqZCRcRvKo6T55wj9WreiAblnMSXSGWzuIKSHHDtIV/4/7GEpLPKC0OzQ8IUKV8PMLXf4lQU0IAAA=')))
 Tc=np.zeros(6,int);used=0
 for i,pp in good.items():
  d,g=keep[i];assert pp[0][-1]==0
  PRICE={json.dumps(row[:-1],separators=(',',':')):row[-1]for row in prices.get(str(i),[])}
  valid,tc=m2trace(g);Tc+=tc;used+=len(valid);assert len(valid)==len(PRICE)
 assert list(Tc)==[38,20,20,5684,1049,16] and used==16
 print('PASS physical E198 ordinary rank5 excluded:',list(map(int,Tc)),'all 16 final integer prices strictly negative')
if __name__=='__main__':main()
