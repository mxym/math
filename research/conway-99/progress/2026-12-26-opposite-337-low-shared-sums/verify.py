from itertools import product
def rows(e,k):
 n=[4,20,20,51]
 b=[e,16-e,8-e,9+e]
 for f in range(5):
  c=[f,8-f,16-f,9+f]
  for t in product(*(range(max(0,s+v-z),min(k,s,v)+1)for z,s,v in zip(n,b,c))):
   if sum(t)==k: yield f,tuple(z for i in range(4)for z in (t[i],c[i]-t[i]))
def maxr(a,b):
 h=[]
 for e in range(5):
  ns=[e,4-e,16-e,4+e,8-e,12+e,9+e,42-e]
  h.append(max(33-sum(max(0,p+q-u)for p,q,u in zip(x,y,ns))for f,x in rows(e,a)for g,y in rows(e,b)))
 return h
table=[[max(maxr(k,l)) for l in range(3)] for k in range(3)]
assert table==[[13,14,15],[14,15,16],[15,16,17]]
assert maxr(0,0)==[13,12,11,10,9]
assert 35+99+60+2*(-33-4-44)==32
assert 32+23+2*(-2*7+4)==35
assert 32+23-2*(2*7+4)==19
assert 32+23+2*(-3*7+4)==21
from itertools import combinations
from math import comb
assert all(set(a)&set(b) for a in combinations(range(6),4) for b in combinations(range(6),4))
assert all(set(a)&set(b) for a in combinations(range(3),2) for b in combinations(range(3),2))
assert 3*comb(2,2)+comb(3,2)==6 and 4*comb(2,2)==4 and 2*comb(5,2)==20
print("PASS: actual low edges, nine overlap maxima, square reflection, 335/232 receipts.")
