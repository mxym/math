from fractions import Fraction as F
from pathlib import Path
import gzip,json,hashlib,sys
p=Path(__file__).resolve().parent;up=Path(sys.argv[1])if len(sys.argv)>1 else p.parent/'2026-12-21-rank40-42-original-three-station'
def rd(s,h):
 a=(up/s).read_bytes();assert hashlib.sha256(a).hexdigest()==h;return json.loads(gzip.decompress(a))
a=rd('rank40.json.gz','2d9612bfbc5f2d9cc944f8d479917bd6e42263d3af8c218fa03588df496c7ea4')
cs=rd('proofs.json.gz','1c4aef0806933be3be63ffe00c39d628f7763e1ba1fabf32919004297ef3523e')['rows']
I=dict(a['ie']);ns=a['native'];o=list(map(F,ns['_o']));assert o==[0]*138+[1]
def add(target,k,row):
 assert len(row)==len(target)==139
 for i,x in enumerate(row):target[i]+=k*F(x)
q=json.loads((p/'price.json').read_text());got=[F(0)]*139
assert (len(q['i']),len(q['e']))==(35,6)
for k,x in q['i'].items():
 assert k in I and F(x)>0;add(got,F(x),I[k])
for k,x in q['e'].items():
 group,tag=json.loads(k);side,row=cs[k];assert group=='unres' and tag[0]=='color' and side=='e'
 for j,c in row.items():add(got,F(x)*F(c),I['atom'+j])
target=[F(0)]*139
for s,w in [('016',66),('024',3),('026',1),('121',10),('125',8),('020',-3)]:add(target,50*w,ns['U'+s])
add(target,-26550,o);assert got==target
assert 26550-2*94*66==14142
print('PASS 35 positive original rows + six unrestricted equalities; all 139 coordinates exact.')
print('PASS 3N024+N026+10N121+8N125 >=14142+3N020. Eight-type face excluded including ordinary 016.')
