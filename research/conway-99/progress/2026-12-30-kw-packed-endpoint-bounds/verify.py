"""Only graph-specific original-coordinate price 29/J and exact degree-four Bernstein controls."""
from pathlib import Path
from fractions import Fraction as F
from math import comb
from itertools import combinations_with_replacement
import base64,gzip,json,sys
d=int(sys.argv[2]);goal=sys.argv[3];N={27:2238,28:2411,29:2549}[d]
P=Path(__file__).resolve().parent
S=Path(sys.argv[1]).resolve()if len(sys.argv)>1 else P.parent/'2026-12-30-kw-eighteen-dimension-tariffs'
Z=json.loads(gzip.decompress(b''.join(base64.b64decode(f.read_text().strip(),validate=True)for f in sorted(S.glob('prices-*.b64')))))[f'{d}/{goal}']
q={key:F(v)for typ,key,v in Z['terms']if key.startswith('scheme/')};assert all(k in (f'scheme/8/{d}/2',f'scheme/8/{d}/4') or k.endswith('/1') for k in q)
a,b=q[f'scheme/8/{d}/2'],q[f'scheme/8/{d}/4'];assert a>0 and b>0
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
 shapes=[]
 for K in combinations_with_replacement(range(1,7),t):
  m=2*sum(K);inside=sum(2*k*(2*k-2) for k in K);blocks=sum(x*y for i,x in enumerate(K)for j,y in enumerate(K)if i!=j)
  shapes.append((m,inside,blocks,2*K[-1]*K[-2]if t>=2 else 0))
 for sl in range(40):
  l=lo+(hi-lo)*F(sl,40);r=lo+(hi-lo)*F(sl+1,40)
  z=[at(l+(r-l)*F(j,4))for j in range(5)]
  lows=[min(controls(arr))for arr in zip(*z)]
  D=min(0,lows[0]);diag=lows[1];inner=lows[2];dn=min(lows[3:11]);da=min(lows[11:])
  L=min(2*m*(N-m)*D+m*diag+inside*inner+blocks*dn+pa*min(0,da-dn)for m,inside,blocks,pa in shapes)
  ub=max(ub,-L)
 
 stats.append(ub)
 print('groups',t,'p interval',lo,hi,'loss strictly below',F((ub*1000).__ceil__(),1000),flush=True)
cut=F(Z['floor'])-max(stats);print('native123: signed objective lower',float(cut),'exact integer endpoint',cut.__ceil__(),flush=True);assert cut.__ceil__()=={(28,'J'):19,(28,'minusJ'):-31,(27,'J'):21,(27,'minusJ'):-29}[(d,goal)]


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
  mmax=(d+6) if not i else min(d+1,F(11,18*lo-7).__floor__())
  jl=max(-7,((2*lo-1)*18).__ceil__())
  samples=[get(lo+(hi-lo)*F(j,4))for j in range(5)]
  cc=[controls(y)for y in zip(*samples)]
  K=max([0]+[max(x-y for x,y in zip(cc[-1],cc[j+9]))/F(7-j)for j in range(jl,7)])
  mix=min(0,*cc[0]);diag=min(0,*cc[1]);right=min(0,*cc[-1])
  for m in range(1,mmax+1):
   defmax=11*m-(18*lo-7)*m*m
   if defmax<0 or(jl>7 and m>1):continue
   loss=-(2*m*N*mix+m*diag+m*(m-1)*right-K*defmax)
   ub=max(ub,loss)
 cut=F(Z['floor'])-ub;print('lattice gap: signed objective lower',float(cut),'exact integer endpoint',cut.__ceil__(),flush=True);assert cut.__ceil__()=={(28,'J'):19,(28,'minusJ'):-31,(27,'J'):21,(27,'minusJ'):-29}[(d,goal)]
 print('PASS residual minimum:',steps,'closed intervals, correct dimensions',d+6,d+1,'debit <',F((ub*1000).__ceil__(),1000))
prove_second()
