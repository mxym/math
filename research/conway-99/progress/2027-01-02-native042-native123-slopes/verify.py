"""Verify an affine price on all 221 coordinates with T,E,F,H left symbolic."""
import json,sys,runpy
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
from math import ceil
here=Path(__file__).resolve().parent
ref=Path(sys.argv[2])if len(sys.argv)>2 else here.parent/'2027-01-02-native042-one-sided'
hist=Path(sys.argv[3])if len(sys.argv)>3 else here.parent/'2027-01-02-original137-signed-double-grid'
arc=Path(sys.argv[1]).resolve()
assert sha256((ref/'verify.py').read_bytes()).hexdigest()=='77cc3e47adc415c605486295ba713930f7420408cafaa921db890374ffe8f546'
old=list(sys.argv);sys.argv=[str(ref/'verify.py'),str(arc),str(hist)];d=runpy.run_path(sys.argv[0]);sys.argv=old
N,fa,o,T,E,H=[d[k]for k in ('N','Fano','o','T','E','H')]
inc=dict(d['inc']);inc['e042']-=34*T+F(2,3)*E+924*H
eq=dict(d['fix'])
# Store an exact nonnegative slacked identity; T>=1 was a discovery aid only.
pr=json.loads((here/'price.json').read_text())
w={k:F(x)for t,k,x in pr['weights']};q=w['e042']
base=F(pr['opt'])-w['atleastT'];assert q==F(49,20598) and base==F(130482065,175083)
assert (w['fixF'],w['atleastT'],w['unused'])==(F(-109459,58361),F(5036069,525249),F(8261449,2100996))
rhs=base*o+w['fixF']*(fa-o)+w['atleastT']*T+w['unused']*(T-E)+924*q*H
z=N-rhs;seen=set()
for ty,k,v in pr['weights']:
 m=F(v);assert ty in ('i','e')and (ty,k)not in seen and m and(ty=='e'or m>0);seen.add((ty,k))
 if k in ('fixF','atleastT','unused'):continue
 rows=inc if ty=='i'else eq
 z-=m*(rows[k] if k in rows else d['row'](ty,k))
assert len(seen)==80 and not any(z)
def affine(f,t,e,hh=0):
 return base+w['fixF']*(f-1)+w['atleastT']*t+w['unused']*(t-e)+924*q*hh
one=[ceil(affine(f,1,0))for f in range(9)];two=[ceil(affine(f,2,2))for f in range(9)]
assert one==[761,759,757,756,754,752,750,748,746] and two==[767,765,763,761,759,757,756,754,752]
print('PASS 80 terms, 77 retained; T>=1:',one,'T>=2:',two)

