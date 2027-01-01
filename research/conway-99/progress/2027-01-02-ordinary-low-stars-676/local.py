"""Two marked mates, and the boundary of a subset of an ordinary core."""
from math import comb
from itertools import product
def L(n):return comb(n,2)-max(0,n-6)
def sides(k,a):
 return [(c,r,L(c)-3*a+2*r) for c in range(2,k-1) for r in range(min(a,k-2-c)+1) if 3*a<=L(c+r) and 3*a-2*r<=L(c)]
def reject(g,d,E,u):
 return (g and d-2-E>=3 and u<max(2,g,2*g-comb(g,2))) or (g==2 and u==1 and E<2*(d-4)-1)
def band(M,k,s):
 count=left=0
 for a in range((M+1)//2,M):
  b=M-a
  for (c,r,D),(d,t,E)in product(sides(k,a),sides(k,b)):
   g=k-2-c-r;f=k-2-d-t;h=s-c-d;u=h-2*a-r;v=h-2*b-t
   if g>2*u or f>2*v:continue
   count+=1
   if reject(g,d,E,u) or reject(f,c,D,v):continue
   if max(0,r-2*u-f)*(d-6)>2*E or max(0,t-2*v-g)*(c-6)>2*D:continue
   left+=1
 return count,left
def core():
 # Neighbour-union lower bounds, needing only four-regular bipartite shores and mu=2.
 f=[0]
 for a in range(1,9):
  for v in range(1,9):
   t,r=divmod(4*a,v)
   if t+bool(r)<=4 and (v-r)*comb(t,2)+r*comb(t+1,2)<=2*comb(a,2):
    f.append(v);break
 assert f==[0,4,6,6,7,7,7,7,8]
 return [min(max(0,f[a]-(n-a))+max(0,f[n-a]-a)for a in range(n+1)) for n in range(1,9)]
def check():
 cells=[band(M,k,s) for M in (20,21) for k in (12,13,14)
        for s in [(39+(k>=13) if M==20 else 40+(k>=13)+(k==14))-1]]
 assert cells==[(1,0),(6,0),(4,0),(0,0),(2,0),(13,0)]
 mins=core();assert mins==[4,6,6,6,6,6,6,5]
 print('mate sums 20,21:',cells,'; unrestricted single-boundary lower bounds',mins)
