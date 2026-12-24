"""All local arithmetic checks for the uniform s=27 exclusion."""
from itertools import product, combinations
from functools import lru_cache
def canonical(w):return next((i for i in w if i),0)==1
def Q(w):a,b,c,d,e=w;return (a*a+b*c-d*e)%7
def T(w):
 a,b,c,d,e=w
 return ((a,b,0,d),(c,-a,-d,0),(0,e,a,c),(-e,0,b,-a))
for w in product(range(7),repeat=5):
 M=T(w)
 for i in range(4):
  for j in range(4):assert sum(M[i][k]*M[k][j]for k in range(4))%7==(Q(w)if i==j else 0)
# Height surplus L=51 or 52 at a projective plane.
assert 51+7*0<57 and 8*51<2*400
assert [h for h in range(8)if (q:=52+7*h-57)>=0 and q%2==0 and q<=16]==[1,3]
# Q-(3,7) four-space quotient, both norm square classes. Show no 9-clique
# (stronger than the required impossibility of a 13-clique) by ALL vertices.
def g(u,v):return sum(x*y*k for x,y,k in zip(u,v,(1,1,1,3)))%7
V=[w for w in product(range(7),repeat=4)if canonical(w)];O=[w for w in V if not g(w,w)]
for sq in (1,6):
 src=[u for u in V if pow(g(u,u),3,7)==sq]
 mask=[sum(1<<i for i,y in enumerate(O)if not g(x,y))for x in src]
 G=[sum(1<<k for k,b in enumerate(mask)if(a&b).bit_count()==2)for a in mask]
 assert len(src)==175 and len(O)==50 and {a.bit_count()for a in G}=={84}
 nodes=[0]
 def possible(P,r):
  nodes[0]+=1
  if r==0:return True
  while P.bit_count()>=r:
   b=P&-P;P^=b
   if possible(P&G[b.bit_length()-1],r-1):return True
  return False
 assert not possible((1<<175)-1,9)
 print("square type",sq,"full no-9-clique recursion nodes",nodes[0])
assert 1+8*3//2==13 and 27%2
print("PASS: positive odd payer support cannot be 27, independently of all Fano types.")
