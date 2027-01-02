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
J=T+E-P;Uorig=ar['C028']/2-6*T+E
K=d['K'];fixed=dict(fixT=T,fixE=E,noH=H,fixF=Fano-o,fixU=Uorig-322*o,fixQ=Q,fixI=I-52*o,fixDe=D-156*o,fixK=K-238*o,fixN=U-733*o)
for c in ('016','026','121','230'):fixed['missingU'+c]=ar['U'+c]
ends=[]
for filename,sg,count in [('lower.json',1,28),('upper.json',-1,26)]:
 ob=json.loads((here/filename).read_text());rhs=F(ob['opt']);assert len(ob['weights'])==count
 z=sg*ar['G020']-rhs*o;seen=set()
 for t,k,m in ob['weights']:
  assert (t,k)not in seen and t in ('i','e');seen.add((t,k))
  m=F(m);assert m and(t=='e'or m>0)
  a=fixed[k] if t=='e'and k in fixed else row(t,k)
  z-=m*a
 assert not any(z),(filename,[i for i,x in enumerate(z)if x])
 ends.append(sg*rhs)
print('Full 221, 28+26 signed rows, physical G020 interval',ends)
assert ends==[F(112735133,10075),F(44759,4)] and 11189<ends[0]<=ends[1]<11190
print('PASS: no integer at F1/N733')
