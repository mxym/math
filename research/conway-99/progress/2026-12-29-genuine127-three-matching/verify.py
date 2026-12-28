"""Replay local finite counts and canonical original-221 atlas rows, stdlib."""
from itertools import combinations
from math import comb
from pathlib import Path
import sys, hashlib, gzip, json, tarfile, runpy
own=Path(__file__).resolve().parents[1]
archive=Path(sys.argv[1]) if len(sys.argv)>1 else own/'2026-12-21-rank38-six-type-convex/replay.tar.gz'
source=Path(sys.argv[2]) if len(sys.argv)>2 else own/'2026-12-29-no026-complete337flags/flags.py'
canon=runpy.run_path(str(source))['canonical']
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
with tarfile.open(archive,'r:gz')as f: raw=json.loads(gzip.decompress(f.extractfile('./shells.json.gz').read()))['raw']
ids={(a,b,tuple(v)):i for i,r in enumerate(raw) if isinstance(r,list) for a,b,v in (r,)}
P=[(0,1),(1,2),(0,2)]
def check(ty,q,n,marks,edges,w):
 v=tuple(canon(q,n,set(edges),marks))
 assert ids[ty,'W',v]==w and (ty,'C',v) not in ids
for ty,q,n,marks,edges,w in [(1,1,27,(1,1),P[:1],774),('T3',2,26,(1,-1,-1),P,3808),('T2',2,26,(1,0,1),P[:2],2633),('T2',1,27,(1,1,1),P[:2],2633)]:check(ty,q,n,marks,edges,w)
# Direct all labelled extremal graph supports, not an isomorphism sample.
j=0
for E in combinations(combinations(range(8),2),3):
 d=[sum(x in e for e in E)for x in range(8)]
 if d.count(0)>2:continue
 assert sorted(d)==[0,0,1,1,1,1,1,1];j+=1
assert j==comb(8,2)*15==420
# Every possible choice of the six zero slots amongst 14 fixed matched neighbors.
for Z in combinations(range(14),6):
 a=set(Z);pairs=[(i,i+1) for i in range(0,14,2)]
 u=sum(x in a and y in a for x,y in pairs)
 t=sum(x not in a and y not in a for x,y in pairs)
 assert t==u+1
assert [4*27+(21*8+2*8**2-14*e)-4*(7*8+2*8)+99+2*(22-88) for e in range(5)]==[83,69,55,41,27]
print('PASS 3276 extremal edge sets, 420 three-matchings; 3003 marked pivot layouts; four canonical original rows: 774,3808,2633,2633')
