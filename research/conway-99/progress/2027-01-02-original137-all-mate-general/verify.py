"""Check the local integer accounting and all 221 affine coefficients of the window."""
from pathlib import Path
from fractions import Fraction as F
from math import ceil
from itertools import product,combinations
from hashlib import sha256
import gzip,zipfile,json,sys,runpy
here=Path(__file__).resolve().parent
arc=Path(sys.argv[1]).resolve()
hist=Path(sys.argv[2]) if len(sys.argv)>2 else here.parent/'2027-01-02-original137-signed-double-grid'
hp=hist/'verify.py'
assert sha256(hp.read_bytes()).hexdigest()=='65ae705f211a78fd4106d54c7e6669c582ea6f244631b94815bbc9924d6ccf1f'
assert sha256((hist/'histogram.py').read_bytes()).hexdigest()=='54ba3709ad218fc2b60eaca5f5e0734dd4399b895182cd39b5f3b0af20952832'
old=list(sys.argv);sys.argv=[str(hp),str(arc)];d=runpy.run_path(str(hp));sys.argv=old
ar,T,E,H,Q,P,I,D,o,atom,vec,base=[d[k] for k in ['ar','T','E','H','Q','P','I','D','o','atom','vec','base']]
def local():
 # Nonregular original-339 positive triples: costs for distinct shifted fields.
 pairs=list(combinations(range(3),2));checked=0
 for miss in range(8):
  j=miss.bit_count()
  required={v for i,uv in enumerate(pairs) if miss>>i&1 for v in uv}
  for bad in range(8):
   m=bad.bit_count()
   if m<2 or any(not(bad>>v&1) for v in required):continue
   assert 2*m-j>=3;checked+=1
 losses=[]
 for m in range(7):
  vals=[]
  for b in product(range(2),repeat=6):
   if sum(b)!=m:continue
   n=sum(b[i]*b[(i+1)%6] for i in range(6))
   vals.append(6-m+2*n+3*(m==3 and not n))
  losses.append(min(vals))
 assert losses==[6,5,4,5,6,9,12]
 # S with a positive edge: four selected matching images have total extra edges <=2.
 assert min(sum(x==1 for x in a)for a in product(range(1,4),repeat=4) if sum(a)<=6)==2
 print('nonregular roles',checked,'regular costs',losses)
local()
U=ar['G018']/2;Fano=ar['G014']/2
with zipfile.ZipFile(arc)as z:
 data=gzip.decompress(z.read('unres.json.gz'));assert sha256(data).hexdigest()=='cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7';un=json.loads(data)
def row(tag,k):
 if tag=='i' and k in base and k.startswith(('atom','nonneg(', "('comp'")):return vec(base[k])
 if k.startswith("['color'"):
  matches=[]
  for z in un:
   for lab,m,_ in z[tag]:
    if str(lab)==k:matches.append(sum((F(a)*atom(int(j))for j,a in m.items()),0*o))
  assert matches and all(x==matches[0]for x in matches)
  return matches[0]
 assert False,(tag,k)
W=9*T-5*E
special={('i','fullDe'):D-W-3*(I+Q-P)-12*T+8*E,('i','PairedRaw'):Q-P}
for c in ('016','026','121','230'):special['e','missingU'+c]=ar['U'+c]
obj=2074*U-1518721*o-5365*(o-Fano)-28730*T+8281*E-637*P-112838*H
p=json.loads((here/'price.json').read_text());seen=set()
for tag,k,wt in p:
 assert tag in ('e','i') and (tag,k)not in seen;seen.add((tag,k))
 w=F(wt);assert w and(tag=='e'or w>0)
 a=special[tag,k] if (tag,k)in special else row(tag,k)
 obj-=w*a
assert len(seen)==36 and not any(obj)
# A single price, including H; E is even, 0<=E<=T. Thus T>=2 costs
# at least 2*(28730-8281), more than 28730 at T=1,E=0.
assert 2*(28730-8281)>28730
want=[ceil(F(1518721+5365*(1-i)+28730,2074))for i in range(9)]
assert want==[749,747,744,741,739,736,734,731,729]
no=[736,733,731,729,726,723,720,718,715]
hoff=[ceil(F(1518721+5365*(1-i)+112838,2074))for i in range(9)]
assert all(min(x,y)>=z for x,y,z in zip(want,hoff,no))
print('exact 221 residual zero;',len(seen),'rows; T-positive',want,'H-positive',hoff,'unrestricted',no)

