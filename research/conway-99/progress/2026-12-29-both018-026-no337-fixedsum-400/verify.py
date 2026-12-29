"""Verify the eight independent original-221 certificates and the disjoint shelf count."""
import runpy
from pathlib import Path
p=Path(__file__).resolve().parent
# Execute the unchanged definitions of the previously published, audited upper-envelope proof using runpy instead of importing from cwd.
import sys
if len(sys.argv)==6:
 source=Path(sys.argv.pop());helper=Path(sys.argv.pop())
else:
 assert len(sys.argv)==1
 source=p.parent/'2026-12-29-both018-026-no337-third-shelf-corrected'
 helper=p.parent/'2026-12-29-both018-026-no337-upper-envelope'/'verify.py'
assert helper.is_file()
uu=runpy.run_path(str(helper))
from fractions import Fraction as F
from math import ceil,comb
import json
r,k,N,T,G,o,tranche,axes2=[uu[key]for key in 'r k N T G o tranche axes2'.split()]
rates={};count=0
for ff in sorted(source.glob('price-*.json')):
 z=json.loads(ff.read_text());c,cg=map(int,ff.stem.removeprefix('price-').split('_'));assert cg==1 and (c,cg)==(z['B'],z['T'])
 val=F(z['value']);ans=val*o;seen=set()
 for ty,ky,w in z['rows']:
  w=F(w);assert w and (ty,ky)not in seen;seen.add((ty,ky))
  if ty=='i':assert w>0;ans+=w*r[ky]
  else:assert ty=='e';ans+=w*k[ky]
 assert ans==G+c*N;rates[c]=ceil(val);count+=len(seen)
assert rates=={0:43280,165:542694,180:556886,192:567907,210:584438,225:596154,240:604229,270:615196}
print('original-221 G+cN prices',sorted(rates.items()),'terms',count)

assert count==856 and len(rates)==8
allrates=[(a,0,b) for a,b in rates.items()]
jcount=0
for ff in sorted(source.glob('joined-*.json')):
 z=json.loads(ff.read_text());n,t=map(int,ff.stem.removeprefix('joined-').split('_'))
 assert (n,t)==(z['B'],z['T'])
 val=F(z['value']);ans=val*o;seen=set()
 for ty,ky,w in z['rows']:
  w=F(w);assert w and (ty,ky)not in seen;seen.add((ty,ky))
  if ty=='i':assert w>0;ans+=w*r[ky]
  else:assert ty=='e';ans+=w*k[ky]
 assert ans==G+n*N+t*T
 allrates.append((n,t,ceil(val)));jcount+=len(seen)
assert len(allrates)==25
print('joint G+cN+dT ceilings',sorted(allrates),'new terms',jcount)
pp=runpy.run_path(str(source/'physical.py'));weights=pp['weights'];cap=runpy.run_path(str(p/'ledger.py'))['check'](pp['caps'],pp['supportdim'])
from math import lcm
s,delta,den=(uu[q] for q in ('s','delta','den'))
scale=lcm(den,*(cap*e.denominator for e in weights.values()))
coef=[(20*l*(scale//cap),int(x*(scale//cap))) for l,x in weights.items()]
assert all(F(u,scale)==F(20*l,cap) and F(v,scale)==s0/cap for (u,v),(l,s0) in zip(coef,weights.items()))
def gmin(n,t):return max(q-c*n-d*t for c,d,q in allrates)
def targ(n,t):
 gl=gmin(n,t)
 return comb(n,2)*scale+max(0,(s*t*t-delta*t)*(scale//den))+max([0]+[u*gl+v for u,v in coef])
def calc(n):
 lo,hi=tranche(n)
 if lo>hi:return (10**20,n,lo,0)
 a,b=lo,hi
 while a<b:
  j=(a+b)//2
  if targ(n,j)<=targ(n,j+1):b=j
  else:a=j+1
 v=targ(n,a)
 assert (a==lo or v<=targ(n,a-1)) and (a==hi or v<=targ(n,a+1))
 return -(-v//scale),n,a,gmin(n,a)
ans=min(calc(n) for n in range(225,7217))
print('corrected joint minimum',ans)
assert ans==(1010321,916,57662,426688)
