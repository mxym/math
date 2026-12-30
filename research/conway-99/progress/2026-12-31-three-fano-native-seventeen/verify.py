"""Three actual Fanos vs 18 native labels: exact outward station replay."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from functools import lru_cache
from math import lcm
def inv(a):
 n=len(a);a=[[F(x)for x in r]+[F(i==j)for j in range(n)]for i,r in enumerate(a)]
 for j in range(n):
  k=next(k for k in range(j,n)if a[k][j]);a[j],a[k]=a[k],a[j]
  p=a[j][j];a[j]=[v/p for v in a[j]]
  for k in range(n):
   if k!=j and a[k][j]:
    c=a[k][j];a[k]=[v-c*w for v,w in zip(a[k],a[j])]
 return [r[n:]for r in a]
def comp(n):
 # Independent direct integer Cartan construction for all allowable arms.
 def add(edges):
  T=[[2*int(i==j)for j in range(n)]for i in range(n)]
  for i,j in edges:T[i][j]=T[j][i]=-1
  s=sum(map(sum,inv(T)));assert (2*s).denominator==1 and s>=F(n,2);return s
 yield add([(i,i+1)for i in range(n-1)])
 for x in range(1,n):
  for y in range(x,n):
   z=n-1-x-y
   if z<y or sum(F(1,t+1)for t in(x,y,z))<=1:continue
   t=0;es=[]
   for L in(x,y,z):
    r=0
    for _ in range(L):t+=1;es.append((r,t));r=t
   assert t==n-1
   yield add(es)
C={n:set(comp(n))for n in range(1,19)}
@lru_cache(None)
def vals(n,m):
 if n==0:return {F(0)}
 return {a+b for k in range(m,n+1)for a in C[k]for b in vals(n-k,k)}
def edge(i,j):
 return i<16 and j<16 and i//8==j//8 and (i//4)%2!=(j//4)%2 and i%4!=j%4
k1=set(range(4))|set(range(8,12))|set(range(16,23))
k2=set(range(4,8))|set(range(12,16))|set(range(16,21))|{23,24}
f=[0]*25;g=f.copy();f[23],f[24],g[21],g[22]=1,-1,1,-1
bas=[[28 if i==j else (1-9*edge(i,j)) for j in range(25)]+[63*f[i],63*g[i]]for i in range(25)]+[[63*x for x in f]+[882,252],[63*x for x in g]+[252,882]]
I=[i for i in range(27)if i!=15]
Q=inv([[bas[i][j]for j in I]for i in I]);den=lcm(*(v.denominator for row in Q for v in row));K=[[int(v*den) for v in row]for row in Q]
def cross(v,w):return sum(x*sum(a*b for a,b in zip(row,w))for x,row in zip(v,K))
col=[bas[15][i]for i in I];assert cross(col,col)==28*den
def local(d):return [0]if d==0 else [1,16]if d==1 else [17,33]
def main():
 vals18=vals(18,1);assert len(vals18)==623
 out=[];histo=Counter()
 for d in range(3):
  for a,b,t,extra in product(local(d),local(d),range(4),range(16)):
   mask=a|(b<<8)|(((1<<t)-1)<<16)|(extra<<21)
   n1,n2=(sum(mask>>i&1 for i in k)for k in(k1,k2))
   if n1 not in(0,3)or n2 not in(0,3):continue
   for fx,gx in product((-1,1)if n1==0 else(0,),(-1,1)if n2==0 else(0,)):
    v=[1-9*(mask>>i&1)for i in range(25)]+[63*fx,63*gx];v=[v[i]for i in I];h=2*d
    z=F(28*den-cross(v,v),den);assert z>0
    s=(F(64,9*h*h)*z) if h else None
    out.append((h,s));histo[h]+=1
 assert histo=={0:10,2:22,4:20}
 svals={s for h,s in out if h}
 half={s for s in svals if (2*s).denominator==1};assert half=={F(7,2),F(9,2),F(11,2)}
 assert len(svals)==16 and not vals18&svals and min(vals18)==9
 print('exact PASS: 26x26 Schur; 52 outside signatures',sorted(histo.items()),'; 16 positive-height masses; 3 half-integral, all below 9;',len(vals18),'actual forest masses')
if __name__=='__main__':main()
