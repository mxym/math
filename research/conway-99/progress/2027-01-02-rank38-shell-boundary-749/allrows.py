"""Independently tabulate the exact certificate predicate on every labeled nine-tuple.
Do not read or modify the unsuccessful draft verifier or its predicted stage counts.
Inputs are immutable original prices and the universal exact coefficient table."""
import csv,json,sys,itertools,runpy
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
h=Path(__file__).resolve().parent
args=sys.argv[:]; arc=Path(args[1]).resolve()
nextdir=Path(args[2]);sdir=Path(args[3]);last=Path(args[4])
assert sha256((nextdir/'verify.py').read_bytes()).hexdigest()=='029a9fba736195de2c591b4de4dafaacf4f870391eb5f9af1e3634211cbc5704'
assert sha256((sdir/'shells.json').read_bytes()).hexdigest()=='39639e005d2eb2f3c32475ef7e00944b046ffdfcd70fb21fadb6b71460447a3d'
assert sha256(last.read_bytes()).hexdigest()=='3ffafbbaa9812e2275ad7383d9ddeec6f864c646b2d6d59a4a394bbcef185481'
sys.argv=[str(nextdir/'verify.py'),str(arc),*args[5:]];up=runpy.run_path(sys.argv[0]);sys.argv=args
tbl=json.loads((sdir/'shells.json').read_text());w=json.loads(last.read_text())
a=list(map(F,w['a']));b=F(w['b']);forms=[*up['vs'].values(),up['targets']['H222'],up['targets']['L20']]
up['identity'](b*up['o']-sum((x*y for x,y in zip(a,forms)),0*up['o']),w['W'])
pins='F N U Delta I Q K Z L20'.split()
def rowfield(y):
 v=dict(zip(pins,y));v['one']=1
 return {name:sum((F(c)*v.get(k,0) for k,c in form.items()),F(0))for name,form in tbl.items()}
for f,n in [(0,749),(1,748),(1,749)]:
 c,raw,keep,xs=up['census'](f,n);allrows=[]
 for x in xs:
  bands=up['passbands'](x,True)
  for z,l in itertools.product(*(range(i,j+1)for i,j in (bands['H222'],bands['L20']))):
   y=(*x,z,l);vals=rowfield(y);delta=b-sum(t*u for t,u in zip(a,y))
   bits=(vals['G333'].denominator==1,vals['G339'].denominator==1,vals['G333']>=0,delta>=0)
   allbits=(all(v.denominator==1 for v in vals.values()),all(v>=0 for v in vals.values()),delta>=0)
   assert all(bits[:2])==allbits[0]
   assert all(bits)==all(allbits),('alternative whole-table test',y)
   allrows.append([*y,*map(str,(vals['G333'],vals['G339'],delta)),*map(int,bits)])
 print('BEGIN',f,n,'upstream sizes',c,raw,keep,len(xs),'enumerated',len(allrows),'unique',len({tuple(z[:9])for z in allrows}))
 assert len({tuple(z[:9])for z in allrows})==len(allrows)
 wr=csv.writer(sys.stdout,lineterminator='\n');wr.writerow([*pins,'G333','G339','29-price_slack','int333','int339','nonneg333','nonneg_slack'])
 wr.writerows(allrows)
 for j in range(5):
  print('CUMULATIVE_TESTS',j,sum(all(y[12:12+j])for y in allrows))
 print('END',f,n,'per-row failures recorded; cumulative stages are diagnostics')

