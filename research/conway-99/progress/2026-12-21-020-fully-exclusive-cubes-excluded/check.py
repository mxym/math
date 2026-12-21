"""Pure integer certificate: product-12 equilateral triple, three wholly exclusive cubes."""
from itertools import product,permutations
from collections import Counter
from fractions import Fraction as F
V=range(11); C=[4]*8+[2,2,63]
# 0..5 = cube index and +/-; 6,7 = common odd +/-; 8,9 = common blank +/-; 10 = exterior zero
def signatures():
 for i in V:
  if i<6:
   k=[3*int(j==(i^1))+int(j//2!=i//2 and j%2==i%2) for j in range(6)]
   yield i,tuple(k+[int(j!=i%2)for j in range(2)]+[0,0,8])
  elif i<10:
   k=[int(i<8 and j%2!=i%2)for j in range(6)];degree=3 if i<8 else 4
   for u in range(3):
    yield i,tuple(k+[int(j!=i%2)*(degree-u)for j in range(2)]+[int(j!=i%2)*u for j in range(2)]+[14-sum(k)-degree])
  else:
   words=[tuple(x for v in q for x in (v,v))for q in product(range(2),repeat=3)]
   words.extend(tuple(int(j%2==h)for j in range(6))for h in (0,1))
   for k in words:
    for op,on,bp in product(range(5),range(5),range(3)):
     bn=op-on+bp+k[0]-k[1];rest=14-sum(k)-op-on-bp-bn
     if 0<=bn<=2 and rest>=0:yield i,tuple([*k,op,on,bp,bn,rest])
P=[tuple(((2*p[i//2]+(i%2))^s)if i<6 else (i^s) if i<10 else i for i in V)for p in permutations(range(3))for s in (0,1)]
# entry: type, first color, second, orbit-sum divisor, multiplier.
CF=[('e',10,6,1,922),('e',10,8,1,678),('w',0,2,4,2147),('w',0,3,8,532),
 ('w',0,7,1,-1210),('w',0,9,2,-2373),('w',6,7,2,1335),('w',6,9,1,1495),
 ('w',6,10,1,10),('w',8,9,2,1695)]
cs=Counter()
for t,a,b,d,l in CF:
 for i,j in set((p[a],p[b])for p in P):cs[t,i,j]+=F(l,d)
def value(h,k):
 return sum(m*((int(h==i)*k[j]-int(h==j)*k[i]) if t=='e' else
   2*k[i]*(k[j]-int(i==j))+int(h==i)*k[j]+int(h==j)*k[i]) for (t,i,j),m in cs.items())
S=list(signatures());assert len(S)==374 and all(sum(k)==14 and min(k)>=0 for h,k in S)
v=min(value(h,k)for h,k in S);rhs=sum(m*4*C[i]*(C[j]-int(i==j))for (t,i,j),m in cs.items()if t=='w')
assert v==0 and rhs==-752;print('374 admissible relaxed signatures; minimum',v,'; required total',rhs,'; PASS')

