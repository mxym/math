"""Check all prior four-pair terminal records against one extra mark slot."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
import lzma
assert __debug__
def digest(b):return sha256(b).hexdigest()
packed=Path('quartets.txt.xz').read_bytes()
assert digest(packed)=='88925e82f987097939b5777f653ed32c2b34834013eb413f9d3a61723e80b1b6'
data=lzma.decompress(packed)
assert digest(data)=='8273159dfe2c1d07001b4009996bf344009f9218c4e6b136fd7ba8fff116c02d'
extra=Path('extra.log').read_bytes()
assert digest(extra)=='ab142a768af0b56c49107625095c8c9b0a6b8a384a007129a7e3be0ccdf85fa3'
assert extra.splitlines()[-1]==b'maxb 8449 charts 134 positive 108 quartets 0 peak 20'
def dist(a,b):return (a^b).bit_count()
seen=set();hist=Counter();deficit=[]
for index,line in enumerate(data.splitlines(),1):
 fields=list(map(int,line.split()))
 chart,mode=fields[:2]
 assert 1<=chart<=18986 and mode in (0,1)
 seen.add(chart)
 X=fields[2:12];Y=fields[12:20]
 need,n=fields[20:22];rows=fields[22:]
 assert len(rows)==len(set(rows))==n
 assert len(set(X[:5]))==len(set(X[5:]))==5
 assert need==25-len(set(X))
 assert all(a.bit_count() in (10,12)for a in X+Y+rows)
 for i,a in enumerate(Y):
  for j,b in enumerate(Y[:i]):
   if i//2==j//2:assert dist(a,b)==20
   else:assert dist(a,b)in (10,12)
  assert all(dist(a,b)in (10,12) for b in X+rows)
 assert need-1>n
 deficit.append((need-1-n,index))
 hist[mode,need,len(rows)]+=1
assert len(seen)==407 and len(deficit)==6800
for key,v in sorted(hist.items()):print(*key,v)
print('records',len(deficit),'charts',len(seen),'minimum new deficit, line',*min(deficit))
print('extra modes: no quartets')
print('VERIFIED')
