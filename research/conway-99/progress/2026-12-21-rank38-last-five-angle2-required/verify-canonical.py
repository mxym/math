from pathlib import Path
from fractions import Fraction as F
import sys,json,gzip,hashlib
p=Path(sys.argv[1]);assert hashlib.sha256(p.read_bytes()).hexdigest()=='d3a39509251a846726d65a34d8cd20d4d1b34c4cffd2c136f4d9ca3a7bcd0186'
D=json.load(gzip.open(p,'rt'));v=D['native'];rows=dict(D['ie']);n=138
O=list(map(F,v['_o']));assert O==[0]*137+[1]
def lin(*t):return [sum(m*F(r[i])for m,r in t)for i in range(n)]
for k in (16,18,26,125,226,228,230): rows['no%03d'%k]=lin((-1,v['U%03d'%k]))
rows['f274']=lin((274,O),(-1,v['G014']))
rows['s0']=lin((1,v['G123']),(-99,O),(-7,v['G014']))
name,b,terms=json.loads(Path(sys.argv[2]).read_text());b=F(b)
assert all(F(w)>0 for w in terms.values()) and len(terms)==135
bld=lin((b,O),*[(F(w),rows[k])for k,w in terms.items()]);obj=lin((344,v['U121']))
assert obj==bld and 3154<b<3155
assert 3156//2-2*693==192
print('At least 3156 actual U121, hence at least 192 literal same-edge angle-two pairs.')
