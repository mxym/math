from fractions import Fraction as Q
import gzip,hashlib,json,sys
from pathlib import Path
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path('atlas.json.gz')
if p.is_dir():p=p/'atlas.json.gz'
data=gzip.open(p,'rb').read();assert hashlib.sha256(data).hexdigest()=='a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459'
d=json.loads(data)['native']
for s in [16,18,20,22,24,26,28,30,32,34,36,38]:
 def slot(v):return list(map(Q,d["nonneg('W', (0, %d, %d))"%(s,v)]))
 w=[Q(99,396-s)*(4*x+6*y)for x,y in zip(slot(0),slot(-1))]
 assert len(w)==138
 if ('W%03d'%s) in d:assert w==list(map(Q,d['W%03d'%s]))
 if s%7 and ('G%03d'%s) in d:assert [344*x for x in w]==list(map(Q,d['G%03d'%s]))
 print('PASS normalized full neutral W',s,'atlas coordinates',len(w))
from itertools import combinations_with_replacement as cr
possible={16,*range(20,74,2)}
for s in [30,32,34,36,38]:
 rows=[(u,v) for u,v in cr(sorted(possible),2) if u+v==72-s]
 print('partner types',s,rows)
 assert rows=={30:[(16,26),(20,22)],32:[(16,24),(20,20)],34:[(16,22)],36:[(16,20)],38:[]}[s]

