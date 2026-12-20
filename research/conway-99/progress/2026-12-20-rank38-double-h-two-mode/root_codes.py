"""Lossless short root hints for the canonical integer-price fallback rows."""
from pathlib import Path
from sys import argv
import hashlib
alphabet='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
header='# canonical_id RREF_plane signed_U signed_V empty_wing_root\n'
P=[tuple(map(int,l.split()))for l in Path('prices.txt').read_text().splitlines()]
O=[tuple(map(int,l.split()[1:]))for l in Path('orbits.txt').read_text().splitlines()if l.startswith('rep ')]
assert len(P)==len(O)==76829 and all(r[0]==i and r[1:4]==O[i]for i,r in enumerate(P))
J=[r[0]for r in P if r[-1]==0];assert len(J)==17187
mode=argv[1]
if mode=='pack':
 D=[tuple(map(int,l.split()))for l in Path('link-certificates.tsv').read_text().splitlines()if l and not l.startswith('#')]
 assert [r[0]for r in D]==J and all(tuple(r[1:4])==O[r[0]]and 0<=r[-1]<36 for r in D)
 z=''.join(alphabet[r[-1]]for r in D);Path('link-roots.txt').write_text('\n'.join(z[i:i+90]for i in range(0,len(z),90))+'\n')
elif mode=='unpack':
 z=''.join(Path('link-roots.txt').read_text().split());assert len(z)==len(J)
 rows=[(i,*O[i],alphabet.index(c))for i,c in zip(J,z)]
 out=header+''.join('%d %d %d %d %d\n'%v for v in rows)
 t=Path('link-certificates.tsv')
 if t.exists():assert t.read_text()==out
 else:t.write_text(out)
else:raise ValueError(mode)
for p in ('link-roots.txt','link-certificates.tsv'):
 b=Path(p).read_bytes();print(p,len(b),hashlib.sha256(b).hexdigest())
