"""Pure-Python 43-pivot local arithmetic; no rank or coverage claim outside the bound sample."""
from fractions import Fraction
from math import gcd,lcm,isqrt
from functools import lru_cache
from collections import Counter
import hashlib,time,sys,base64,zlib
N37=[34359738456,34359738784,34359739936,68719477377,68719478017,68719476806,33,10,18,12,20,103079911424,103080607744,34362886144,68724199424,67584,36864,264192,135168,18432,12288,4202496,2113536,71672266752,74222403584,44090523648,52110032896,51824820224,43092279296,73089941504,70917292032,1082130432,553648128,301989888,201326592,503330823,1635801144]
def leading(a):
 a=[row[:] for row in a];n=len(a);last=1;ret=[]
 for k in range(n):
  t=a[k][k]
  if t<=0:raise ValueError('pivot not positive definite')
  ret.append(t)
  for i in range(k+1,n):
   for j in range(k+1,i+1):
    a[i][j],r=divmod(t*a[i][j]-a[i][k]*a[j][k],last);assert not r
    a[j][i]=a[i][j]
  last=t
 return ret
def div(x,d):
 q,r=divmod(x,d);assert not r;return q
@lru_cache(None)
def base():
 q=[[27*(i==j)+1-9*((m>>j)&1) for j in range(37)] for i,m in enumerate(N37)]
 ls=leading(q)
 a=[[Fraction(v) for v in row]+[Fraction(i==j) for j in range(37)] for i,row in enumerate(q)]
 for i in range(37):
  p=a[i][i];a[i]=[v/p for v in a[i]]
  for j in range(37):
   if j!=i:
    k=a[j][i];a[j]=[v-k*w for v,w in zip(a[j],a[i])]
 d=lcm(*(z.denominator for row in a for z in row[37:]))
 R=[[int(d*z) for z in row[37:]] for row in a]
 assert all(sum(q[i][k]*R[k][j] for k in range(37))==d*(i==j) for i in range(37) for j in range(37))
 return ls[-1],tuple(div(v,3**(2*i)) for i,v in enumerate(ls)),d,R
@lru_cache(None)
def col(mask):return tuple(1-9*((mask>>i)&1) for i in range(37))
@lru_cache(None)
def prod(mask):
 _,_,d,R=base();a=col(mask);return tuple(sum(u*v for u,v in zip(row,a)) for row in R)
@lru_cache(maxsize=131072)
def dot(a,b):return sum(u*v for u,v in zip(prod(a),col(b)))
def minors(F):
 det37,ld,d,R=base();keys=[x|(1<<35) for x in F[0][:3]]+[x|(1<<36) for x in F[1][:3]]
 C=[[d*(27*(i==j)+1)-dot(min(a,b),max(a,b)) for j,b in enumerate(keys)] for i,a in enumerate(keys)]
 L=leading(C); ds=ld+tuple(div(det37*x,d**(i+1)*3**(2*(37+i))) for i,x in enumerate(L))
 return ds,C,d,det37
def primes(k):return [p for p in range(3,k+1,2) if all(p%t for t in range(3,isqrt(p)+1,2))]
SMALL=primes(1999)
def jac(a,m):
 assert m>0 and m%2;a%=m;s=1
 while a:
  h=(a&-a).bit_length()-1;a>>=h
  if h%2 and m%8 in (3,5):s=-s
  if a%4==m%4==3:s=-s
  a,m=m%a,a
 return s if m==1 else 0
def strip(m,x):
 while (d:=gcd(m,x))!=1:m//=d
 return m
def jacbad(a,dd):
 m=strip(dd,2*3*7*a)
 if jac(-a,m)==-1:return True
 for p in SMALL:
  if m%p or p in (3,7):continue
  odd=0
  while not m%p:m//=p;odd^=1
  if odd and pow((-a)%p,(p-1)//2,p)==p-1:return True
 return jac(-a,m)==-1
@lru_cache(maxsize=65536)
def code(a,p):
 if p==2:
  v=(a&-a).bit_length()-1;return v%2,(a>>v)%8
 v=0
 while not a%p:a//=p;v^=1
 return v,int(pow(a%p,(p-1)//2,p)!=1)
def eps(ds,p):
 b0=0;u0=1 if p==2 else 0;e=0;minus=p%4==3
 for a in ds:
  b,u=code(a,p)
  if p==2:
   up=(-u)%8;e^=((u0-1)//2*((up-1)//2)+b0*((up*up-1)//8)+b*((u0*u0-1)//8))%2
  else:e^=(minus&b0&b)^(u0&b)^((u^minus)&b0)
  b0=b;u0=u
 return e^(((u0-1)//2)%2 if p==2 else b0&minus)
def prefixes(vals):
 d=1;arr=[]
 for x in vals:d*=x;arr.append(d)
 return arr
def check_controls():
 import random
 ref=[1]*42+[7,7];stream=random.Random(729)
 for k in range(12):
  F=[[int(i==j) for j in range(44)] for i in range(43)]
  for _ in range(15):
   i,j=stream.sample(range(44),2);u=stream.choice([-3,-2,-1,1,2,3])
   for row in F:row[i]+=u*row[j]
  for _ in range(3):
   i=stream.randrange(43);p=stream.choice([2,3,5,7,11,13]);F[i]=[v*p for v in F[i]]
  g=[[sum(x*y*t for x,y,t in zip(a,b,ref)) for b in F] for a in F];s=leading(g)
  assert eps(s,2)==eps(s,7)==1 and all(not eps(s,p) for p in SMALL[:53] if p!=7)
 assert eps(prefixes([1]*39+[2,5,5,5]),5)==1
 assert eps(prefixes([1]*41+[3,5]),5)==eps(prefixes([1]*41+[3,3]),3)==1
def run(raw):
 assert len(raw)==40*1639 and hashlib.sha256(raw).hexdigest()=='0838e3fbe5a12be52ccf97dab929953d1d3bab2a3bfb46f1deac037faeaf64b4'
 stat=Counter();collect=[];st=time.monotonic();check_controls()
 for k in range(0,len(raw),40):
  F=[[int.from_bytes(raw[k+20*i+5*j:k+20*i+5*j+5],'little') for j in range(4)] for i in (0,1)]
  s,c,d,det37=minors(F);D=s[-1]; ah=next((p for p in SMALL if p!=7 and p<=239 and eps(s,p)),-1)
  s2=eps(s,2);s7=eps(s,7);J=False
  for omit in range(6):
   ii=[j for j in range(6) if j!=omit];C0=[[c[i][j] for j in ii] for i in ii]
   a=div(det37*leading(C0)[-1],d**5*3**82)
   if jacbad(a,D):J=True;break
  stat[J,ah!=-1,s2==0 or s7==0]+=1
  collect.append((k//40,int(J),ah,s2,s7))
 print('1639 hist J,odd-H≤239,2-or-7-H',sorted(stat.items()),'union',1639-stat[False,False,False],flush=True)
 import json
 print('checks digest',hashlib.sha256(json.dumps(collect,separators=(',',':')).encode()).hexdigest(),'seconds',round(time.monotonic()-st,2),flush=True)
if __name__=='__main__':
 raw=zlib.decompress(base64.b85decode(''.join(open(sys.argv[1],encoding='ascii').read().split())));run(raw)
