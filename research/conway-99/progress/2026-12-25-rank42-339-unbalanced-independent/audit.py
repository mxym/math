"""Replay a physical-domain negative column against each of the 37 old coefficient vectors; does not need a solver."""
import sys,json
from pathlib import Path
from itertools import permutations,combinations,combinations_with_replacement
p=list(combinations(range(6),2));idx={z:i for i,z in enumerate(p)}
G0=[tuple(idx[tuple(sorted((g[i],g[j])))]for i,j in p)for g in permutations(range(6))]
d=json.loads(Path(sys.argv[1]).read_text());e=json.loads(Path(__file__).with_name('negative-columns.json').read_text())
assert len(d)==len(e)==37
for (ix,w,h,m),cert in zip(e,d):
    row=cert['m'];assert len(h)==15 and all(0<=n<=row[i]-(i==w)for i,n in enumerate(h))
    assert [sum(h[j]for j,q in enumerate(p)if a in q)for a in range(6)]==[2 if a in p[w]else 6 for a in range(6)]
    G=[s for s in G0 if all(row[i]==row[j]for i,j in enumerate(s))]
    rep=sorted({min(s[i]for s in G)for i in range(15)})
    RR=[('p',[(i,i)for i in range(15)if min(s[i]for s in G)==r])for r in rep]
    os={tuple(sorted({(s[i],s[j])for s in G}))for i,j in permutations(range(15),2)}
    RR += [('s',o)for o in sorted(os)if o<tuple(sorted((b,a)for a,b in o))]
    os={tuple(sorted({tuple(sorted((s[i],s[j])))for s in G}))for i,j in combinations_with_replacement(range(15),2)}
    RR += [('q',o)for o in sorted(os)]
    assert len(cert['v'])==len(RR)
    x=sum(c*sum(int(i==w)if f=='p'else ((i==w)*h[j]-(j==w)*h[i])if f=='s'else h[i]*h[j]+(i==w)*h[j]for i,j in o)for c,(f,o)in zip(cert['v'],RR))
    assert x==m<0 and w not in rep
print('PASS: one explicitly admissible negative column in a nonrepresentative root for EACH of the 37 old weights. No conclusion about realizability.')
