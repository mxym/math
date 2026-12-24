from itertools import combinations,product
from functools import lru_cache
@lru_cache(None)
def ps(n):
 v=set()
 for p in range(1,n):
  P=list(range(p));N=list(range(p,n));E=[(x,y)for x in P for y in N]
  for s in range(1<<len(E)):
   adj=[set()for _ in range(n)]
   for j,(x,y)in enumerate(E):
    if s>>j&1:adj[x].add(y);adj[y].add(x)
   if any(len(adj[i]&adj[j])>2 for i,j in combinations(range(n),2)):continue
   K=[4-len(a)for a in adj]
   if min(K)<0:continue
   v.add((sum(K),sum(x*(x-1)//2 for x in K)))
 return v
def powset(vals,n,ub):
 S={(0,0)}
 for _ in range(n):S={(a+c,b+d)for a,b in S for c,d in vals if a+c<=ub and b+d<=112}
 return S

def bounds(j):
 P,N=(1,int(j==2));M=14-j
 f=(6 if j==1 else 13);z=71+3*j
 cap=(9 if j==1 else 11) # independently published unconditional bound
 good={}
 for n in range(1,cap+1):
  kmax=2*M//5
  if z-(4+j)*n<f:continue
  pp=powset(ps(4+j),n,140)
  ff=powset([(k,k*(k-1)//2)for k in range(2,kmax+1)],f,140)
  vv=powset([(k,k*(k-1)//2)for k in range(kmax+1)],z-(4+j)*n-f,140)
  union={(a+b,d+c)for a,d in ff for b,c in vv if a+b<=140 and d+c<=112}
  for e in range(3):
   g=e+4*(P-N);w=10*M-2*(e+g)
   t=M*(M-7)+12*P-16*N-e-8*g
   for v in range(min(t,e*(e-1)//2+g*(g-1)//2)+1):
    if any((w-a,t-v-b) in union for a,b in pp):good.setdefault(e,set()).add(n)
 return {e:max(v)for e,v in good.items()}
b1=bounds(1);b2=bounds(2)
print("Native one-double, two-double: caps by positive-single edge count",b1,b2)
assert max(b1.values())==8 and max(b2.values())==9
assert b1.get(1,0)<=5 and b1.get(2,0)<=5 and b2.get(1,0)<=8 and b2.get(2,0)<=6
for k in range(1,15):
 e=k*(k-1)//2
 assert 2*e-5*k==k*(k-6) and 2*e-3*k==k*(k-4)
print("PASS native 028 split capacities and cluster energy arithmetic.")
