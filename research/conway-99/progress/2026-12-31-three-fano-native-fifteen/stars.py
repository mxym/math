"""Generate the two independent sign chambers of the split two-cube problem."""
from itertools import product,combinations
from io import StringIO

def data(E,tau):
 edge,I,k1,k2,K,den,vals=[E[x]for x in ('edge','I','k1','k2','K','den','vals')]
 p=65521;dinv=pow(den,-1,p)
 m=sorted(int(2*s)for s in vals(16,1));assert len(m)==415 and max(m)<p
 def cube(d):
  if d==0:return [0]
  if d==1:return [1<<i for i in range(8)]
  return [1<<i|1<<j for i in range(4)for j in range(4,8)]
 def vrow(a):return [a[i]for i in I]
 def project(v):return [sum(a*b for a,b in zip(r,v))*dinv%p for r in K]
 def dot(v,w):return sum(a*b for a,b in zip(v,w))
 rows=[]
 for d in range(3):
  for a,b,t,s in product(cube(d),cube(d),range(4),range(16)):
   for J in combinations(range(5),t):
    M=a|(b<<8)|(sum(1<<i for i in J)<<16)|(s<<21)
    n1,n2=[sum(M>>i&1 for i in l)for l in (k1,k2)]
    if n1 not in (0,3)or n2 not in(0,3):continue
    for fx,gx in product((-1,1)if n1==0 else (0,),(-1,1)if n2==0 else(0,)):
     v=vrow([1-9*(M>>i&1)for i in range(25)]+[63*fx,63*gx]);w=project(v)
     rows.append([2*d,M,fx,gx,(28-dot(v,w))%p,*v,*w])
 def canon(arr):
  blocks=sorted(tuple(sorted((arr[i+j],arr[i+j+4])for j in range(4)))for i in(0,8))
  return tuple(pair[k]for b in blocks for k in(0,1)for pair in b)+tuple(sorted(arr[16:21]))+tuple(arr[21:25])
 com=k1&k2; where=[(i,)for i in com]+[(i,j)for i in k1-com for j in k2-com]
 assert len(where)==105 and tau in(-1,1)
 pins=set()
 for plus,minus in product(where,repeat=2):
  if set(plus)&set(minus) or 24 in plus or 23 in minus:continue
  if (22 if tau==1 else 21)in plus or(21 if tau==1 else 22)in minus:continue
  if any(edge(i,j)for sh in (plus,minus)for i,j in combinations(sh,2)):continue
  arr=tuple(int(i in plus)-int(i in minus)for i in range(25))
  if sum(arr[:8])==sum(arr[8:16]):pins.add(canon(arr))
 assert len(rows)==3643 and len(pins)==20
 o=StringIO();print(len(m),*m,file=o);print(len(rows),len(pins),file=o)
 for r in rows:print(*r,file=o)
 for arr in sorted(pins):
  v=vrow([63*x for x in arr+(4,4*tau)]);w=project(v);z=(882-dot(v,w))%p;assert z
  print(-7*sum(arr[:16]),sum(1<<i for i,t in enumerate(arr)if t),z,*w,file=o)
 return o.getvalue()
