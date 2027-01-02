"""Seven signed-price replays and projected planes. No LP package."""
from hashlib import sha256
from pathlib import Path
from fractions import Fraction as F
from math import comb
from functools import lru_cache
import runpy,json,gzip,zipfile,sys,re
here=Path(__file__).resolve().parent
hist=Path(sys.argv[2]) if len(sys.argv)>2 else here.parent/'2027-01-02-original137-signed-double-grid'
hp=hist/'verify.py'
assert sha256(hp.read_bytes()).hexdigest()=='65ae705f211a78fd4106d54c7e6669c582ea6f244631b94815bbc9924d6ccf1f'
assert sha256((hist/'histogram.py').read_bytes()).hexdigest()=='54ba3709ad218fc2b60eaca5f5e0734dd4399b895182cd39b5f3b0af20952832'
sarch=Path(sys.argv[1]).resolve();old=list(sys.argv);sys.argv=[str(hp),str(sarch)];d=runpy.run_path(str(hp));sys.argv=old
ar,T,E,H,Q,P,I,K,U,D,o,B,atom,vec,m2,m3=[d[k] for k in ('ar','T','E','H','Q','P','I','K','U','D','o','B','atom','vec','m2','m3')]
J=T+E-P;M=3*I+J+2*(Q-P);W=9*T-5*E;R0=693*atom(486);V=8316*atom(2837);h=3*(K+M)-R0+4*E
psi=295218*atom(912)-96*T+10*E;rr=R0-26*T+6*E+2*P+4*psi
N=ar['G018']/2;Fano=ar['G014']/2
base=d['base']
with zipfile.ZipFile(sarch)as z:
 data=gzip.decompress(z.read('unres.json.gz'));assert sha256(data).hexdigest()=='cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7';un=json.loads(data)
@lru_cache(None)
def row(t,k):
 if (t,k)==('i','rawedgebase'):return ar['C042']/2-5107*o-560*T+132*E-14*P-27*psi-1155*H-140*U+3*rr
 if t=='i'and k in base and k.startswith(('atom','nonneg(', 'compat(', 'mark((', "('comp'", "('triWminusC'", "('mark2'")):return vec(base[k])
 assert k.startswith("['color'");l=[]
 for z in un:
  for tag,m,_ in z[t]:
   if str(tag)==k:l.append(sum((F(a)*atom(int(j)) for j,a in m.items()),0*o))
 assert l and all(v==l[0]for v in l);return l[0]
from math import ceil
s137=99*d['val'](1)
pair=4158*atom(111)
# First four terms of inclusion and exclusion are exact because there is no fourth positive double.
for p0 in range(4):assert int(p0>0)==p0-comb(p0,2)+comb(p0,3)
# In the T=H=0 specialisation, introduce p>=q and all feasible cross matchings.
table=[]
from itertools import combinations
for p0 in range(4):
 for q in range(p0+1):
  for m in range(q+1):
   edges={(i,j) for i in range(p0)for j in range(q)if i!=j or i>=m}
   if any(sum((i,j)in edges and (ii,j)in edges for j in range(q))>2 for i,ii in combinations(range(p0),2)):continue
   if any(sum((i,j)in edges and (i,jj)in edges for i in range(p0))>2 for j,jj in combinations(range(q),2)):continue
   table.append((p0,q,m))
assert len(table)==17
assert [c for c in table if c[0]==3]==[(3,0,0),(3,1,0),(3,1,1),(3,2,1),(3,2,2),(3,3,2),(3,3,3)]
# The price only needs the first, most conservative, trivalent face of the tariff.
base042=ar['C042']-8316*o-76*T-s137+pair+385*H-I-2*(2866*o-4*I-J)
inc=dict(unused=T-E,iso=2*D-2*h-W,fullDe=D-W-3*(I+Q-P)-12*T+8*E,endpointH=ar['G222']-2*Fano-H,e042=base042)
fix={'void258':atom(258),'void331':atom(331),'eqpsi':psi-8316*atom(3090)}
for a in ['016','026','121','230']:fix['missingU'+a]=ar['U'+a]
pr=json.loads((here/'price.json').read_text());seen=set()
sl=F(-109459,58361);bb=F(130482065,175083)
v=N-bb*o-sl*(Fano-o);removed=0
for ta,n,ss in pr['weights']:
 a=F(ss)
 assert (ta,n)not in seen and ta in ('e','i') and a and(ta=='e'or a>0);seen.add((ta,n))
 if (ta,n)==('e','fixF'):
  assert a==sl;removed+=1;continue
 dd=inc if ta=='i' else fix
 v-=a*(dd[n]if n in dd else row(ta,n))
assert removed==1 and len(seen)==77 and not any(v)
bound=[ceil(bb+sl*(k-1))for k in range(9)]
assert bound==[748,746,744,742,740,738,736,735,733]
print('17 double graphs; 76 signed rows without F fixing; exact original 221 columns; full table',bound)

