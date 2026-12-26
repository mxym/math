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
   if len(minor_rank_p(F))>2:continue
   if any((G[i,i]*y-r[i]*r[i])%7 not in (0,1,2,4)for i in range(4)):continue
   if proj_mat(F): yield F.copy(),int(d5i)

wide_screen=proj_mat
def short_screen(R):
 d=len(R);tv=unit_tv(d)
 ns=np.sum((tv@R)*tv,axis=1)
 if np.any(ns<R[0,0])or np.any(ns==24):return False
 u=tv[ns==22]
 if len(u):
  G=u@R@u.T
  if np.any((G-np.diag(np.diag(G)))**2>25):return False
 if np.count_nonzero((ns==30)|(ns==32))>1:return False
 u22=tv[ns==22];u26=tv[ns==26]
 if len(u22)and len(u26):
  a=np.abs(u22@R@u26.T)
  if np.any((a>=8)&(a<=11)):return False
 if len(u26)>1:
  a=np.abs(u26@R@u26.T);np.fill_diagonal(a,0)
  if np.any((a>=10)&(a<=13)):return False
 return True



def graph_proj(g):
 if not wide_screen(g):return False
 v=unit_tv(len(g));ns=np.sum((v@g)*v,axis=1)
 u=v[ns==22];w=v[ns==28]
 if len(w)>1 and np.any(abs(w@g@w.T)==14):return False
 if len(u)>2:
  M=u@g@u.T;S=np.abs(M)
  if np.any(np.sum(S==8,axis=1)>=2):return False
  if any(S[i,j]>=8 and S[i,k]>=8 and S[j,k]>=8 for i,j,k in I.combinations(range(len(u)),3)):return False
  X=[u[i]-np.sign(M[i,j])*u[j]for i,j in I.combinations(range(len(u)),2)if S[i,j]==8]
  if any(abs(int(h@g@z))not in(7,28)for h,z in I.combinations(X,2)):return False
 return True
proj_mat=graph_proj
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


def row35(G):
 g=np.array(G,dtype=np.int64);D,A,R,M,V,N,Z22,hi=gdata(g)
 R=np.vstack((R,np.zeros((1,5),dtype=int)))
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


import json,zlib,base64
FARK=json.loads(zlib.decompress(base64.b64decode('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')))
def proof(cap=2496353):
 H=Counter();seen=set();used=set();T=list(prefix3(cap))
 for g3,d3 in T:
  for g4,d4 in e4(g3,d3,cap):
   H['4']+=1
   for g,d5 in extend5(g4,d3,d4,cap):
    H['5']+=1;k=keys(g)
    if k in seen:continue
    seen.add(k);gc=unpack(np.frombuffer(k,dtype=np.uint8).astype(int)-100)
    sv,ns=allsh(gc);u=sv[ns==22];w=sv[ns==28];aa=np.abs(u@gc@u.T)
    typ=('028-A2' if len(w)>1 and np.any(abs(w@gc@w.T)==14)else '022-matching' if len(u)>2 and np.any(np.sum(aa==8,axis=1)>1)else screen(gc))
    if typ:H[typ]+=1;continue
    R,A,b,U,d=row35(gc);M=np.vstack((A,U));v=np.r_[b,d];s=len(A);t=np.zeros(len(v),dtype=object)
    for i,j in FARK[k.hex()]:t[i]=int(j)
    assert all(t[s:]>=0) and min(t@M)>=0 and t@v<0
    used.add(k.hex());H['strict']+=1
 print('PASS 35-site native 5-plane >=2496354',len(T),len(seen),dict(H),flush=True);assert used==set(FARK)
 if cap==2496353:assert len(used)==219
if __name__=='__main__':proof()

if __name__=='__main__':
 D=2496354;q=25760582;r=221352767
 assert 64*(q-1)**5<3*D**6<=64*q**5 and 64*(r-1)**6<q**7<=64*r**6
 assert [49**(7-k)*(212+49*(7-k))**k//(k**k*33614*r)for k in range(1,8)]==[0,1,1,1,0,0,0]
 print('PASS native 6/7D bounds, E212 seven-dimensional inertia candidates')
