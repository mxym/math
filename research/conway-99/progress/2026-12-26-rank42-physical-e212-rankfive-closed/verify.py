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
    c=7*(-(x+y)//2-7*h)
    if abs(c)>cm or (c-rem)%49:continue
    for c in [c]:
     if c%2!=p%2:continue
     t=343*(-(x+y)//2-7*h-c//7)
     if 5**5*t**2>N**5 or t%2!=d%2:continue
     f=[1,-h,p,-c,d,-t]
     assert sum(f[j]*7**(5-j)for j in range(6))==343*x
     assert sum(f[j]*(-7)**(5-j)for j in range(6))==343*y
     assert t==0
     if d and d%6 and d%8:continue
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


def need37():
 global MAXN;MAXN=37;P=[];ct=Counter()
 for D in range((22**5//8//686)*686,3428629,686):
  for k in range(1,6):
   q=5-k;M=49**q*(212+49*q)**k//(k**k*D)
   for al in range(686,M+1,686):
    if al==686 and k in (2,3):continue
    test5(D,(-1)**q*al,k,ct,P)
 dt=sorted({v[0]for v in P});DD={d:[p for p in P if p[0]==d]for d in dt};print('37 true paired spectra',len(P),len(dt),ct,min(dt),max(dt),flush=True)
 sf=Counter();seen=set();left=[];T=list(prefix3(max(dt)));print('T',len(T),flush=True)
 for i,(g3,d3)in enumerate(T):
  for g4,d4 in e4(g3,d3,max(dt)):
   sf['4']+=1
   for g,d in extend5(g4,d3,d4,max(dt),dt):
    sf['hit']+=1;key=keys(g)
    if key in seen:continue
    seen.add(key);sf['orbit']+=1
    if not ph(g):continue
    pp=[p for p in specok(g,DD[d])if one(g,p)!=[]]
    if not pp:continue
    sf['spec_ok']+=len(pp)
    gc=unpack(np.frombuffer(key,np.uint8).astype(int)-100);a,b=paired(gc);sf['native_h']+=a;sf['native_pairs']+=b
    if not b:continue
    left.append((gc.tolist(),pp));sf['left']+=1
  if i%300==0:print('part',i,sf,flush=True)
 print('pair37 complete',dict(sf),len(left),flush=True);import base64,json,zlib
 assert len(P)==1482 and len(dt)==692 and sf==dict(zip(('4','hit','orbit','spec_ok','native_h','native_pairs','left'),(47945,20402,1911,675,757,85,36)))
 return left

def station37(g):
 D,ad,R,M,V,ns,Z22,hi=gdata(g);ma=40
 ls=[isqrt(ma*int(ad[i,i])//D)for i in range(5)];z=np.array([u for u in I.product(*(range(-a,a+1)for a in ls))if u>(0,)*5],int)
 ns=np.sum(z*(z@g),axis=1);keep=ns<=ma;z,ns=z[keep],ns[keep];Z28=z[ns==28];F=z[np.isin(ns,(22,26,30,32))];gn=F@g@F.T
 # All actual pairs of unit columns with a short difference: necessary row and container tests
 force=[];mask=np.all(np.abs(R@z.T)<=np.where(np.isin(ns,(22,26,30,32)),1,ns//14),axis=1)
 M=R@F.T
 for a,b in I.combinations(range(len(F)),2):
  dot=gn[a,b];ia=int(gn[a,a]);ib=int(gn[b,b]);s=int(np.sign(dot))or 1;v=abs(int(dot));dh=ia+ib-2*v;tent=ia+ib-v
  if dh in (22,26,30,32):
   if tent>37:mask&=False
   mask &= M[:,a]*M[:,b]*s>=0
   if tent==37:mask&=(abs(M[:,a])+abs(M[:,b])>0)
  if dh==28 and tent>37:
   if tent-2>37:mask&=False
   L=F[a]-s*F[b];t=next(j for j,h in enumerate(Z28)if np.array_equal(L,h)or np.array_equal(L,-h));force.append(t)
   if tent-2==37:mask&=(abs(M[:,a])+abs(M[:,b])>0)
 force=set(force)
 if any(abs(int(Z28[i]@g@Z28[j]))!=7 for i,j in I.combinations(force,2)):mask&=False
 for z0 in range(len(Z28)):
  if z0 not in force and any(abs(int(Z28[j]@g@Z28[z0]))!=7 for j in force):mask&=abs(R@Z28[z0])<2
 mask&=(np.sum(abs(R@Z28.T)==2,axis=1)<=1)
 R=R[mask];mm=R@Z28.T;Y=R@Z22.T
 A=np.vstack([(R[:,pq[0]]*R[:,pq[1]]).T,np.ones(len(R),int),*((abs(mm[:,j])==2).astype(int)for j in sorted(force))]);b=np.r_[g[pq],37,np.ones(len(force),int)]
 U=[];d=[]
 for j in range(len(Z28)):U.append((abs(mm[:,j])==2).astype(int));d.append(1)
 for j,k in I.combinations(range(len(Z28)),2):
  if abs(int(Z28[j]@g@Z28[k]))!=7:U.append(((abs(mm[:,j])==2)|(abs(mm[:,k])==2)).astype(int));d.append(1)
 for i in range(len(Z22)):
  zz=[(Y[:,a]*Y[:,b]*s<0).astype(int)for a,b,s,k in hi if k==8 and i in(a,b)]
  if zz:U.append(sum(zz));d.append(1)
 for h in map(np.array,list(I.product(range(2),repeat=5))[1:]):U.append(-(R@h%2));d.append(-8)
 return R,A,b,np.array(U),np.array(d)

from collections import defaultdict
import json,base64,zlib
def audits(DATA,test,cap=10000000):
 st=Counter();miss=[]
 for gi,(gg,pp) in enumerate(DATA):
  g=np.array(gg,int);sk=keys(g).hex();R,A,b,U,d=station37(g)
  if test([sk,'G'],A,b,U,d):st['Gstrict']+=1;continue
  D=symdet(g);adj=np.array([[(-1)**(i+j)*symdet(np.delete(np.delete(g,j,axis=0),i,axis=1))for j in range(5)]for i in range(5)],np.int64)
  bd=[isqrt(56*int(adj[i,i])//D)for i in range(5)];R2=np.concatenate((R,-R));ax,si=lmod5(g)
  for hh in I.product(*(range(-v,v+1)for v in bd)):
   if hh<=(0,)*5:continue
   h=np.array(hh,int);nn=int(h@g@h)
   if nn not in (42,56)or np.any(h@g%7):continue
   a=3+(nn==56);sd=h@g//7;dd={tuple(z)for z in R2 if z@h==-a}
   for x in R2[R2@h==a]:
    y=x-sd
    if tuple(y)not in dd or tuple(x)>tuple(-y):continue
    ix=next(i for i,r in enumerate(R)if np.array_equal(x,r)or np.array_equal(x,-r))
    iy=next(i for i,r in enumerate(R)if np.array_equal(y,r)or np.array_equal(y,-r))
    mask=np.abs(R@h)<=1;M=A[:,mask];rhs=b-A[:,ix]-A[:,iy];U0=U[:,mask];d0=d-U[:,ix]-U[:,iy];Zr=R[mask]
    k=[sk,list(hh),x.tolist(),y.tolist()];st['paired']+=1
    if test(k,M,rhs,U0,d0):st['strictpair']+=1;continue
    axes=[vs[((vs@x)%7==0)&((vs@y)%7==0)]for vs in ax]
    # Exact histogram of residual anchor entries: signs suppressed give one annulus (norm1) and 34 at norm6.
    sr=set()
    for v1,v2 in I.product(*axes):
     st['chart']+=1;zz1=Zr@v1;zz2=Zr@v2;Q=(si[0,0]*zz1**2+2*si[0,1]*zz1*zz2+si[1,1]*zz2**2)%7
     ki=tuple(map(int,Q))
     if ki in sr:st['dup']+=1;continue
     sr.add(ki);ok=(Q==1)|(Q==6)
     if not ok.any()or not (Q==1).any()or not (Q==6).any():st['empty']+=1;continue
     Mt=np.vstack((M[:,ok],Q[ok]==1));v=np.r_[rhs,1]
     if not inspan(Mt,v,2)or not inspan(Mt,v,7):st['span']+=1;continue
     k0=k+[v1.tolist(),v2.tolist()]
     if test(k0,Mt,v,U0[:,ok],d0):st['strictchart']+=1
     else:miss.append(k0);st['miss']+=1
  
 print('FINAL',len(DATA),dict(st),len(miss),flush=True)
 return st,miss

PRICE,empty,expected=json.loads(zlib.decompress(base64.b64decode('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')));USED=set();margins=[]
def test(k,A,b,U,d):
 key=json.dumps(k,separators=(',',':'))
 if A.shape[1]==0:return True
 if key not in PRICE:return False
 w=np.zeros(len(A)+len(U),dtype=object)
 for i,v in PRICE[key]:w[i]=v
 M=np.vstack((A,U));v=np.r_[b,d];assert min(w[len(A):])>=0 and min(w@M)>=0 and w@v<0
 USED.add(key);margins.append(-int(w@v));return True
if __name__=='__main__':
 st,remaining=audits(need37(),test);assert st==expected and not remaining and len(USED)==len(PRICE) and not empty
 print('PASS: no native five-dimensional E212 price at rank42 N412',len(PRICE),min(margins))
