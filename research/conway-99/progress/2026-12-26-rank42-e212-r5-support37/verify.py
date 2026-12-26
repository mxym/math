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
  if np.any((m==6)|(m>9)):return False
 # two distinct 032s may fit in 37 sites
 u22=tv[ns==22];u26=tv[ns==26]
 if len(u22)and len(u26):
  a=np.abs(u22@R@u26.T)
  if np.any((a>=8)&(a<=9)):return False
 if len(u26)>1:
  a=np.abs(u26@R@u26.T);np.fill_diagonal(a,0)
  if np.any((a>=10)&(a<=13)):return False

 z28=tv[ns==28]
 if len(z28)>1 and np.any(np.abs(z28@R@z28.T)==14):return False
 if MAXN==36:
  if len(u)>1 and np.any(np.abs(u@R@u.T)==7):return False
  if len(u22)and len(u26)and np.any(np.abs(u22@R@u26.T)==11):return False
  if np.any(ns==32): 
   u32=tv[ns==32]
   if len(u32)>1:
    # supports of two distinct unit 032's need disjoint complements in a 36-site set
    pass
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
 N=457;dK=D*ell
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

qs=np.triu_indices(5);JJ=np.array(list(I.product((1,-1),repeat=4)),np.int64);JJ=np.column_stack((np.ones(len(JJ),int),JJ));Dsign=JJ[:,qs[0]]*JJ[:,qs[1]]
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
 if np.any((m==6)|(m==7)|(m>8)):return '22_22'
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
  if v[i]+v[j]>60:return 'nearpar'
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


from math import gcd
def one(g,p):
 f=[1,-p[3],p[4],-p[5],p[6],-p[7]];der=[v*(5-i)for i,v in enumerate(f[:-1])]
 if sum(t*(-1)**(5-i)for i,t in enumerate(f)):return None
 m=abs(sum(t*(-1)**(4-i)for i,t in enumerate(der)))
 if m==0:return None
 while m%7==0:m//=7
 if m>13:return None
 D=symdet(g);A=np.array([[(-1)**(i+j)*symdet(np.delete(np.delete(g,j,axis=0),i,axis=1))for j in range(5)]for i in range(5)],np.int64)
 ret=[]
 for a in divs(48):
  for q in divs(m):
   norm=a*q
   if norm<22 or norm==24:continue
   if q==1 and norm>int(g.diagonal().max()):continue
   bd=[isqrt(norm*int(A[i,i])//D)for i in range(5)]
   rows=np.array([z for z in I.product(*(range(-j,j+1)for j in bd))if z>(0,)*5],int)
   if len(rows)==0:continue
   h=rows@g;mask=(np.sum(h*rows,axis=1)==norm)&np.all(h%a==0,axis=1)
   for v in rows[mask]:
    if gcd(*v)==1 and gcd(*(v@g))==a:ret.append((norm,v.tolist(),q))
 return ret

def ph(G):
 # necessary physical checks on additional coordinates.
 s,n=allsh(G)
 z28=s[n==28];u22=s[n==22];u26=s[n==26]
 if n.min()<G[0,0]or 24 in n:return False
 if len(z28)>1 and np.any(np.abs(z28@G@z28.T)==14):return False
 aa=np.abs(u22@G@u22.T);np.fill_diagonal(aa,0)
 if np.any((aa>9)|(aa==6)|((aa==7)&(MAXN==36))):return False
 if len(u26):
  aa=np.abs(u22@G@u26.T)
  if np.any(((aa>=8)&(aa<=9))|((aa==11)&(MAXN==36))):return False
  aa=np.abs(u26@G@u26.T)
  if np.any((aa>=10)&(aa<=13)):return False
 return True
def run(n=36):
 global MAXN;MAXN=n
 cap=3428628;T=list(prefix3(cap));cacheD={};ct=Counter();stats=Counter();good=[];seen=set();Gpick=Counter()
 print('remaining native E212 rank5 up to',n,'prefix3',len(T),flush=True)
 for k,(g3,d3)in enumerate(T):
  for g4,d4 in e4(g3,d3,cap):
   stats['4']+=1
   for g5,d in extend5(g4,d3,d4,cap):
    stats['5']+=1
    if d not in cacheD:
     st=[]
     for kk in range(1,6):
      qq=5-kk;tol=49**qq*(212+49*qq)**kk//(kk**kk*d)
      for al in range(686,tol+1,686):
       if al==686 and kk in (2,3):continue
       test5(d,(-1)**qq*al,kk,ct,st)
     cacheD[d]=st
    if not cacheD[d]:continue
    stats['target']+=1;key=keys(g5)
    if key in seen:continue
    seen.add(key);stats['orbit']+=1
    if not ph(g5):continue
    stats['phys']+=1
    for p in specok(g5,cacheD[d]):
     stats['smith']+=1
     if one(g5,p)==[]:stats['proj']+=1;continue
     Gpick[d]+=1;good.append((g5.tolist(),p))
  if k%200==0:print('pass',k,len(cacheD),dict(stats),flush=True)
 print(n,stats,ct,len(cacheD),len(good),len({p[0]for gg,p in good}),flush=True)
 import json,base64,zlib
 if n==36:assert (stats['5'],stats['4'],stats['target'],stats['orbit'],stats['phys'],stats['smith'],stats['proj'],len(good))==(1296102,39089,6644,802,796,454,316,138)
 return good

def row36(G):
 g=np.array(G,dtype=np.int64);D,A,R,M,V,N,Z22,hi=gdata(g)
 ma=40;ls=[isqrt(ma*int(A[i,i])//D)for i in range(5)]
 z=np.array([u for u in I.product(*(range(-k,k+1)for k in ls))if u>(0,)*5],int)
 ns=np.sum((z@g)*z,axis=1);z=z[ns<=ma];ns=ns[ns<=ma]
 Z28=z[ns==28];Z32=z[ns==32]
 mask=np.sum(np.abs(R@Z28.T)==2,axis=1)<=1
 mask&=np.all(np.abs(R@z.T)<=np.where(np.isin(ns,(22,26,30,32)),1,ns//14),axis=1)
 for u,v in I.combinations(Z32,2):
  mask&=(np.abs(R@u)+np.abs(R@v))>0
 R=R[mask];Y=R@Z22.T;rhs=list(g[pq])+[36]
 eq=np.vstack([(R[:,pq[0]]*R[:,pq[1]]).T,np.ones(len(R),int)]);GG=R@Z28.T
 ub=[(np.abs(GG[:,i])==2).astype(int)for i in range(len(Z28))];bb=[1]*len(Z28)
 for u in I.combinations(range(len(Z28)),2):
  i,j=u
  if abs(int(Z28[i]@g@Z28[j]))!=7:
   ub.append(((abs(GG[:,i])==2)|(abs(GG[:,j])==2)).astype(int));bb.append(1)
 for i in range(len(Z22)):
  h0=[(Y[:,a]*Y[:,b]*sg<0).astype(int)for a,b,sg,k in hi if k==8 and i in (a,b)]
  if h0:ub.append(sum(h0));bb.append(1)
 for h in map(np.array,list(I.product(range(2),repeat=5))[1:]):
  ub.append(-(R@h%2));bb.append(-8)
 return R,np.array(eq),np.array(rhs),np.array(ub),np.array(bb)

from math import gcd
def planes(G):
 g=np.array(G,int);D=symdet(g);A=np.array([[(-1)**(i+j)*symdet(np.delete(np.delete(g,j,axis=0),i,axis=1))for j in range(5)]for i in range(5)],int)
 cap=158;bds=[isqrt(cap*int(A[i,i])//D)for i in range(5)]
 V=np.array([v for v in I.product(*(range(-b,b+1)for b in bds))if v>(0,)*5 and gcd(*v)==1],int);w=V@g;nn=np.sum(V*w,axis=1);good=np.all(w%7==0,axis=1)&(nn<=cap);V=V[good];w=w[good];nn=nn[good];res={};cc=Counter()
 for i,z in enumerate(V):
  a=nn[i]
  if a>74:continue
  for j,y in enumerate(V):
   b=nn[j];c=int(y@w[i]);q=int(a*b-c*c)
   if b<a or 2*abs(c)>a or q not in (588,1372,4116):continue
   h=np.array([z[i]*y[j]-z[j]*y[i]for i,j in I.combinations(range(5),2)]);m=gcd(*h)
   if m!=1:continue
   k=tuple(h*np.sign(next(r for r in h if r)));cc[q]+=1
   if k not in res:res[k]=(z.tolist(),y.tolist(),[int(a),c,int(b)])
 print('planes',len(V),cc,len(res),list(res.values())[:5],flush=True);return res


T0=[[[2,-1,-1],[0,-2,0],[3,0,1],[0,1,2],[1,2,1]],[[-2,-1,-1],[0,0,-2],[0,2,1],[-3,1,0],[-1,1,2]],[[-1,1,-1],[-1,0,2],[0,1,0],[-1,1,1],[1,0,0]],[[1,0,-1],[1,-1,0],[0,-1,0],[1,0,1],[-1,1,2]],[[1,1,-2],[1,0,1],[0,1,0],[0,1,1],[1,1,0]],[[1,0,-1],[1,1,0],[0,1,0],[0,-1,3],[1,0,1]]]
def triB(g,pl):
 g=np.array(g,int);V=np.array(pl[:2],int);T=next(t for t in map(np.array,T0) if not np.any(V@g@t) and gcd(*(symdet(t[list(js)])for js in I.combinations(range(5),3)))==1)
 s=T.T@g@T;sd=symdet(s);ad=adj3(s);N=T.T@g;J=ad@N
 rows=[]
 for i in range(3):
  cap=144*int(ad[i,i]);bs=[isqrt(cap*int(s[j,j])//sd)for j in range(3)]
  rr=np.array(list(I.product(*(range(-k,k+1)for k in bs))),int);nn=np.sum((rr@ad)*rr,axis=1);rr=rr[nn<=cap];rr[:,i]-=10
  rr=rr[np.all((rr@J)%sd==0,axis=1)];rows.append(rr)
 r0,r1,r2=rows;cout=Counter();rr=[];valid=set(map(tuple,r2));s00,s01,s02=map(int,s[0]);_,s11,s12=map(int,s[1]);s22=int(s[2,2])
 for a in r0:
  x=-23-a[0]-r1[:,1];num0=s00*a[2]+s01*r1[:,2]+s02*x-s02*a[0]-s12*r1[:,0];num1=s01*a[2]+s11*r1[:,2]+s12*x-s02*a[1]-s12*r1[:,1]
  keep=(num0%s22==0)&(num1%s22==0);w0=num0//s22;w1=num1//s22
  keep&=s00*a[1]+s01*r1[:,1]+s02*w1==s01*a[0]+s11*r1[:,0]+s12*w0
  for b,v0,v1,xc in zip(r1[keep],w0[keep],w1[keep],x[keep]):
   if (v0,v1,xc)not in valid:continue
   Z=np.vstack((a,b,[v0,v1,xc]));assert np.array_equal(s@Z,(s@Z).T)
   cout['sym']+=1
   if np.trace(Z@Z)!=457:continue
   cout['tr2']+=1
   if symdet(Z)!=84:continue
   cout['cub']+=1;rr.append(Z.tolist())
 print('fast3',list(map(len,rows)),dict(cout),flush=True);assert not rr;return cout

import json,zlib,base64
PRICE=json.loads(zlib.decompress(base64.b64decode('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')))
def terminal(DATA):
 qc={};used=set();missing=[];lots=Counter()
 for gg,p in DATA:
  key=keys(np.array(gg,int)).hex();qc.setdefault(key,[]).append(p)
 for key,ss in sorted(qc.items()):
  g=unpack(np.frombuffer(bytes.fromhex(key),dtype=np.uint8).astype(int)-100)
  if key in PRICE:
   R,A,b,U,d=row36(g);M=np.vstack((A,U));r=np.r_[b,d];w=np.zeros(len(r),dtype=object)
   for j,y in PRICE[key]:w[j]=y
   assert min(w[len(A):])>=0 and min(w@M)>=0 and w@r<0;used.add(key);continue
  assert len(ss)==1 and list(ss[0])==[2568384,686,1,-23,36,84,0,0];missing.append(key)
  PP=planes(g);assert len(PP)==2
  for val in PP.values():lots.update(triB(g,val))
 assert len(missing)==3 and used==set(PRICE) and len(used)==126 and lots=={'sym':32}
 print('PASS true E212 native dimension-five container needs 37 graph sites',len(qc),len(PRICE),missing,lots)
if __name__=='__main__':terminal(run(36))
