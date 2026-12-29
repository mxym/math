"""Replay only actual unit population prices and the entire 512-pattern cover."""
import runpy,sys,json
from itertools import combinations
from pathlib import Path
from fractions import Fraction as F
from math import ceil
p=Path(__file__).resolve().parent
if len(sys.argv)==5:helper=Path(sys.argv.pop())
else:
 assert len(sys.argv)==1
 helper=p.parent/'2026-12-29-both018-026-no337-upper-envelope'/'verify.py'
m=runpy.run_path(str(helper))
r,k,o,ar,L,N,a=[m[i]for i in 'r k o ar L N a'.split()]
target=dict(a=344*ar['U125'],u=344*ar['U127'],k=L[24],l=L[20],g=ar['G121'],w=ar['G230'])
for i in 'au':r['actual:'+i]=target[i]
r['Ntang5000']=2*sum(a.values())-10000*N+5000*5001*o
clauses=dict(ak=(4442,75),klw=(197,123),gluw=(52,172))
for letters,(lb,rc)in clauses.items():
 z=json.loads((p/(letters+'.json')).read_text());assert z['letters']=='!'+letters
 val=F(z['floor']);acc=val*o;seen=set()
 for t,n,c in z['rows']:
  w=F(c);assert w and (t,n)not in seen;seen.add((t,n))
  if t=='i':assert w>0;acc+=w*r[n]
  else:assert t=='e';acc+=w*k[n]
 assert len(acc)==221 and len(seen)==rc and acc==sum((target[l]for l in letters),0*o)and ceil(val)==lb
 print(letters,lb,rc,'PASS')
all9='acd gkluvw'.replace(' ','');groups=[]
for j in range(10):groups.append([''.join(s)for s in combinations(all9,j)if all(set(s)&set(z)for z in clauses)])
assert [len(z)for z in groups]==[0,0,6,33,77,99,76,35,9,1]
assert set(groups[2])=={'al','aw','gk','kl','ku','kw'} and sum(map(len,groups))==336
print('512 patterns; 176 excluded by these three clauses, 336 unexcluded; exact 4-family residuals:',groups[2])
