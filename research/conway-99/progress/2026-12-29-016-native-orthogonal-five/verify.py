from fractions import Fraction as F
from pathlib import Path
from itertools import combinations,product
from math import lcm
import runpy,sys,json
P=Path(__file__).resolve().parent
pred=Path(sys.argv[1]) if len(sys.argv)==2 else P.parent/'2026-12-29-016-split-orthogonal/verify.py'
d=runpy.run_path(str(pred));K=d['K'];iv=d['I'];G=d['G'];S=sorted(d['S']);psd=d['psd'];inv=d['inv']
VV=[[1-2*(s>>i&1)for i in range(16)]for s in S]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mv(m,x):return [dot(r,x)for r in m]
U=[[1<<i|1<<j for i,j in combinations(g,2)if (G[i]&G[j]).bit_count()==1]for g in [range(8),range(8,16)]]
Ms=sorted({0}|{1<<i|1<<j for i in range(8)for j in range(8,16)}|{h|v for h in U[0]for v in U[1]})
assert list(map(len,U))==[8,8] and len(Ms)==129
cost=json.loads((P/'prices.json').read_text());seen=set();cnt=[]
for order in (6,5):
 assert order in (5,6)
 if order==5:
  import gzip,base64
  cost=json.loads(gzip.decompress(base64.b64decode((P/'five-prices.b64').read_bytes())))
 seen=set();cnt=[]
 for ts in combinations(range(9),order):
  V=[VV[t]for t in ts];VI=[mv(iv,z)for z in V]
  R=[[56*(i==j)-63*dot(V[i],VI[j])for j in range(order)]for i in range(order)]
  if not psd(R):continue
  if order==5 and ts in ((0,1,4,5,8),(0,2,3,6,7)):continue
  ri=inv(R);key=','.join(map(str,ts));seen.add(key)
  den=lcm(*(x.denominator for r in ri for x in r));ri=[[int(x*den)for x in r]for r in ri]
  tri=[(i,j)for i in range(17+order)for j in range(i,17+order)]
  tariff=[(tri[k],val)for k,val in cost[key]];assert len(dict(tariff))==len(tariff)
  def weight(x):return sum(v*x[a]*x[b]for (a,b),v in tariff)
  T=[[0]*(17+order) for _ in range(17+order)];T[0][0]=83
  for i in range(16):
   T[0][1+i]=10
   for j in range(i,16):T[1+i][1+j]=10 if i==j else 2-(G[i]>>j&1)-(G[i]&G[j]).bit_count()
   for j in range(order):T[1+i][17+j]=-4*V[j][i]-sum(V[j][k]for k in range(16)if G[i]>>k&1)
  for i in range(order):
   for j in range(i,order):T[17+i][17+j]=56*(i==j)-dot(V[i],V[j])
  req=sum(v*T[i][j]for (i,j),v in tariff);assert req<0
  n=0
  for m in Ms:
   b=[1-9*(m>>i&1)for i in range(16)];ip=mv(iv,b);off=[dot(r,b)for r in VI];bnd=(28-dot(b,ip))/63
   dm=lcm(*(x.denominator for x in off));off=[int(x*dm)for x in off]
   for z in product(*[([0,2,-2]if not m else [0,2]if m&S[t]==m else [0,-2]if not(m&S[t])else [0])for t in ts]):
    v=[dm*x-y for x,y in zip(z,off)]
    if dot(v,mv(ri,v))>den*dm*dm*bnd:continue
    n+=1;assert weight([1]+[m>>i&1 for i in range(16)]+list(z))>=0
  cnt.append((n,-req))
 assert len(seen)==(8 if order==6 else 52) and seen==set(cost)
 print('PASS',len(seen),'PSD masks at order',order,';',sum(n for n,g in cnt),'literal outer columns; minimum strict integer gap',min(g for n,g in cnt),'per board',cnt)
