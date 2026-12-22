"""Verify the exact joint and single parity identities and small binary gates."""
from fractions import Fraction as Q
from pathlib import Path
from itertools import product
import json,sys
P=Path(__file__).resolve().parent
stats={1:(134,673,34,8),8:(156,673,34,8),22:(90,655,28,5)}
for i,s in enumerate(stats,1):
 p=Path(sys.argv[i])if len(sys.argv)>i else P/f'cert-{s}.json'
 X=json.loads(p.read_text()); Y=json.loads((P/f'cert-{s}.json').read_text())
 assert X==Y and X['s']==s
 n,nr,r,t=stats[s]
 assert(len(X['orbits']),X['rows'],X['rank'],len(X['terms']))==(n,nr,r,t)
 T=[Q()]*n;seen=set()
 for j,w,R in X['terms']:
  assert j not in seen and 0<=j<nr and len(R)==n and Q(w)
  seen.add(j)
  for k,v in enumerate(R):T[k]+=Q(w)*v
 assert T==list(map(Q,X['target']))
 entries={tuple(k):int(v)for k,v in zip(X['orbits'],T)if v}
 assert entries==({(-4,44,-16,-16):1} if s==22 else {(-2,32,-8,-8):1,(-4,44,-16,-16):2})
 print('PASS',s,n,nr,r,t)
U=[(1,0),(6,0),(0,1),(0,6)]
D={(x,y)for x,y in product((2,5),repeat=2)}
assert not any(all(any(((a+e*x)%7,(b+e*y)%7)in D for e in (1,-1))
                   for a,b in U)
              for x,y in product(range(7),repeat=2)if (x,y)!=(0,0))
assert 3*16-3>44
