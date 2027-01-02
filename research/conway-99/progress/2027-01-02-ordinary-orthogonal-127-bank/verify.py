"""Arithmetic checks for the graph-theoretic injection. No archive or solver."""
from itertools import product
from math import comb
def beta(D):
 q,r=divmod(16*D,99);return 99*comb(q,2)+q*r
def lower(D):
 return 2*D+4*max(0,(beta(D)-D*(D-1)+1)//2)
assert all(3*j%7!=(-9)%7 for j in (0,1,-1,2,-2,16,-16))
assert (23+32-28,27+23-2*(14+2),23+32-2-28)==(27,18,25)
for a,b,c,d in product(range(2),repeat=4):
 if a+b==c+d and a:assert ((a+b+c+d==4) if b else (a+b+c+d==2))
assert beta(23)==510 and beta(22)==462
rows=[lower(d)for d in range(30,51)]
assert rows==[180,194,232,266,296,322,344,362,404,446,484,518,548,574,616,666,712,754,792,826,872]
print('D=30..50:',*rows)
print('PASS rooted-127 arithmetic')

from fractions import Fraction as F
from functools import cache
from pathlib import Path
import sys,hashlib,json,gzip,math
p=Path(__file__).resolve().parent
s=Path(sys.argv[1])if len(sys.argv)>1 else p.parent/'2026-12-21-rank40-42-original-three-station'
def fetch(n,h):
 b=(s/n).read_bytes();assert hashlib.sha256(b).hexdigest()==h;return json.loads(gzip.decompress(b))
x=fetch('rank40.json.gz','2d9612bfbc5f2d9cc944f8d479917bd6e42263d3af8c218fa03588df496c7ea4')
src=fetch('proofs.json.gz','1c4aef0806933be3be63ffe00c39d628f7763e1ba1fabf32919004297ef3523e')['rows']
Q=dict(x['ie']);L=x['native'];n=len(x['basis']);assert n==139
@cache
def fr(z):return F(z)
@cache
def leaf(k):return tuple(map(fr,Q[k]if k in Q else L[k]))
def add(ts):
 c,vs=zip(*ts);return tuple(sum(a*b for a,b in zip(c,v)if b)for v in zip(*vs))
def u(k):return add([(50,leaf('U'+k))])
o=leaf('_o');zero=(0,)*n;assert o==(0,)*(n-1)+(1,)
assert add([(50,leaf("('u', (0, 18))"))])==u('018')
def row(k,side):
 if k.startswith('abs:'):assert side=='e';return u(k[4:])
 if k.startswith('['):
  dom,tag=json.loads(k);assert dom=='unres'and tag[0] in ('color','cone')
  t,co=src[k];assert t==side;return add([(fr(v),leaf('atom'+j))for j,v in co.items()])
 assert side=='i'
 if k in Q:return leaf(k)
 return add({'Fbound':[(4,o),(-1,leaf('G014'))],'Dbound':[(66,o),(-1,u('016'))],'Hof014':[(1,leaf('G222')),(-1,leaf('G014'))]}[k])
for zz,nm in enumerate(['all','230','337']):
 d=json.loads((p/f'f139-ortho{nm}.json').read_text());assert d['obj']=={'016':22,'127':-1}
 b=F(d['bound']);c=F(d['i']['Dbound']);a=-F(d['e'].get('abs:'+nm,'0'))
 assert b==[F(215722,239),F(96428,77),F(56362,47)][zz]and c==[F(11529,239),F(2823,55),F(2281,47)][zz]and a==[0,F(3798628616358879441646895545220329268783,7700271853845139965640637733422042167900),F(4,47)][zz]
 terms=[(22,u('016')),(-1,u('127')),(-b,o)]
 for side in 'ie':
  for k,v in d[side].items():
   v=F(v);assert side=='e'or v>0
   if k.startswith('abs:')and k[4:]not in ('024','125',nm):assert v>=0
   terms.append((-v,row(k,side)))
 assert add(terms)==zero
 vals=[b+c*(66-2*D)+lower(D)-44*D for D in range(30,34)]
 if a:assert [math.ceil(v/a)for v in vals]==([852,584,363,135]if nm=='230'else [4117,2624,1413,155])
 else:
  t=F(d['i']["('u', (0, 18))"])/50
  assert vals[0]>0 and 2*math.ceil(vals[0]/(2*(9-t)))==10
 print('PASS exact 139-column price',nm,b,c,a)
assert min(rows[4:])==296 and min((lower(D)-2*D)//4 for D in range(34,51))==57
print('PASS both six-type supports require D>=34, N127>=296 and at least 57 perpendicular 2K2 pairs')
