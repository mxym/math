from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb
# The following are bounds, not graph/shell realizations.
@lru_cache(None)
def dim(n):
 assert 52<=n<=63
 ok=[]
 for e in range(n*(27+n)//18+1):
  t=F(4*n,9);v=F(783*n+n*n+126*e,3969)
  maxdeg2=12*n-2*e+2*n*n-F((14*n-2*e)**2,99-n)
  w=(27*n+18*e-2*max(0,2*e-7*n)+(9*n-12*e+maxdeg2)/3+F(n,27)*(3*n-2*e)+F(n**3,729))/343
  ok.extend(k for k in range(45) if t>=k and v>=k and w>=k and (t-k)**2<=(44-k)*(v-k) and (v-k)**2<=(t-k)*(w-k))
 return 1+max(ok)
def plain(r,h,g):
 n=(8-h,8-g,54-r+h+g);k=(4-h,4-g,17)
 return sum(F(a*(b-a),b)for a,b in zip(k,n))
@lru_cache(None)
def s2(n,s):
 if n==0:return 0 if s==0 else 10**8
 if s<0 or s>7*n:return 10**8
 q,t=divmod(s,n);return (n-t)*q*q+t*(q+1)**2
@lru_cache(None)
def height(r,h,g):
 n=(8-h,8-g,54-r+h+g); k=(4-h,4-g,17); V=plain(r,h,g)
 if r not in (7,10,11):return V
 if r==7 and (h,g)!=(1,1):return None
 out=[]
 tau=10*r+2*r*(r-7)
 for H in range(15):
  L=2*r-5*h-H;J=2*r-5*g-H
  for z,w in product(range(L+1),range(J+1)):
   o=L-z;p=J-w;f=2*r+h+g-H-z-w;far=8*r-2*(h+g)-o-p
   s=6*r-7*(h+g)-H-o-p
   if min(far,f,s)<0:continue
   fixed=h*h+g*g+s2(2,H)+s2(4-h,o)+s2(4-g,p)+s2(17-r+h+g,f)
   ts=(z,w,far);sv=tau-fixed
   if sv<sum(s2(i,j)for i,j in zip(n,ts)):continue
   mean=sum(F(a*b,c)for a,b,c in zip(k,ts,n))
   den=sv-sum(F(t*t,i)for t,i in zip(ts,n))
   if den<0:continue
   if not den and s!=mean:continue
   B=V-(s-mean)**2/den if den else V
   if B>=0:out.append(B)
 return max(out) if out else None
def maxR(r,scope):
 if scope=='blind':return height(r,0,0)
 vals=[height(r,h,g)for h in range(5)for g in range(h,5)if h+g<=r]
 return max(v for v in vals if v is not None)
def Gseq(x,D,K):
 seq=[F(1),x]
 for j in range(1,K):seq.append(((2*j+D-2)*x*seq[-1]-j*seq[-2])/(j+D-2))
 return seq
def powers(r):
 if r%7==0:return [(3,1),(5,3)] if r!=7 else [(3,1)]
 if (10-r)%7==0:return [(3,1)]
 return [(4,1 if r*(10-r)%7 in (1,2,4) else 3)]
@lru_cache(None)
def shell(d,det):
 assert 0<=d<=5
 v=[1,0,0,0,0,0,0]
 for a in ([1]*(d-1)+[det] if d else []):v=[sum(v[(i-a*x*x)%7]for x in range(7))for i in range(7)]
 return v
def inv(x):return pow(x%7,-1,7)
def single(d,det,t,zero,a,x):
 if zero:return shell(d,det)[a] if not x else 0
 if not t:return 7*shell(d-2,(-det)%7)[a]if x==0 else 7**(d-2)
 return shell(d-1,det*inv(t)%7)[(a-x*x*inv(t))%7]
@lru_cache(None)
def fourier(d,det):
 wave=[1002,623,-223,-901,-901,-223,623]
 auto=[sum(wave[j]*wave[(j-z)%7]for j in range(7))for z in range(7)]
 out=[[F(1)]*8]
 for a in range(7):
  row=[]
  for t in range(8):
   N=[single(d,det,t%7,t==7,a,x)-int(x==0 and a==0)for x in range(7)]
   assert sum(N)==shell(d,det)[a]-int(a==0)
   row.append(sum(z*v for z,v in zip(N,auto)))
  out.append([F(v,row[-1])for v in row])
 return out
@lru_cache(None)
def C(d,det,q,p,tag,a):
 R=[]
 for x in range(7):
  for y in range(7):
   if tag:z=single(d,det,q,False,a,x)if(tag*x-y)%7==0 else 0
   elif q:
    iq=inv(q);z=single(d-1,det*iq%7,(q-p*p*iq)%7,False,(a-x*x*iq)%7,(y-p*iq*x)%7)
   else:
    assert p
    z=shell(d-2,-det*inv(p*p)%7)[(a-2*x*y*inv(p))%7]
   R.append(z)
 assert sum(R)==shell(d,det)[a]
 return R
def model(r,sc,fd,det,mode,K=12):
 V=maxR(r,sc);D=dim(70-r)
 radius=[s for s in (7,10,11,14,15,16,17,18,19,20,21,22,23,24,25)if s<=2*V and s<=(23 if r==7 else 25)]
 q=(2 if r%7==0 else (5-2*inv(10-r))%7) if mode!='flat' else None
 cols=[(0,q,1)]
 for s in radius:
  if mode=='zero':
   if s in (14,21):cols.append((s,0,1))
   continue
  if mode=='flat':
   tags=[0,1] if s%7==0 and s!=7 else [0]
   for t in tags:cols.append((s,None,t))
   continue
  p=(q-s)%7
  if q:
   a=(q-p*p*inv(q))%7;N=shell(fd-1,det*inv(q)%7)[a]
   tags=[0]if a and N else []
   if a==0:
    tags=[p*inv(q)%7]
    if N>1:tags.append(0)
  else:tags=list(range(1,7)) if not p else [0]
  for t in tags:
   # projected 0 difference is an actual native difference in the regular-anchor case or when the two anchors coincide natively; not when quotient by their nonzero radical
   if s==7 and t==1 and not(r%7==0 and fd==3):continue
   cols.append((s,p,t))
 S=list(zip(*[Gseq(1-F(s)/V,D,K)for s,p,t in cols]))
 return D,V,q,cols,S
def unitrow(r,fd,det,mode,q,cols,S,tag):
 if tag[0]=='c':
  s=tag[1];return [F(i==s)for i,_,_ in cols[1:]],1 if r==7 else 2
 if tag[0]=='g':
  return [-v for v in S[tag[1]][1:]],1
 if tag[0]=='f':
  _,i,f=tag;seq=fourier(fd,det)[f]
  return [-S[i][j]*seq[7 if t==1 and s%7==0 else 2*s%7]for j,(s,p,t)in enumerate(cols)if j],1
 _,i,a,*v=tag
 num=[sum(v[x]*v[y]*z for (x,y),z in zip(product(range(7),repeat=2),C(fd,det,q,p,t,a)))for s,p,t in cols]
 assert num[0]>0
 return [-S[i][j]*F(z,num[0])for j,z in enumerate(num)if j],1
