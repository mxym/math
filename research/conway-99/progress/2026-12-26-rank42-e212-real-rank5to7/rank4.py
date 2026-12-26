
from math import isqrt
def quartet(E,vs0):
 assert E==212
 N=196+E;P=[]
 for h in range(-isqrt(4*N),isqrt(4*N)+1):
  if (h+44)%14:continue
  p=(h*h-N)//2;cm=isqrt(N**3//4);dm=N*N//16
  for c in range(-cm,cm+1):
   if c%2 or c%7 or (1+h+p+c)%49:continue
   for t in range(-dm//49*49,dm+1,49):
    if abs(t)*16>N*N:continue
    d=(2401+49*p+t)**2-(343*h+7*c)**2
    if d==0:continue
    # cardinality positive of M and B-real via Cauchy/Hankel.
    A=98+p;X=2401+49*p+t;Y=49*h+c
    s=[1,2*A-h*h,A*A+2*X-49*h*h-2*h*Y,2*A*X-Y*Y-98*h*Y,d]
    H=[x for x in s if x];vs=sum(a*b<0 for a,b in zip(H,H[1:]))
    if vs!=vs0:continue
    # Hermite gram of monomials 1,B,B²,B³
    S=[4,h,N,h*N-p*h+3*c];S.append(h*S[3]-p*S[2]+c*h-4*t)
    S.append(h*S[4]-p*S[3]+c*S[2]-t*h);S.append(h*S[5]-p*S[4]+c*S[3]-t*S[2])
    mat=[[S[i+j] for j in range(4)]for i in range(4)]
    if not psd(mat):continue
    for ae in range(49,1200,49):
     ell=ae if d>0 else -ae
     if ell==49 and vs0==2:continue
     if ell%4 not in (0,1) or d%ell:continue
     D=d//ell
     if 968*D<403**3 or D%49 or D%4 not in (0,1):continue
     P.append((h,p,c,t,d,D,ell))
 return P
def psd(a):
# rational-free recursive PSD test, scaling the Schur complement by positive diagonal.
 while a:
  ix=next((i for i,row in enumerate(a)if row[i]>0),None)
  if ix is None:return all(x==0 for row in a for x in row)
  v=a[ix];d=v[ix];I=[i for i in range(len(a))if i!=ix]
  a=[[d*a[i][j]-v[i]*v[j]for j in I]for i in I]
  if any(row[i]<0 for i,row in enumerate(a)):return False
 return True

import numpy as np,itertools as I
from functools import cache
from collections import Counter,defaultdict
def adj3(T):
 a,f,e=map(int,T[0]);_,b,d=map(int,T[1]);_,_,c=map(int,T[2])
 return np.array([[b*c-d*d,e*d-f*c,f*d-b*e],[e*d-f*c,a*c-e*e,e*f-a*d],[f*d-b*e,e*f-a*d,a*b-f*f]],dtype=np.int64)
def proj_mat(R):
 d=len(R)
 tv=np.array([x for x in I.product(range(-1,2),repeat=d)if x>(0,)*d],np.int64)
 ns=np.sum((tv@R)*tv,axis=1)
 if np.any(ns<R[0,0])or np.any(ns==24):return False
 u=tv[ns==22]
 if len(u):
  G=u@R@u.T
  m=np.abs(G-np.diag(np.diag(G)))
  if np.any((m==6)|(m>9)):return False
 # no pairwise 032 cut at 37 sites
 u22=tv[ns==22];u26=tv[ns==26]
 if len(u22)and len(u26):
  a=np.abs(u22@R@u26.T)
  if np.any((a>=8)&(a<=9)):return False
 if len(u26)>1:
  a=np.abs(u26@R@u26.T);np.fill_diagonal(a,0)
  if np.any((a>=10)&(a<=13)):return False
 return True
def triples(DD):
 D=max(DD)
 for a in range(22,50,2):
  if a in [24]:continue
  if 3**6*a**4>4**6*D:break
  for f in range(a//2+1):
   for b in range(a,120,2):
    B=a*b-f*f
    if 27*B**3>64*a*a*D:break
    if b in [24]or B%7 not in (0,1,2,4):continue
    for e in range(a//2+1):
     for d in range((2*f*e-B)//(2*a)-1,(2*f*e+B)//(2*a)+2):
      v=a*d-f*e
      if 2*abs(v)>B:continue
      
      for c in range(a,200,2):
       Tdet=B*c-a*d*d-b*e*e+2*f*e*d
       if Tdet<=0 or 4*a*Tdet<3*B*B:continue
       if 3*Tdet*Tdet>4*B*D:break
       if c in [24] or Tdet%7:continue
       if any(t%7 not in (0,1,2,4)for t in [a*c-e*e,b*c-d*d]):continue
       T=np.array([[a,f,e],[f,b,d],[e,d,c]],np.int64)
       if proj_mat(T):yield T,Tdet
def extend(T,Td,DD):
 a,f,e=map(int,T[0]);_,b,d=map(int,T[1]);_,_,c=map(int,T[2])
 B=a*b-f*f;ad=adj3(T);Dmax=max(DD);v=a*d-f*e
 # KZ contractions on fourth column g,h,j.
 r=[]
 for g in range(a//2+1):
  for h in range((2*f*g-B)//(2*a)-1,(2*f*g+B)//(2*a)+2):
   w=a*h-f*g
   if 2*abs(w)>B:continue
   # mu34 condition: 2 |aB*j-B*eg-v*w| <= a*Td
   z=B*e*g+v*w
   for j in range((2*z-a*Td)//(2*a*B)-1,(2*z+a*Td)//(2*a*B)+2):
    if 2*abs(a*B*j-z)<=a*Td:r.append((g,h,j))
 R=np.array(r,np.int64);AR=R@ad;good=np.all(AR%7==0,axis=1)
 R=R[good];AR=AR[good];C=np.sum(AR*R,axis=1)
 for D in DD:
  if 4*B*D<3*Td*Td:continue
  y=C+D;ok=(y%(2*Td)==0)&(y>=a*Td)&(~np.isin(y,[24*Td]))
  for x,j in zip(R[ok],y[ok]//Td):
   V=np.empty((4,4),np.int64);V[:3,:3]=T;V[3,:3]=x;V[:3,3]=x;V[3,3]=j
   # rank2 anisotropic gram mod7: every two-site principal minor 0/QR and all three-coordinate minors vanish
   valid=True
   for i in range(3):
    if (int(T[i,i])*int(j)-int(x[i])**2)%7 not in (0,1,2,4):valid=False;break
   if not valid:continue
   for i,jj in [(0,1),(0,2),(1,2)]:
    q=int(T[i,i]);s=int(T[jj,jj]);p=int(T[i,jj]);y1=int(x[i]);y2=int(x[jj])
    if ((q*s-p*p)*int(j)-s*y1*y1-q*y2*y2+2*p*y1*y2)%7:valid=False;break
   if not valid or not proj_mat(V):continue
   yield D,V


from math import prod
from math import comb
def det(a):
 a=[[int(x)for x in row]for row in a]
 if not a:return 1
 return sum((-1)**j*x*det([r[:j]+r[j+1:]for r in a[1:]])for j,x in enumerate(a[0]))
def adj(a):
 a=a.tolist();return np.array([[(-1)**(i+j)*det([r[:i]+r[i+1:]for k,r in enumerate(a)if k!=j])for j in range(4)]for i in range(4)],np.int64)
def floor(n,d):return int(n)//int(d)
def ceil(n,d):return -((-int(n))//int(d))
def rng(lo,hi,m,start):return range(start+ceil(lo-start,m)*m,hi+1,m)
def go(D,G,pp):
 G=np.array(G,np.int64);assert det(G)==D; A=adj(G)
 # M=G^-1. -49M <= L <=176M
 pairs=list(I.combinations(range(4),2));nst=Counter();Blist=[]
 ps=[s for s in pp if s[-2]==D]
 R0=0
 for hh,p,c,t,*rest in ps:
  f=[t,-c,p,-hh,1]
  v=next(j0 for j0 in range(1,24) if all(all(sum(f[k]*eps**k*comb(k,j)*j0**(k-j)for k in range(j,5))>0 for j in range(5))for eps in (-1,1)))
  R0=max(R0,v*v-49)

 for U in lmfast(G,A,D,R0):
  opts=[list(rng(ceil(-49*A[i,i],D),floor(R0*A[i,i],D),14,int(U[i,i])+7*(int(U[i,i])%2)))for i in range(4)]
  if any(not x for x in opts):continue
  for diag in I.product(*opts):
   nst['diag']+=1
   L=np.diag(diag).astype(np.int64);op=[]
   for i,j in pairs:
    r=isqrt((D*diag[i]+49*int(A[i,i]))*(D*diag[j]+49*int(A[j,j])))
    l1=ceil(-49*A[i,j]-r,D);u1=floor(-49*A[i,j]+r,D)
    r=isqrt((R0*int(A[i,i])-D*diag[i])*(R0*int(A[j,j])-D*diag[j]))
    l2=ceil(R0*A[i,j]-r,D);u2=floor(R0*A[i,j]+r,D)
    op.append(rng(max(l1,l2),min(u1,u2),7,int(U[i,j])))
   if any(not ins for ins in op):continue
   nst['full']+=prod(len(ins)for ins in op)
   req=212-sum(diag[i]*int(G[i,i])for i in range(4));weights=[2*int(G[i,j])for i,j in pairs]
   def trace_solutions():
    piv=max(range(6),key=lambda j:(weights[j]!=0,len(op[j]),abs(weights[j])))
    if weights[piv]==0:
     if req==0:yield from I.product(*op)
     return
    others=[i for i in range(6)if i!=piv]
    for tt in I.product(*[op[i]for i in others]):
     t=req-sum(z*weights[i]for i,z in zip(others,tt))
     if t%weights[piv]:continue
     z=t//weights[piv]
     if z not in op[piv]:continue
     xs=list(tt);xs.insert(piv,z);yield xs
   for xs in trace_solutions():
    nst['trace']+=1
    for (i,j),x in zip(pairs,xs):L[i,j]=L[j,i]=x
    S=L@G+49*np.eye(4,dtype=int);assert np.max(np.abs(S))<100000;S2=S@S
    for h,p,c,t,dd,d,l in ps:
     # tr S²=tr B⁴=h trB³−p trB²+c trB−4t
     b3=h*408-p*h+3*c
     if np.trace(S2)!=h*b3-p*408+c*h-4*t:continue
     nst['tr2']+=1
     if det(L)==l:
      nst['det']+=1;Blist.append((h,p,c,t,L.tolist()))
 return nst,Blist


from math import comb,isqrt
def can(Cs):
 out={}
 for d,G in Cs:
  di=tuple(map(int,G.diagonal()));Y=tuple(sorted(di))
  lab=min(tuple(int(G[x[i],x[j]])*v[i]*v[j]for i,j in ps4)for x in perm4 if tuple(di[z]for z in x)==Y for v in signs4)
  out.setdefault((Y,lab),(d,G))
 return list(out.values())
ps4=list(I.combinations(range(4),2));perm4=list(I.permutations(range(4)));signs4=[(1,)+r for r in I.product((-1,1),repeat=3)]
def lmfast(G,A,D,R0):
 for i,j in I.combinations(range(4),2):
  piv=np.array([i,j]);fr=np.array([z for z in range(4)if z not in piv]);S=G[np.ix_(piv,piv)];a,c=S[0];_,b=S[1];dd=int(a*b-c*c)%7
  if dd:break
 else:return
 Si=(pow(dd,-1,7)*np.array([[b,-c],[-c,a]]))%7;F=(Si@G[piv])%7
 J=np.empty((2401,4,2),int);J[:,fr]=sf7;J[:,piv]=(np.eye(2,dtype=int)-F[:,fr]@sf7)%7
 U=J@Si@np.transpose(J,(0,2,1))%7
 diag=np.diagonal(U,axis1=1,axis2=2);rad=np.array([(ceil(-49*A[i,i],D),floor(R0*A[i,i],D))for i in range(4)])
 res=diag+7*(diag%2);test=(14*(-((-(rad[:,0]-res))//14))+res<=rad[:,1])
 for u in U[np.all(test,axis=1)]:yield u
sf7=np.array(list(I.product(range(7),repeat=4))).reshape(2401,2,2)
def lift(g,b):
 h,p,c,t,L=b;L=np.array(L,dtype=int);S=L@g+49*np.eye(4,dtype=int);mg=[4,h,408,408*h-p*h+3*c]
 for i in range(4,7):mg.append(h*mg[-1]-p*mg[-2]+c*mg[-3]-t*mg[-4])
 assert np.max(np.abs(S))<100000
 if int(np.trace(S@S@S))!=mg[6]:return None
 O=np.eye(4,dtype=object);X=S.astype(object)
 P=X@X+p*X+t*O;T=h*X+c*O
 if np.any(P@P-X@T@T):return None
 dt=det(T)
 if not dt:return ('singular',)
 adT=np.array([[(-1)**(i+j)*det([[T[m,n]for n in range(4)if n!=i]for m in range(4)if m!=j])for j in range(4)]for i in range(4)],dtype=object)
 assert np.array_equal(T@adT,dt*O)
 B=P@adT
 if np.any(B%dt!=0):return ('nonintegral',)
 return ('integral', (B//dt).tolist())
def run(sig):
 pp=quartet(212,sig);DD=sorted(set(z[-2]for z in pp));T=list(triples(DD))if DD else []
 C=[(d,g)for t,td in T for d,g in extend(t,td,DD)];Q=can(C);print('start',sig,len(pp),len(DD),len(T),len(C),len(Q),flush=True)
 S=Counter();last=[]
 for d,g in Q:
  vals,B=go(d,g,pp);S.update(vals)
  for b in B:
   z=lift(g,b)
   if z:
    S[z[0]]+=1
    if z[0]!='nonintegral':last.append((d,g.tolist(),b,z))
 print('result',sig,dict(S),len(last),flush=True)
 assert not last
 f=(len(pp),len(DD),len(T),len(C),len(Q),S['diag'],S['full'],S['trace'],S['tr2'],S['det'],S['nonintegral'])
 expected={1:(62,56,875,614,135,1520785,26599936,33545,23,1,0),2:(1458,678,2829,46802,11274,22656970,25335831,478430,3828,193,4),3:(711,417,736,5572,1041,721371,205504,11558,58,12,0),4:(14,14,16,0,0,0,0,0,0,0,0)}
 assert f==expected[sig]
if __name__=='__main__':
 import sys
 for sig in list(map(int,sys.argv[1:])) or [1,2,3,4]:run(sig)
 print('PASS for all requested physical E212 quaternary inertias')
