from fractions import Fraction as F
from itertools import product
from functools import lru_cache
def dot(a,b):return sum(x*y for x,y in zip(a,b))%7
def neg(a):return tuple(-x%7 for x in a)
P=[a for a in product(range(7),repeat=5) if dot(a,a)==1]
o=(1,0,0,0,0)
def rel(a,b):return 7 if a==b else 8 if a==neg(b) else dot(a,b)
representatives={rel(o,y):y for y in P}
assert len(P)==2450 and len(representatives)==9
@lru_cache(None)
def convolution(f):
 return tuple(sum(f[rel(o,z)]*f[rel(z,y)] for z in P) for h,y in sorted(representatives.items()))
def kernel(f,projector):
 c=convolution(tuple(f))
 if projector:assert all(c[i]*f[7]==f[i]*c[7] for i in range(9))
 assert c[7]>0
 return tuple(F(z,c[7]) for z in c)
fs=[(0,1,0,0,0,0,-1,8,-8),(4,-1,-2,1,1,-2,-1,48,48),(0,-1,4,0,0,-4,1,48,-48),(0,-1,-2,4,-4,2,1,48,-48),(0,-1,-2,-3,3,2,1,48,-48),(-8,17,-8,-8,-8,-8,17,192,192),(173,-208,711,-589,-589,711,-208,10000,10000)]
ks=[kernel(f,i!=6) for i,f in enumerate(fs)]
assert convolution(fs[0])==tuple(112*z for z in fs[0])
def solve(m,b):
 m=[list(map(F,x))+[F(y)] for x,y in zip(m,b)]
 n=len(m)
 for i in range(n):
  j=next(j for j in range(i,n) if m[j][i]);m[i],m[j]=m[j],m[i]
  m[i]=[a/m[i][i] for a in m[i]]
  for j in range(n):
   if j!=i:m[j]=[a-m[j][i]*v for a,v in zip(m[j],m[i])]
 return [r[-1] for r in m]
def table(cost):
 if cost==20:angles=[F(t) for t in [0,1,2,3,5]];theta=F(25,4);keys=[(1,0),(2,1),(3,1),(5,0)]
 if cost==22:angles=[F(i,2) for i in (1,3,5,9)];theta=F(63,10);keys=[(0,1),(4,1),(6,0)]
 if cost==24:angles=[F(t) for t in (0,1,2,4)];theta=F(63,10);keys=[(0,1),(6,0)]
 base=18-F(cost,4);typ=[]
 for t in angles:
  z=t/base;h=z.numerator*pow(z.denominator,-1,7)%7;typ.append((t,h,False))
  if h in (1,6):typ.append((t,7 if h==1 else 8,True))
 rows=[([ks[j][h]*t**p for t,h,b in typ],base**p) for j,p in keys]
 rows += [([t*t-theta for t,h,b in typ],base*base-theta),([-int(t==max(angles)) for t,h,b in typ],12)]
 used=[i for i,(t,h,b) in enumerate(typ) if cost!=24 or not b]
 assert len(used)==len(rows)
 pi=solve([[row[0][i] for row in rows] for i in used],[-1]*len(used))
 assert min(pi)>=0
 assert all(sum(w*row[0][i] for w,row in zip(pi,rows))<=-1 for i in range(len(typ)))
 cap=1+sum(w*row[1] for w,row in zip(pi,rows));floor=cap.numerator//cap.denominator
 assert floor=={20:248,22:153,24:86}[cost]
 return cap,pi,typ,rows
if __name__=='__main__':
 for c in (20,22,24):
  cap,pi,typ,_=table(c);print(c,'<=',cap,'unit dual weights:',*[str(x) for x in pi])
 print('PASS all 2450 oriented directions, exact PSD squares, caps 248/153/86.')