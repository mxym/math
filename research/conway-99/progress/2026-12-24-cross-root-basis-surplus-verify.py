"""Exact 138-coordinate rank-38 long-root capacity. Directory argument contains atlas.json.gz."""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import gzip, hashlib, json, sys
assert __debug__
raw=gzip.decompress((Path(sys.argv[1])/'atlas.json.gz').read_bytes())
assert hashlib.sha256(raw).hexdigest()=='a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459'
a=json.loads(raw); rows=dict(a['ie']); nt=a['native']; assert len(rows)==len(a['ie'])
def lin(ws):
    return tuple(sum(F(q)*r[i] for q,r in ws) for i in range(138))
@lru_cache(None)
def v(k):
    if k=='cap': return lin([(2772,v('_o')),(-1,v('G121'))])
    if k=='hf': return lin([(1,v('G222')),(-1,v('G014'))])
    return tuple(map(F, (rows if k in rows else nt)[k]))
P=[["compat(-1, 23, -1)","78866073/41"],["compat(-1, 23, 0)","4074939/41"],["nonneg('W', (-2, 28, -1))","6039264"],["nonneg('C', (-4, 46, 0))","38115/4"],["nonneg('C', (-2, 36, -1))","13860"],["atom29","667990589/160"],["atom1005","36356687136/9895"],["atom1175","210565812996/9895"],["atom1177","275704877448/9895"],["atom1265","108360/13"],["atom1418","108360/13"],["atom1611","17794294056/9895"],["atom2077","11195373/10"],["atom2103","11195373/20"],["atom3650","8694126441/9895"],["atom3699","8532327804/9895"],["mark((3, 39), -1)","15967/96"],["mark((3, 39), 0)","6909/32"],["S","48610"],["cap","1421"],["hf","2998"],["G016","-4576"],["G018","-4944"],["U026","-91504"]]
assert len(P)==24 and all(F(q)>0 for _,q in P[:-3])
assert [(k,F(q))for k,q in P[-3:]]==[('G016',-4576),('G018',-4944),('U026',-91504)]
assert v('_o')==(0,)*137+(1,)
N22=lin([(F(99*344,11),v("nonneg('W', (0, 22, -1))"))])
E24=lin([(693*344,v('atom474'))])
J=lin([(1,N22),(3,v('G024')),(-1,E24)])
assert lin([(303,v('G337')),(-4,J),(-27113376,v('_o'))])==lin([(q,v(k)) for k,q in P])
def ceil4(z):return -(-z//4)
assert [(B,ceil4(26884488-299*B))for B in (89681,89746,89800,89914)]==[(89681,17468),(89746,12609),(89800,8572),(89914,51)]
print('PASS 138 exact coordinates, 21 nonnegative prices, 3 carried mark costs; joint all-rank-38 long-root budget')
