"""Read the original 221-coordinate marks; do not take a floating-point rank or solve a fitted linear system."""
from fractions import Fraction as F
from itertools import combinations
from math import lcm,prod
from hashlib import sha256
from pathlib import Path
import json,runpy,sys
here=Path(__file__).resolve().parent;args=sys.argv[:];zipf=Path(args[1]).resolve()
hist=Path(args[2])if len(args)>2 else here.parent/'2027-01-02-original137-signed-double-grid'
rows=Path(args[3])if len(args)>3 else here.parent/'2027-01-01-native236-odd-stock/rows.py'
assert sha256((hist/'verify.py').read_bytes()).hexdigest()=='65ae705f211a78fd4106d54c7e6669c582ea6f244631b94815bbc9924d6ccf1f'
sys.argv=[str(hist/'verify.py'),str(zipf),str(rows)];z=runpy.run_path(sys.argv[0]);sys.argv=args
ar,T,E,H,P,I,Q,K,U,D,o=[z[k]for k in ('ar','T','E','H','P','I','Q','K','U','D','o')]
v={'one':o,'F':ar['G014']/2,'N':ar['G018']/2,'U':U,'Delta':D,'I':I,'Q':Q,'K':K,'Z':ar['G222'],'L20':ar['G020']/2,'T':T,'H':H,'E':E,'P':P,'C014':ar['C014']/2}
for k in ['G228','G016','G024','G026','G121','G230']:v[k]=ar[k]/(2 if k[1]=='0'else 1)
tab=json.loads((here/'forms.json').read_text());complete={}
for q in range(5):
 for t in range(11*q,111):
  if not z['possible'](q,t):continue
  ids=[i for i in z['values'](q,t)if z['admissible'](z['orbit']((q,t,i)))]
  iso=(9*t-11*q*q)%7==0
  ff={}
  for sec in ('C','W'):
   if sec=='C'and not iso:continue
   av={i:ar['nonneg'+str((sec,z['orbit']((q,t,i))))]for i in ids if 'nonneg'+str((sec,z['orbit']((q,t,i)))) in ar}
   unknown=set(ids)-av.keys()
   if len(unknown)>2:continue
   for deg in range(len(unknown),3):
    for roots in combinations(sorted(set(ids)|{-5,0,5}),deg):
     if not unknown<=set(roots):continue
     c0=prod(-j for j in roots);c1,c2=[(0,0),(1,0),(-sum(roots),1)][deg]
     nm=99*c0-11*q*c1+t*c2
     if nm:
      ff[sec]=sum((99*prod(i-j for j in roots)*x for i,x in av.items()),0*o)/nm;break
    if sec in ff:break
  if 'W' not in ff or iso and 'C' not in ff:continue
  cf=ff.get('C',0*o);gf=344*ff['W']-343*cf
  nm='%d%02d'%(q,t)
  for k,c in [('G'+nm,gf)]+([('C'+nm,cf)]if iso else []):
   complete[k]=c/(2 if t and q==0 else 1)
assert len(complete)==72 and set(complete)-set(tab)=={'G460','C460'}
for k,cf in tab.items():assert complete[k]==sum((F(b)*v[n]for n,b in cf.items()),0*o),k
neg=ar['nonneg'+str(('C',z['orbit']((4,46,-2))))]*99
assert complete['C446']==Q+neg
pins='one F N U Delta I Q K Z L20 G228 G016 G024 G026 G121 G230 T H E P C014'.split()
def row(k):return tuple(F(tab[k].get(n,0))for n in pins)
w=tuple(int(112*x)for x in row('C446'));assert w==(218830,-1782,-302,1358,63,322,315,70,23,-84,29,-710,2,-6,-45,-3,9289,19117,-987,-322,-9114)
three=[row('G333'),row('G339'),row('C446')];four=three+[tuple((x-int(n=='Q'))/2 for x,n in zip(three[-1],pins))]
d=lcm(*(x.denominator for r in four for x in r));assert d==224
def residue(r):return tuple(int(x*d)%d for x in r)
def close(grp,x):return {tuple((a+j*b)%d for a,b in zip(g,x))for g in grp for j in range(d)}
grp={(0,)*len(pins)}
for i,r in enumerate(four):
 grp=close(grp,residue(r));assert len(grp)==(16,32,224,448)[i]
 if i==2:assert all(residue(row(k))in grp for k in tab)
print('PASS 70 explicit integral counts on all 221 columns; 2 additional quadratures not asserted to lie in the span.')
print('PASS subgroup 16/32/224/448; 112C446 modulo 7:',[(n,x%7)for n,x in zip(pins,w)if x%7])

