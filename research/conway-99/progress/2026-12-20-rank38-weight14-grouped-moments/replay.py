"""Integer-only replay of every displayed contradiction. The pre-existing hypothesis table is digest pinned."""
from pathlib import Path
from collections import Counter
import json,hashlib
from double14_verify import check
b=Path('double14-accepted.tsv').read_bytes()
assert hashlib.sha256(b).hexdigest()=='8d9e1e75abc10e133b68b94ebfca6471913f7fa19f0d18e4d081d3ca67736eca'
X=[list(map(int,l.split())) for l in b.splitlines()]
C=[c for j in range(4) for c in json.loads(Path(f'certificates-{j}.json').read_text())]
assert len(set(c['i'] for c in C))==len(C)
n=Counter();tot=Counter()
for t in X:tot[sum(x.bit_count()for x in t[7:14])//2]+=1
for c in C:
 e=sum(x.bit_count()for x in X[c['i']][7:14])//2
 d=check(X,c);n[e]+=1;print(c['i'],e,d)
for e in range(4):print(e,tot[e],n[e],tot[e]-n[e])
print('excluded',sum(n.values()),'remaining',len(X)-len(C))
