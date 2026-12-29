# Exact counts on the remaining four-family face.
from fractions import Fraction as F
from math import ceil
from pathlib import Path
import sys,runpy,json
p=Path(__file__).resolve().parent
if len(sys.argv)==7:
 q=Path(sys.argv.pop());assert q.is_file()
else:
 assert len(sys.argv)==1;q=p.parent/'2026-12-29-second-main-unique-four-family'/'verify.py'
a=runpy.run_path(str(q))
r,k,ls,act,B,o,Fa,L,ar,A125,T=[a[z]for z in 'r k ls act B o Fa L ar A125 T'.split()]
target=a['target'];allow='abw';missing=set(ls)-set(allow)
for l in missing:k['zero/'+l]=target[l]
k['zero127']=target['uall']+ar['G127']
r['F≤1']=o-Fa
for l in ls:r['true/'+l]=B if l=='b'else act[l]
expected={'-A': (-19933, 141), '-B': (-31115, 168), '-H': (-879, 170), '-J': (-11, 148), '-T': (-67678, 158), '-V': (-52328, 150), 'A': (18025, 158), 'B': (25057, 159), 'H': (414, 131), 'J': (1, 149), 'T': (63280, 170), 'V': (45240, 145)}
seen=set();terms=0
for f in sorted(p.glob('window-abw_*.json')):
 z=json.loads(f.read_text());n=z['goal'];assert z['allow']==allow and n not in seen;seen.add(n)
 sign=-1 if n.startswith('-')else 1;obj=sign*{'J':ar['C222'],'H':ar['G222'],'A':A125,'T':T,'B':B,'V':ar['G230']}[n.lstrip('-')]
 fl=F(z['floor']);v=fl*o;ii=set()
 for ty,h,g in z['rows']:
  w=F(g);assert w and (ty,h)not in ii;ii.add((ty,h))
  if ty=='i':assert w>0;v+=w*r[h]
  else:assert ty=='e';v+=w*k[h]
 assert len(o)==221 and v==obj and ceil(fl)==expected[n][0]and len(ii)==expected[n][1]
 terms+=len(ii);print(n,sign*ceil(fl),'terms',len(ii))
assert seen==set(expected)and len(seen)==12
print('PASS 12 exact prices;',terms,'multipliers; a native Hoffman 22-set exists.')
