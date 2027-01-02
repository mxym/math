"""Universal exact reconstruction of the native / full shells and boundary specialization."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from math import lcm
import json,sys,runpy
here=Path(__file__).resolve().parent;args=sys.argv[:];zipfile=Path(args[1]).resolve()
hist=Path(args[2])if len(args)>2 else here.parent/'2027-01-02-original137-signed-double-grid'
assert sha256((hist/'verify.py').read_bytes()).hexdigest()=='65ae705f211a78fd4106d54c7e6669c582ea6f244631b94815bbc9924d6ccf1f'
sys.argv=[str(hist/'verify.py'),str(zipfile)];z=runpy.run_path(sys.argv[0]);sys.argv=args
ar,T,E,H,P,I,Q,K,U,D,o=[z[k]for k in ('ar','T','E','H','P','I','Q','K','U','D','o')]
v={'one':o,'F':ar['G014']/2,'N':ar['G018']/2,'U':U,'Delta':D,'I':I,'Q':Q,'K':K,'Z':ar['G222'],'L20':ar['G020']/2,'T':T,'H':H,'E':E,'P':P,'C014':ar['C014']/2}
for k in ['G228','G016','G024','G026','G121','G230']:v[k]=ar[k]/(2 if k[1]=='0'else 1)
table=json.loads((here/'shells.json').read_text());counts={}
for k,form in table.items():
 assert k!= 'G' and k[1:].isdigit()and k[0]in'CG'
 t=ar[k]/(2 if k[1]=='0' and k[1:]!='000' else 1)
 assert t==sum((F(a)*v[n] for n,a in form.items()),0*o),k
 counts[k]=lcm(*(F(a).denominator for a in form.values())) if form else 1
assert set(table)=={k for k in ar if k[0]in'CG'and len(k)==4 and k[1:].isdigit()}
assert max(counts.values())==16 and len(v)==21
print('PASS',len(table),'whole/native shells, denominator counts',[(g,list(counts.values()).count(g))for g in sorted(set(counts.values()))])
# Parity independent of every absence, using existence of integral G339.
mod2={k for k,a in table['G339'].items()if int(2*F(a))%2}
assert mod2=={'Delta','K','Z','E','G121','G230','H','T'}
# C137=Delta+K+28U+129T-27E+154H exactly.
assert mod2^{'Delta','K','T','E'}=={'Z','G121','G230','H'}
print('All rank-38 palettes: native 137 count + graph 222 + graph 121 + graph 230 + native 222 is even.')

# The group below is the group of all coefficient residues, not a group of realized spectra.
pins=('one','F','N','U','Delta','I','Q','K','Z','L20','G228','G016','G024','G026','G121','G230','T','H','E','P','C014')
assert set(v)==set(pins)
def residue(name):
 z=[16*F(table[name].get(t,'0'))for t in pins]
 assert all(t.denominator==1 for t in z)
 return tuple(int(t)%16 for t in z)
u,p=residue('G333'),residue('G339')
assert u==(2,6,14,2,1,14,13,2,9,4,11,6,14,6,13,3,7,3,11,2,10)
assert all(y in(0,8)for y in p)
grp={tuple((a*x+b*y)%16 for x,y in zip(u,p))for a in range(16) for b in range(2)}
assert len(grp)==32 and all(residue(k)in grp for k in table)
assert counts=={k:16//__import__('math').gcd(16,*residue(k))for k in table}
print('All 29 integrality tests reduce to two: G333 (mod16), G339 (parity); coefficient group order 32.')
