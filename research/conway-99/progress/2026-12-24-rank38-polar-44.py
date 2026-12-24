"""Exact certificate for s>=44 if all original Fano directions cancel. Python 3.10+."""
from itertools import product,combinations
from functools import reduce
from math import comb
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def tri(a,d):return comb(a,d) if a>=d else 0
def convex(n,k,d):
 q,r=divmod(k,n);return (n-r)*tri(q,d)+r*tri(q+1,d)
def canonical(q):return next((x for x in q if x),0)==1
def g(x,y):return sum(a*b*k for a,b,k in zip(x,y,(1,1,1,3)))%7
V=[x for x in product(range(7),repeat=4)if canonical(x)]
O=[x for x in V if g(x,x)==0]
for typ in (1,6):
 C=[sum(1<<i for i,p in enumerate(O)if not g(p,x)) for x in V if pow(g(x,x),3,7)==typ]
 assert len(C)==175 and all(x.bit_count()==8 for x in C)
 # Pair/triple points shared by <=4/1 circles of the given type.
 masks=[sum(1<<i for i,x in enumerate(C)if x>>j&1) for j in range(50)]
 assert max((x&y).bit_count()for x,y in combinations(masks,2))==4
 assert max((x&y&z).bit_count()for x,y,z in combinations(masks,3))==1
 # Seven sources cannot give height six anywhere: cancel pairs among six circles
 # through P. Their XOR cannot be the one circle that misses P. The point P is
 # fixed by transitivity of the elliptic quadric. Holds as well for five/four.
 inside=[x for x in C if x&1];outside=[x for x in C if not x&1]
 assert len(inside)==28
 A={reduce(int.__xor__,u,0)for j in range(4)for u in combinations(inside,j)}
 assert all((x^a)not in A for x in outside for a in A)

def sumOK(v,k,t):
 if t<0 or not v or k*min(v)>t or k*max(v)<t:return False
 m=(1<<(t+1))-1;s=1
 for _ in range(k):s=reduce(int.__or__,(s<<j for j in v))&m
 return bool(s>>t&1)
def initial(n):
 pp=tuple(range(5,n+1,2));hh=tuple(range(0,n+1,2))
 A={(p,h)for p in pp for h in hh if h<p and not(p in (5,7)and h>p-3)}
 while A:
  P={p:{h for q,h in A if q==p}for p in pp};H={h:{p for p,j in A if j==h}for h in hh}
  T={(p,h)for p,h in A if sumOK(P[p],49,8*p-h)and sumOK(H[h],7,n+7*h-p)}
  if T==A:break
  A=T
 return A
assert all(not initial(n)for n in [36,38,40])
def gen(v,n,t):
 v=sorted(v,reverse=True)
 def rec(i,n,t,acc):
  if t<v[-1]*n or t>v[i]*n:return
  if i==len(v)-1:
   if t==v[i]*n:yield acc+[v[i]]*n
   return
  for j in range(min(n,t//v[i] if v[i]else n)+1):yield from rec(i+1,n-j,t-v[i]*j,acc+[v[i]]*j)
 if v:yield from rec(0,n,t,[])
def pointOK(p,T):
 d=min(7,T[7]);assert d
 b,r=divmod(p,d)
 # For k marked singular points of the quotient, each source circle yields one
 # incidence count. Each pair/triple of marked points can see at most 4d or d
 # selected 6-space originals. Check the largest possible k-height sum.
 for k in range(2,15):
  mass=sum(T[:k])
  if convex(p,mass,2)>4*d*comb(k,2):return False
  if k>=3 and convex(p,mass,3)>d*comb(k,3):return False
 for j in [2,3]:
  if sum(tri(x,j)for x in T)>2*tri(p,j)+6*(b*tri(d,j)+tri(r,j)):return False
 return True
n=42;A=initial(n)
while True:
 P=sorted({p for p,h in A});H=sorted({h for p,h in A})
 pts={p:[t for t in gen([h for h in H if(p,h)in A],50,8*p)if pointOK(p,t)]for p in P}
 lns={h:list(gen([p for p in P if(p,h)in A],8,n+7*h))for h in H}
 A0={(p,h)for p,fs in pts.items()for t in fs for h in t}&{(p,h)for h,fs in lns.items()for t in fs for p in t}
 if A0==A:break
 assert A0 and A0<A;A=A0
assert [len(pts[p])for p in P]==[1,15,1,2,13] and sum(map(len,lns.values()))==10
L=sorted(A);assert L==[(5,0),(5,2),(7,0),(7,2),(7,4),(13,2),(13,4),(15,2),(15,4),(15,12),(21,2),(21,4),(21,12),(21,18)]
price=dict(zip(L,(-19,30,117,-91,-299,-96,2333,139,-553,-135,-222,829,940,0)))
sp=[sum(price[p,h]for h in t)-2*p for p,fs in pts.items()for t in fs]
sl=[-sum(price[p,h]for p in t)+h for h,fs in lns.items()for t in fs]
assert min(sp+sl)>=0 and -2*400*n+400*n==-16800
print('PASS: both same-type circles; initial domains empty at 36,38,40; 42 has 32 point and 10 line profiles, all nonnegative tariffs, aggregate -16800')
