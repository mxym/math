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
    for c in [-7*((x+y)//2+7*h)]:
     if c%49!=rem or abs(c)>cm or c%2!=p%2 or d%2:continue
     t=0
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

P=[];ct=Counter()
for D in range((1920800+685)//686*686,3428628+1,686):
 for k in range(1,6):
  q=5-k;M=49**q*(212+49*q)**k//(k**k*D)
  for al in range(686,M+1,686):
   if al==686 and k in (2,3):continue
   test5(D,(-1)**q*al,k,ct,P)
print('t0',len(P),len({r[0]for r in P}),min([r[0]for r in P]or[0]),max([r[0]for r in P]or[0]),dict(ct),flush=True)
DD={r[0]:[p for p in P if p[0]==r[0]]for r in P};dt=list(DD);z=unit_tv(5);visited=set();ct=Counter();good=[]
for g3,d3 in prefix3(max(dt)):
 for g4,d4 in e4(g3,d3,max(dt)):
  for g5,d5 in extend5(g4,d3,d4,max(dt),dt):
   ct['hit']+=1;k=keys(g5)
   if k in visited:continue
   visited.add(k);ct['orbit']+=1
   why=screen(g5)
   if why:ct[why]+=1;continue
   for p in specok(g5,DD[d5]):good.append((g5.tolist(),p))
print('t0 boards',ct,len(good),flush=True)


def paired(g):
 D,A,R,_,_,_,_,_=gdata(g);R2=np.concatenate((R,-R));hits=0;ok=0
 bound=[isqrt(56*int(A[i,i])//D)for i in range(5)]
 for hh in I.product(*[range(-a,a+1)for a in bound]):
  if hh<=(0,)*5:continue
  h=np.array(hh,dtype=np.int64);norm=int(h@g@h)
  if norm not in (42,56)or np.any(h@g%7):continue
  hits+=1;d=h@g//7;a=3+int(norm==56)
  possible={tuple(r)for r in R2 if r@h==-a}
  for x in R2[R2@h==a]:
   if tuple(x-d)in possible:ok+=1
 return hits,ok

cnt=Counter();legs=[]
for i,(gg,p)in enumerate(good):
 g=np.array(gg,dtype=np.int64);a,b=paired(g)
 cnt['h']+=a;cnt['xy']+=b
 if b:legs.append((gg,p))

assert (len(P),len(DD),ct['hit'],ct['orbit'],len(good),cnt['h'],cnt['xy'],len(legs))==(109,92,4063,430,207,271,82,12)
print('zero-root & paired mother verified:',109,92,4063,430,207,271,82,12,flush=True)

def row35(G):
 g=np.array(G,dtype=np.int64);D,A,R,M,V,N,Z22,hi=gdata(g)
 # include all actual short vectors, not just radius two.
 dim=5;ma=40;ls=[isqrt(ma*int(A[i,i])//D)for i in range(5)]
 z=np.array([u for u in I.product(*(range(-k,k+1)for k in ls))if u>(0,)*5],int)
 ns=np.sum((z@g)*z,axis=1);z=z[ns<=ma];ns=ns[ns<=ma]
 Z28=z[ns==28];F22=z[ns==22];j22=F22@g@F22.T;N0=[]
 for i,j in I.combinations(range(len(F22)),2):
  v=int(j22[i,j])
  if abs(v)==8:N0.append(F22[i]-np.sign(v)*F22[j])
 assert all(any(np.all(a==v)or np.all(a==-v)for a in Z28)for v in N0)
 # if an actual 028 is doubled it equals +- (d_p-s); already forced 028s dictate which others could double
 mask=np.ones(len(R),bool)
 for h in Z28:
  d=N0 and not all(abs(int(h@g@v))in(7,28)for v in N0)
  if d:mask&=np.abs(R@h)<=1
 mask &= np.sum(np.abs(R@Z28.T)==2,axis=1)<=1
 mask &= np.all(np.abs(R@z.T)<=np.where(np.isin(ns,(22,26,30,32)),1,ns//14),axis=1)
 for i,j,sg,k in hi:
  if k==9:mask&=(np.abs(R@Z22[i])+np.abs(R@Z22[j]))>0
 R=R[mask];Y=R@Z22.T;rhs=list(g[pq])+[35]+[1 for z0 in hi if z0[3]==8]
 eq=np.vstack([(R[:,pq[0]]*R[:,pq[1]]).T,np.ones(len(R),int)]+[(Y[:,i]*Y[:,j]*sg<0).astype(int)for i,j,sg,k in hi if k==8])
 GG=R@Z28.T;ub=[(np.abs(GG[:,i])==2).astype(int)for i in range(len(Z28))];bb=[1]*len(Z28)
 for h in itertools2(5):
  e=(R@h)%2
  ub.append(-e);bb.append(-8)
 return R,np.array(eq),np.array(rhs),np.array(ub),np.array(bb)
def itertools2(k):
 return map(np.array,list(I.product(range(2),repeat=k))[1:])

def signsympack(g): 
 k=keys(g);return k.hex(),unpack(np.frombuffer(k,dtype=np.uint8).astype(int)-100)
def check35paired(DATA,test):
 st=Counter()
 for gg,p in DATA:
  sk,g=signsympack(np.array(gg,int));R,A,b,U,d=row35(g)
  if test([sk,'G'],A,b,U,d):st['killedG']+=1;continue
  D=symdet(g);adj=np.array([[(-1)**(i+j)*symdet(np.delete(np.delete(g,j,axis=0),i,axis=1))for j in range(5)]for i in range(5)],np.int64)
  bounds=[isqrt(56*int(adj[i,i])//D)for i in range(5)];R2=np.concatenate((R,-R));ax,si=lmod5(g)
  for hh in I.product(*(range(-v,v+1)for v in bounds)):
   if hh<=(0,)*5:continue
   h=np.array(hh,int);nn=int(h@g@h)
   if nn not in(42,56)or np.any(h@g%7):continue
   a=3+(nn==56);sd=h@g//7;dd={tuple(z)for z in R2 if z@h==-a}
   for x in R2[R2@h==a]:
    y=x-sd
    if tuple(y)not in dd or tuple(x)>tuple(-y):continue
    ix=next(i for i,r in enumerate(R)if np.array_equal(x,r)or np.array_equal(x,-r))
    iy=next(i for i,r in enumerate(R)if np.array_equal(y,r)or np.array_equal(y,-r))
    mask=np.abs(R@h)<=1;M=A[:,mask];rhs=b-A[:,ix]-A[:,iy];U0=U[:,mask];d0=d-U[:,ix]-U[:,iy];Zr=R[mask]
    k=[sk,list(hh),x.tolist(),y.tolist()]
    st['paired']+=1
    if test(k,M,rhs,U0,d0):st['killedpair']+=1;continue
    axes=[vs[((vs@x)%7==0)&((vs@y)%7==0)]for vs in ax]
    for u,v in I.product(*axes):
     st['chart']+=1;aa=Zr@u;bb=Zr@v;Q=(si[0,0]*aa**2+2*si[0,1]*aa*bb+si[1,1]*bb**2)%7
     eq0=np.vstack((U0,-(Q==6).astype(int)));du=np.r_[d0,-22]
     assert test(k+[u.tolist(),v.tolist()],M,rhs,eq0,du)
 return st

import json,zlib,base64
PRICE=json.loads(zlib.decompress(base64.b64decode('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')))
USED=set();margin=[]
def exact(k,A,b,U,d):
 key=json.dumps(k,separators=(',',':'))
 if key not in PRICE:return False
 v=np.r_[b,d];M=np.vstack((A,U));w=np.zeros(len(v),dtype=object)
 for i,q in PRICE[key]:w[i]=q
 assert np.all(w[len(A):]>=0)and np.all(w@M>=0)and w@v<0
 USED.add(key);margin.append(-int(w@v));return True
st=check35paired(legs,exact)
assert st=={'chart':147,'paired':17,'killedpair':13,'killedG':7}
assert len(USED)==len(PRICE)==167
print('PASS: all 35-site rank-five repeated true configurations excluded:',st,'167 strict integer prices, smallest margin',min(margin))
