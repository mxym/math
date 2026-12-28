"""Label-preserving source exchange, without a graph-isomorphism package."""
from pathlib import Path
from collections import Counter
import hashlib,sys
def mate(b):
 r=(b[0]>>22)&255
 assert r in (53,106)
 flip=int(r==106);it=iter(range(16,30))
 g=tuple(3*flip if i==0 else 3*(1-flip)if i==3 else next(it)for i in range(16))
 p=dict(zip(range(16),g));p.update(dict(zip(g,range(16))))
 assert len(p)==30 and all(p[p[i]]==i for i in range(30))
 return tuple(sum(((b[p[i]]>>p[j])&1)<<j for j in range(30))for i in range(30))
def representatives(rows):
 S=set(rows);R=[]
 for b in sorted(S):
  t=mate(b);assert t in S and mate(t)==b
  if t>=b:R.append(b)
 return R
def text(rows):return ''.join(' '.join(map(str,b))+'\n'for b in sorted(rows)).encode()
if __name__=='__main__':
 s=Path(sys.argv[1]).read_bytes()
 assert hashlib.sha256(s).hexdigest()=='148562838378e48e38ce77d01eb9de54363056b1ec17741071bcb6aaeb5feac3'
 rows=[tuple(map(int,l.split()))for l in s.splitlines()];R=representatives(rows)
 assert len(rows)==348 and len(R)==188 and sum(mate(b)==b for b in R)==28
 z=text(R);print('PASS: 348 = 28 fixed + 160 pairs; 188 representatives, SHA256',hashlib.sha256(z).hexdigest())
 if len(sys.argv)==3:Path(sys.argv[2]).write_bytes(z)

