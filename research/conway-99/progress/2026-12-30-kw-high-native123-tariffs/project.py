from pathlib import Path
from fractions import Fraction as F
from math import comb,lcm
import base64,gzip,json,sys,itertools
P=Path(__file__).resolve().parent
def vals(p,d,a,b):
 s=1-p;u=1-6*(d+2)*p*b/(d*(d+1)*a)
 def k2(t,v):return F(d*t*t-v,d-1)
 def k4(t,v):return F((d+2)*(d+4)*t**4-6*(d+2)*t*t*v+3*v*v,(d-1)*(d+1))
 def mixed(t):return a*(k2(t,1)-u*k2(t,s))+b*(k4(t,1)-k4(t,s))
 assert mixed(F(0))==mixed(F(3,7))
 def H(j):
  t=F(j,18);return a*(k2(t,1)-u*u*k2(t-p,s*s))+b*(k4(t,1)-k4(t-p,s*s))
 v={j:H(j)for j in [*range(-7,8),18]}
 return [mixed(F(0)),v[18]+v[-4],v[7]]+[v[-j]+2*v[j]+v[7-j]for j in range(8)]+[2*(v[-j]+v[j])for j in range(8)]
def phi(x):return [comb(4,i)*x**i*(1-x)**(4-i)for i in range(5)]
h=[phi(F(j,4))+[F(i==j)for i in range(5)]for j in range(5)]
for i in range(5):
 z=h[i][i];assert z;h[i]=[t/z for t in h[i]]
 for j in range(5):
  if j!=i:
   k=h[j][i];h[j]=[s-k*t for s,t in zip(h[j],h[i])]
inv=[r[5:]for r in h]
def controls(arr):return [sum(x*v for x,v in zip(r,arr))for r in inv]
def coeffs(t,N):
 # In mixed ordered pairs N is unknown so always use min(D,0) for the mixed term.
 for k in itertools.combinations_with_replacement(range(1,7),t):
  m=2*sum(k); s=sum(4*x*(x-1)for x in k);total=2*sum(x*y for x,y in itertools.combinations(k,2))
  # For any pair of group sizes, worst adjacent conversion cost is achieved by none, or largest product.
  for e in ({0,2*k[-1]*k[-2]}if t>=2 else {0}): yield (2*m*(N-m),m,s,total-e,e)
def check(d,N,steps,b):
 a,b=F(1),F(b)
 out=[];cache={}
 def calc(p):
  if p not in cache:cache[p]=vals(p,d,a,b)
  return cache[p]
 for t in range(1,7):
  lo=F(1,8);hi=F(7,2)/(28-min(F(19),1+F(27,t)));cc=list(set(coeffs(t,N)));best=F(0)
  for j in range(steps):
   z=[calc(lo+(hi-lo)*F(4*j+i,4*steps))for i in range(5)]
   lower=[min(controls(x))for x in zip(*z)]
   bs=[min(0,lower[0]),lower[1],lower[2],min(lower[3:11]),min(lower[11:])]
   den=lcm(*(x.denominator for x in bs));args=[int(x*den)for x in bs]
   best=min(best,F(min(sum(x*y for x,y in zip(g,args))for g in cc),den))
  out.append(best)
 return (-min(out)).__ceil__()
C={26:{5:1751,7:1759,8:1766,9:1773,11:1792},27:{5:1810,7:1814,8:1818,9:1823,11:1837},28:{5:1873,7:1874,8:1875,9:1878,11:1888}}
def all_bounds(used):
 for (d,b) in sorted(used):
  assert check(d,{26:2076,27:2238,28:2411}[d],12,b)==C[d][b]
  print('PASS projected scalar pair',d,b,C[d][b],flush=True)
