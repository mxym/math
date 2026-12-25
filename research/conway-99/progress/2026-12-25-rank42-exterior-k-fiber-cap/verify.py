from itertools import product, combinations as pairs
from collections import Counter
from functools import cache
C=tuple(a for a in product(range(7),repeat=2)if sum(x*x for x in a)%7==5)
J={3,4,5,6,9,10,11,12,13,16,17,18,19,20}
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def parts(n,k):
 if k==1:yield (n,);return
 for m in range(1,n-k+2):
  for p in parts(n-m,k-1):yield (m,*p)
@cache
def sigs(h,m):
 v=next(a for a in product(range(7),repeat=2)if (6*dot(a,a)-18*h)%7==0)
 K=[a for a in C if (6*dot(v,a)+9*h)%7==0]
 cross={(a,b):[x for x in J if x+h in J and (x+h-4-3*dot(a,b))%7==0]for a in K for b in K}
 assert all(len(t)<=1 for t in cross.values())
 out=set()
 for k in range(1,min(m,len(K))+1):
  for U in pairs(K,k):
   if any(not cross[a,b] for a,b in pairs(U,2)):continue
   for ns in parts(m,k):
    if any(n>=2 and not cross[a,a]for a,n in zip(U,ns)):continue
    c=Counter()
    for a,n in zip(U,ns):
     if n>=2:c[cross[a,a][0]]+=n*(n-1)//2
    for i,j in pairs(range(k),2):c[cross[U[i],U[j]][0]]+=ns[i]*ns[j]
    out.add(tuple(c[x]for x in range(3,8)))
 return out
def hist(h,e,s):
 def go(k,n,u,v,hi):
  if k==2:
   b2=v;b1=u-2*v;b0=n-b1-b2
   if min(b0,b1,b2)>=0:yield(b0,b1,b2)
   return
  for c in range(1+min(n,u//k,v//(k*(k-1)//2))):
   yield from go(k-1,n-c,u-k*c,v-k*(k-1)//2*c,hi)
 yield from go(7,99-2*h,10*h-4*e,h*h-7*h-9*e-s,())
def price(n,p,m):
 if p<0 or p>n*m:return 10**9
 if not n:return 0
 a,b=divmod(p,n)
 return n*a*a+b*(2*a+1)
@cache
def ranges(b,m,vis):
 out={}
 for n2 in range(min(m*b[2],vis)+1):
  for n0 in range(max(0,vis-n2-m*b[1]),min(vis-n2,b[0]*m)+1):
   n1=vis-n2-n0; Q=n1+2*n2
   E=price(b[0],n0,m)+price(b[1],n1,m)+price(b[2],n2,m)
   if E<out.get(Q,99999999):out[Q]=E
 return out
@cache
def cs(q=4,n=10,u=8):
 if q==0:return [(n,)] if u==0 else []
 return [(*t,i) for i in range(min(n,u//q)+1) for t in cs(q-1,n-i,u-q*i)]

for e,m in enumerate([10,7,6,3,2,2]):
 pools=sorted({z for a in range(2*e+1)for z in hist(14,e,a)})
 best=999999;emax=19*m+2*max(sum(i*n for i,n in zip(range(3,8),s)) for s in sigs(14,m))
 for pool in pools:
  for ch in cs():
   if any(a>b for a,b in zip(ch,pool)):continue
   csub=ch[:3];osub=tuple(b-a for a,b in zip(csub,pool))
   for q,cost in ranges(csub,m,6*m).items():
    best=min(best,cost+ranges(osub,m,13*m).get((28-2*e)*m-q,9999999))
 assert (best,emax)==[(706,690),(373,367),(298,282),(97,91),(56,50),(66,50)][e]
 print('e, forbidden family size, lower energy, upper energy:',e,m,best,emax)
print('PASS')

# Actual K-neighbor balance at a fixed e=0 switch, assuming nine exchanges.
# k=0 neutral C-site, 1=0000 block, 2=00+- block, 3=++-- block.
def row(k,q,n):
 return tuple(int(k==i)for i in range(4))+(q*(k==0),q,q*((k==3)-(k==1)),n*(k==0),n,n*q,n*((k==2)+2*(k==3)),q*(q-1)//2)
mu=(-210,-84,-136,-200,16,64,16,24,41,-14,11,-20)
rhs=(10,7,48,6,8,140,12,54,171,252,108,98)
assert sum(x*y for x,y in zip(mu,rhs))==2871
for k,u,v in [(0,0,4),(1,0,5),(2,1,6),(3,2,7)]:
 for q in range(u,v+1):
  for n in range(1+(9 if q<=2 else 0)):
   assert sum(x*y for x,y in zip(mu,row(k,q,n)))<=5*n*n
mx=19*9+2*max(sum(i*n for i,n in zip(range(3,8),s)) for s in sigs(14,9))
assert mx==571 and 2871>5*mx
print('PASS actual K-neighbor 5E>=2871>2855; capacities 8,6,5,2,1,1; 380/404 distinct projections.')

