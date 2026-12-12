from itertools import product
from math import isqrt
from collections import Counter
def profiles(m):
 n=44-2*m;dmax=(n*(n+56)//2+80*m-1716-60)//2
 T=(n+20)//2
 for f in range(dmax//21+1):
  for i,j,k in product(range(dmax//9+1),range(4*f,(dmax+3*f)//6+1),range(dmax//3+1)):
   b=3*i+2*j+k-f
   if b%2 or b*3>dmax:continue
   N=j+2*k-4*f
   for h in range(0,min(n-i-j-k-f,dmax-3*b)+1,2):
    t=n-h-i-j-k-f;w=n-h
    if w*(w-16)+12*b<0 or t*(t-16)+12*N<0:continue
    if w<16 and t*t*(16-w)**2>(w*(w-16)+12*b)*(t*(t-16)+12*N):continue
    F=max(0,t-N)
    for e in range(T%2,dmax-3*b-h+1,2):
     em=min(e,isqrt(21*e));am=(T+em)//2
     low=(min(15,am//2)-10)*i+(min(10,(am-3)//2)-7)*j
     for p in (5,6):
      a=12+4*p-T
      if a<=0 or e>=a*a:low+=k
      elif e>=a:low+=min(k,20*e//(a*a-e))
     if am<14:low-=k*(4-(am-6)//2)
     hi=min(2,2*((am-4)//2-4),(T-24+isqrt(3*e))//2)
     for q in range(0,dmax-3*b-h-e+1,2):
      d=3*b+h+e+q
      K=n*(n+56)//2+80*m-1716-2*d
      if K%8!=4 or K<60:continue
      if f+(N+3*t)//2+q//2<n-22:continue
      if F and q<2*(n-19):continue
      forced=F if q<2*(n-16) else 0
      if q<2*(n-22):forced=max(forced,t-N//2)
      if forced*max(0,(T-18-em)//2)>q:continue
      cub=-forced+(0 if am<13 else min(N//2,t-forced) if am<15 else min(2*N//3,2*(t-forced)))
      if q<2*(n-19):cub=min(cub,N-t)
      if q<2*(n-22):cub=min(cub,-t+2*(N-t))
      if q<=4*(n-16)-18:cub=min(cub,(5*N-3*t)//6)
      if q<2*(n-21):
       cub=min(cub,N//3+j,(N-t)//2+j)
       if q<2*(n-22):cub=min(cub,2*N//3-t+j)
      if q==0 and forced*(max(0,T-18)**2-e)>20*e:continue
      s=min(10,h//2-1)
      hs=min(hi,1 if q//2<forced+h//2-1 or 3*(10-s)-b-f>n-10-h+s else 2)
      if low+2*f+cub+h//2*hs<(K-44)//4:continue
      if h and 2*(low+cub)+2*f+7*j+10*i+4*k+t+h*(h+4)//8-4*h<(K-44)//4:continue
      if not any((h//2-r<6 or 4*(q//2-r)>=(h//2-r-5)*(k+t))for r in range(q//2+1)):continue
      yield K,i,j,k,t,f,h,e,q

def opts(k,e,Q):
 for p in range([15,10,6,3,6][k]+1):
  for q in range(Q//2+1):
   d=26-2*((3*k if k<4 else 4)+2*p+q)
   if abs(d)<=e and d*d<=21*e:
    yield p,q,d


def combine(L,n,O,Q,T):
 for _ in range(n):
  F={}
  for (x,y),v in L.items():
   for a,b,c in O:
    if x+a<=T and y+b<=Q:
     m=x+a,y+b
     if v+c<F.get(m,100000):F[m]=v+c
  L=F
 return L
counts=Counter()
def optl(Q,p):
 if p==0:return [(0,int(Q<=24))]
 if p==1:
  if Q<=14:return [(0,3),(1,2)]
  if Q<=20:return [(0,2)]
  return [(0,int(Q<32))]
 if p==2:
  if Q<=12:return [(1,2)]
  if Q<=20:return [(0,3),(1,2)]
  return [(0,2)]
 return [(int(Q<=20),3)]
def turan(n,x):
 a,b=divmod(n,x)
 return a*(a-1)*x//2+b*a
def pairs(ic):
 K,i,j,k,t,f,h,e,Q=ic
 assert f==0 and (Q!=20 or j==0)
 N=j+2*k
 t0=max(t-N//2 if Q<=18 else t-N if Q<32 else 0,0)
 s=min(10,h//2-1)
 cap=9 if Q//2<t0+s or 3*(10-s)-3*i-2*j-k>22-h+s else 10
 target=320+(K-44)//4-3*j-6*k-9*t-6*h
 H=list(opts(4,e,Q))
 Hs=[(p+P,q+r,d*d+D*D)for p,q,d in H for P,r,D in H if p+P<=cap and q+r<=Q//2 and (d+D)**2<=12*e]
 hs=combine({(0,0):0},h//2,Hs,Q,target)
 L={(0,0):0}
 for n,a in ((i,0),(j,1),(k,2)):
  L=combine(L,n,[(p,q,d*d)for p,q,d in opts(a,e,Q)],Q,target)
 T={(0,0,0,0):0}
 for z in range(t):
  C={}
  for p,q,d in opts(3,e,Q):
   for b,l in optl(Q,p):
    if l>N:continue
    for (x,y,g,u),v in T.items():
     if g+b>j or u+l+(t-z-1)*(Q<=24)>N or y+q>Q or v+d*d>(44+isqrt(8*K)+1)*e:continue
     m=x+p,y+q,g+b,u+l
     if C.get(m,10**8)>v+d*d:C[m]=v+d*d
  T=C
 for (x,y,g,u),v in T.items():
  for (a,b),c in hs.items():
   P=target-a-x;R=Q-b-y
   if v+c+L.get((P,R),10**8)>(44+isqrt(8*K)+1)*e:continue
   Hsum=18*h-4*a-2*b;w=32-h
   if Hsum**2>e*(h*(h+4)-8*max(0,2*a-target)-4*max(0,2*b-Q)):continue
   if (2*e-Hsum)**2>e*(w*(w-16)+12*(3*i+2*j+k)-8*max(0,target-2*a)-4*max(0,Q-2*b)):continue
   counts['energy']+=1
   for r in range(max(0,b-Q//2),b//2+1):
    s=h//2
    cross=b-2*r
    if (s-r-5)*(k+t)>4*cross:continue
    if s>=6 and r==s-5 and t>4*cross:continue
    if k+t>4*cross and r<turan(s,5):continue
    if t>4*cross and r<turan(s,4):
     if r<2*(s-5):continue
     if 3*(t-4*cross)>32-h:continue
    counts['triples']+=1
    for l in range(u,N+1):
     if (l+j)%2:continue
     counts['arm totals']+=1
     m=max(0,k-(N-l)//2)
     rem=k+t+j-m
     rank=(rem+3)//4
     if not j and Q<=18:
      n1=t if e>=8 else min(t,y//((8-e)//2))
      n3=min((l-t)//2,l-2*t+n1)
      if n3<0:continue
      if Q<=4 and e<12 and (12-e)*(2*t-l)>2*y:continue
      if t>n3:rank=max(rank,1+(t-n3-1).bit_length())
     counts['rank tests']+=1
     if h+m+i+rank-Q+r>22:continue
     yield (x,y,g,u,a,b,r,l)




if __name__=='__main__':
 assert __debug__
 R=[ic for m in (6,7,8,9)for ic in profiles(m)]
 assert all((i+j+k+t+f+h)==32 for K,i,j,k,t,f,h,e,q in R)
 print('coarse',len(R),Counter(ic[0]for ic in R))
 for ic in R:
  A=list(pairs(ic))
  if not A:continue
  K,i,j,k,t,f,h,e,Q=ic
  assert i==j==f==0
  assert K==60
  print('last',k,t,h,e,Q,len(A))
  for x,y,g,u,a,b,r,l in A:
   if h==32:
    assert Q<=22
    counts['all-H']+=1
   elif Q>=32:
    assert (k,t,h,e,Q)in [(4,20,8,2,34),(4,20,8,4,32),(4,18,10,2,32)]
    counts['marked']+=1
   elif Q==22:
    assert e==2 and l==t and 2*y<3*t
    counts['two']+=1
   else:
    assert Q<=12 and u==l==t+2*x
    v=t-x
    assert 0<v<6 or (v>2*y and 5*e<64)
    counts['cycle']+=1
 print('refinements',counts)
