import model
from itertools import product,combinations
z={'adds':model.adds}
pairs=list(product((0,2,4),(1,3,5)))
def gfor(L):
 g=[0]*18
 for i in range(6):
  for a,b in [(i,(i+1)%6),(i,6+2*i),(i,7+2*i),(6+2*i,7+2*i)]:z['adds'](g,a,b)
 for (i,j),h in zip(pairs,L):
  for a,b in product(range(2),repeat=2):
   if h>>(2*a+b)&1:z['adds'](g,6+2*i+a,6+2*j+b)
 return g
def orbit(L):
 for sign,t in product((1,-1),range(6)):
  perm=[(sign*i+t)%6 for i in range(6)]
  for f in range(64):
   w=[0]*9
   for (i,j),h in zip(pairs,L):
    u,v=perm[i],perm[j];r=f>>i&1;s=f>>j&1
    for a,b in product(range(2),repeat=2):
     if not h>>(2*a+b)&1:continue
     c,d=(a^r,b^s)if u%2==0 else (b^s,a^r)
     w[pairs.index((u,v)if u%2==0 else(v,u))]|=1<<(2*c+d)
   yield tuple(w)
