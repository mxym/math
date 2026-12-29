"""Cold exact rational verification. Requires SymPy; no optimizer or saved basis."""
from pathlib import Path
import sys,runpy,json,tarfile,gzip
from fractions import Fraction as Q
from math import ceil
import sympy as sm
from itertools import product
p=Path(__file__).resolve().parent
if len(sys.argv)==7:
 source=Path(sys.argv.pop());sta=Path(sys.argv[4])
else:
 assert len(sys.argv)==1
 source=p.parent/'2026-12-29-second-main-unique-four-family'/'verify.py';sta=p.parent/'2026-12-21-rank38-six-type-convex'/'replay.tar.gz'
old=runpy.run_path(str(source))
r,k,ar,o,idx,canonical,target=[old[n] for n in ('r','k','ar','o','idx','canonical','target')]
k.update({'absence'+l:target[l] for l in set(old['ls'])-set('abw')})
k['zero127']=target['uall']+ar['G127']
r['FanoAtMostOne']=o-old['Fa'];r['positiveJ']=ar['C222']-o
with tarfile.open(sta,'r:gz')as f:V=json.loads(gzip.decompress(f.extractfile('./shells.json.gz').read()))['V']
for nm in ('hoffparts.py','hoff60.py','harmonic.py'):
 exec(compile((p/nm).read_text(),str(p/nm),'exec'))
assert len(V)==60 and nc==166 and len(rels)==234
rm,piv=sm.Matrix(rels).to_DM().rref();rm=rm.to_Matrix();free=[j for j in range(nc)if j not in piv];assert len(free)==55
# Substitution matrix from the exact kernel of 234 raw height identities.
S=sm.Matrix([[int(i==j)for j in free]if i in free else [-rm[piv.index(i),j]for j in free]for i in range(nc)])
def pop(q,t,h,sec):
 return sum((w*S[i,:]for i,w in ax(q,t,h,sec)),sm.zeros(1,len(free)))
def orig(v):return sm.Matrix([list(v)]).row_join(sm.zeros(1,len(free)))
def loc(v):return sm.zeros(1,221).row_join(v)
# These rows identify each raw shell with the already-published 221 coordinates.
base=[]
for (q,t),slots in V:
 for sec in ('G','C'):
  if sec=='C' and not iso(q,t):continue
  tab=0*o
  for i,j in product(slots,repeat=2):
   key=tuple(canonical(q,t,{(0,1)},(i,j)))
   for nm,w in ([('W',344),('C',-343)]if sec=='G'else [('C',1)]):
    if (1,nm,key)in idx:tab+=w*r['atom'+str(idx[1,nm,key])]
  if f'{sec}{q}{t:02}'in ar:assert tab==ar[f'{sec}{q}{t:02}']
  row=sum((pop(q,t,h,sec)for h in by[q,t]),sm.zeros(1,len(free)))
  base.append(loc(row)-orig(tab))
for q,t,h in ((2,22,22),(0,0,0)):
 for sec in ('C','G'):base.append(loc(pop(q,t,h,sec))-orig(o))
marks=[(1,23,4,77),(1,23,-3,22),(2,36,8,385),(2,36,1,308),(3,39,12,77),(3,39,5,154),(3,53,12,3234),(3,53,5,4620),(3,53,-2,462),(0,42,0,5544),(0,42,7,1386),(0,42,-7,1386)]
def original_row(tab,m):
 if m in tab:return tab[m]
 # The first chart uses tuple keys, the serialized price manifest uses str.
 import ast
 return tab[ast.literal_eval(m)]
def price(ty,n):
 if ty=='c':assert n=='one';return orig(o)
 if ty=='e':return orig(original_row(k,n))
 assert ty=='i'
 if n.startswith('anchorColl/'):return loc(S[int(n.split('/')[1]),:])
 if n.startswith('anchorMark/'):
  q,t,h,num=marks[int(n.split('/')[1])];return loc(pop(q,t,h,'C'))-num*orig(o)
 return orig(original_row(r,n))
residual=[]
for q,t,h,den,low,cnt in ((0,26,0,2,40343,187),(2,30,1,1,3490,186)):
 rows=json.loads((p/f'hoff-price-full-{q}-{t}-{h}.json').read_text());seen=set();diff=loc(pop(q,t,h,'G'))/den
 const=0
 for ty,n,v in rows:
  w=Q(v);assert (ty,n)not in seen and w and(ty!='i'or w>0);seen.add((ty,n));diff-=w*price(ty,n)
  if ty=='c':const+=w
 assert len(seen)==cnt and ceil(const)==low
 residual.append(diff);print('raw target',q,t,h,'lower',low,'terms',len(seen))
# Each of the two remaining differences must be zero on the exact identified
# 221+55 coordinates. This independent test does not require the pivots used
# to discover the price or absence of any redundant equality.
B=sm.Matrix.vstack(*base);rk=B.to_DM().rank()
assert sm.Matrix.vstack(B,*residual).to_DM().rank()==rk
print('PASS: 234 identities rank 111,',len(base),'joins rank',rk,'; 187+186 terms, for each fixed native Hoffman anchor.')
