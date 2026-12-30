from pathlib import Path
from fractions import Fraction as F
from math import comb
import base64,gzip,json,sys
P=Path(__file__).resolve().parent;d=29
S=Path(sys.argv[1]).resolve()if len(sys.argv)>1 else P.parent/'2026-12-30-kw-eighteen-dimension-tariffs'
Z=json.loads(gzip.decompress(b''.join(base64.b64decode(f.read_text().strip(),validate=True)for f in sorted(S.glob('prices-*.b64')))))['29/J']
q={key:F(v)for typ,key,v in Z['terms']if key.startswith('scheme/')};assert set(q)=={'scheme/7/30/1','scheme/8/29/2','scheme/8/29/4'}
a,b=q['scheme/8/29/2'],q['scheme/8/29/4'];assert a>0 and b>0 and F(Z['floor'])>F(35,2)
def k2(t,v=1):return F(d*t*t-v,d-1)
def k4(t,v=1):return F((d+2)*(d+4)*t**4-6*(d+2)*t*t*v+3*v*v,(d-1)*(d+1))
def phi(x):return [comb(4,i)*x**i*(1-x)**(4-i)for i in range(5)]
h=[phi(F(j,4))+[F(i==j)for i in range(5)]for j in range(5)]
for i in range(5):
 z=h[i][i];assert z;h[i]=[t/z for t in h[i]]
 for j in range(5):
  if j!=i:
   k=h[j][i];h[j]=[s-k*t for s,t in zip(h[j],h[i])]
inv=[r[5:]for r in h]
def controls(arr):return [sum(x*v for x,v in zip(r,arr))for r in inv]
def val(p):
 s=1-p;u=1-6*(d+2)*p*b/(d*(d+1)*a)
 def mixed(x):return a*(k2(x)-u*k2(x,s))+b*(k4(x)-k4(x,s))
 def B(j):
  x=F(j,18);return a*(k2(x)-u*u*k2(x-p,s*s))+b*(k4(x)-k4(x-p,s*s))
 assert mixed(F(0))==mixed(F(4,9))
 return [mixed(F(0)),B(18)]+[B(j)for j in range(-7,8)]
def prove_second(steps=160):
 p0=F(7,18);cache={}
 def get(p):
  if p not in cache:cache[p]=val(p)
  return cache[p]
 ub=0
 for i in range(steps):
  lo=p0+(1-p0)*F(i,steps);hi=p0+(1-p0)*F(i+1,steps)
  mmax=35 if not i else min(30,F(11,18*lo-7).__floor__())
  jl=max(-7,((2*lo-1)*18).__ceil__())
  samples=[get(lo+(hi-lo)*F(j,4))for j in range(5)]
  cc=[controls(y)for y in zip(*samples)]
  K=max([0]+[max(x-y for x,y in zip(cc[-1],cc[j+9]))/F(7-j)for j in range(jl,7)])
  mix=min(0,*cc[0]);diag=min(0,*cc[1]);right=min(0,*cc[-1])
  for m in range(1,mmax+1):
   defmax=11*m-(18*lo-7)*m*m
   if defmax<0 or(jl>7 and m>1):continue
   loss=-(2*m*2549*mix+m*diag+m*(m-1)*right-K*defmax)
   ub=max(ub,loss)
 assert F(Z['floor'])-ub>17 and ub<F(49,100)
 print('PASS residual min:',steps,'closed intervals, at most 35 exceptional axes at the left endpoint, ≤30 above; loss <',F((ub*1000).__ceil__(),1000))
prove_second()
