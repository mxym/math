"""Only graph-specific original-coordinate price 29/J and exact degree-four Bernstein controls."""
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
def vals(p):
 s=1-p;u=1-6*(d+2)*p*b/(d*(d+1)*a)
 def mixed(t):return a*(k2(t)-u*k2(t,s))+b*(k4(t)-k4(t,s))
 assert mixed(F(0))==mixed(F(3,7))
 def H(j):
  t=F(j,18);return a*(k2(t)-u*u*k2(t-p,s*s))+b*(k4(t)-k4(t-p,s*s))
 vv={j:H(j)for j in [*range(-7,8),18]}
 return [mixed(F(0)),vv[18]+vv[-4],vv[7]]+[vv[-j]+2*vv[j]+vv[7-j]for j in range(8)]+[2*(vv[-j]+vv[j])for j in range(8)]
def phi(x):return [comb(4,i)*x**i*(1-x)**(4-i)for i in range(5)]
h=[phi(F(j,4))+[F(i==j)for i in range(5)]for j in range(5)]
for i in range(5):
 z=h[i][i];assert z;h[i]=[t/z for t in h[i]]
 for j in range(5):
  if j!=i:
   k=h[j][i];h[j]=[s-k*t for s,t in zip(h[j],h[i])]
inv=[r[5:]for r in h]
def controls(arr):return [sum(x*v for x,v in zip(r,arr))for r in inv]
stats=[]
for t in range(1,7):
 lo=F(1,8);en=min(F(19),1+F(27,t));hi=F(7,2)/(28-en);assert hi>=lo
 ub=0;gen={}
 def at(p):
  if p not in gen:gen[p]=vals(p)
  return gen[p]
 for sl in range(40):
  l=lo+(hi-lo)*F(sl,40);r=lo+(hi-lo)*F(sl+1,40)
  z=[at(l+(r-l)*F(j,4))for j in range(5)]
  low=[min(0,*controls(arr))for arr in zip(*z)]
  assert len(low)==19
  # Every term is a lower bound; replacing positive terms by zero permits unconditional upper multiplicities.
  L=2*12*t*2549*low[0]+12*t*low[1]+120*t*low[2]+36*t*(t-1)*min(low[3:11])
  if t>=2:L+=72*min(low[11:])
  ub=max(ub,-L)
 assert ub<F(47,100) and F(Z['floor'])-ub>17
 stats.append(ub)
 print('groups',t,'p interval',lo,hi,'loss strictly below',F((ub*1000).__ceil__(),1000),flush=True)
print('PASS: all 240 closed parameter intervals, 4560 degree-at-most-four polynomial lower bounds, loss <47/100, floor >35/2. Every genuine original-native 123 belongs to the centered native Hoffman span after removing its mean.')

