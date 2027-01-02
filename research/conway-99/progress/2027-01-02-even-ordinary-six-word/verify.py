from itertools import combinations,product
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib,base64,lzma,json,subprocess,sys
P=Path(__file__).resolve().parent
E=list(combinations(range(6),2));E0={e:i for i,e in enumerate(E)}
I=[sum(1<<E0[e]for e in combinations(c,2))for c in combinations(range(6),4)]
def spectrum(idx,sg):
 return {sum(s*(-1 if ((z>>a)^(z>>b))&1 else 1)for s,(a,b)in zip(sg,(E[i]for i in idx)))for z in range(32)}
counts=[]
for e in (0,2,4):
 n=0
 for i in combinations(range(15),e):
  m=sum(1<<j for j in i)
  if any(not(m&z)for z in I):continue
  n+=1
  assert all(0 in spectrum(i,s)for s in product((-1,1),repeat=e))
 counts.append(n)
assert counts==[0,0,240]
types=Counter();good=Counter()
for i in combinations(range(15),6):
 d=[0]*6;N=[set()for _ in range(6)]
 for a,b in (E[j]for j in i):d[a]+=1;d[b]+=1;N[a].add(b);N[b].add(a)
 if d!=[2]*6:continue
 T=[];remain=set(range(6))
 while remain:
  L={min(remain)};old=set()
  while old!=L:old=L.copy();L.update(y for x in old for y in N[x])
  remain-=L;T.append(L)
 shape=tuple(sorted(map(len,T)));types[shape]+=1
 for s in product((-1,1),repeat=6):
  z=spectrum(i,s)
  if 0 in z or -6 in z:continue
  assert shape==(3,3)
  for L in T:
   v=1
   for j,t in zip(i,s):
    a,b=E[j]
    if a in L and b in L:v*=t
   assert v==1
  good[shape]+=1
assert types=={(6,):60,(3,3):10}and good=={(3,3):160}
print('SIGNED',counts,dict(types),dict(good),flush=True)
manifest=json.loads((P/'proof-manifest.json').read_text());parts=sorted(P.glob('proof-*.b64'));assert len(parts)==manifest['shards']
proof=lzma.decompress(base64.b64decode(''.join(x.read_text().strip()for x in parts),validate=True));assert len(proof)==manifest['proof_bytes']and hashlib.sha256(proof).hexdigest()==manifest['proof_sha256']
with TemporaryDirectory()as td:
 t=Path(td);r=subprocess.check_output([sys.executable,'-IB',str(P/'cnf.py'),'1','0'],cwd=t)
 assert r.decode().strip()=='CNF 396 15144 85524';cnf=t/'sixword-compact-1-0.cnf'
 assert hashlib.sha256(cnf.read_bytes()).hexdigest()==manifest['cnf_sha256']
 exe=t/'rupcheck';subprocess.run(['g++','-O3','-std=c++17',str(P/'rupcheck.cpp'),'-o',str(exe)],check=True)
 out=subprocess.check_output([exe,cnf],input=proof)
 assert out.decode().strip()=='RUP verified 15144 85524 14754 30699'
 print(out.decode().strip())
print('PASS')
