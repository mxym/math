from math import comb
from itertools import combinations,product
def pool():
 G=set()
 for mask in range(64):
  d=[0]*5
  if mask==63:continue # physical codegree, two vertices share all three
  for i,(a,b) in enumerate(product(range(2),range(2,5))):
   if mask>>i&1:d[a]+=1;d[b]+=1
  j=[4-z for z in d];G.add((sum(j),sum(comb(z,2)for z in j)))
 return G
def conv(A,B):return {(x+y,z+w)for x,z in A for y,w in B if x+y<=130 and z+w<=78}
rp=[{(0,0)}];up=[{(0,0)}];gs=pool();sj={(z,comb(z,2))for z in range(8)}
for i in range(14):rp.append(conv(rp[-1],gs))
for i in range(73):up.append(conv(up[-1],sj))
def me(n,k,s):
 if abs(s)>n*k or (s+n*k)%2:return 10**8
 lo=-n+2*((s+n*k)//(2*k));b=(s-k*lo)//2
 return lo*lo*(k-b)+(lo+2)**2*b
def viable(n,e,w):
 E=52+2*e
 for x,y in rp[n]:
  if (130-4*e-x,78-9*e-w-y)not in up[73-5*n]:continue
  L=(20*n-x)//2;S=12*n+4*L-2*e*n
  if me(n,E,S)+me(n,169-E,-n-S)<=169*n+9*n*(n-1):
   yield L,S,me(n,E,S)+me(n,169-E,-n-S)
