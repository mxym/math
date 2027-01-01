"""Check physical chart IDs, coverage and four sorts of signed obstruction."""
from ast import literal_eval
from pathlib import Path
import sys,re
from collections import Counter

if not __debug__:
    raise RuntimeError("use normal Python with assertions")

base=Path(__file__).resolve().parent
table=(base/'coverage.tsv').read_text().splitlines()
assert table[-1].startswith('TOTAL\t') and len(table)==36
expected={}
for row in table[1:-1]:
    i,l,r,n,j,k,t,v,p,s=map(int,row.split())
    assert l*r==n and i not in expected and 0<=k<=j<=n
    expected[i]=(l,r,n,j,k,t,v,p,s)
assert sorted(expected)==list(range(34))
totals=tuple(map(sum,zip(*expected.values())))
assert totals==tuple(map(int,table[-1].split()[1:]))==(2329,2330,219873,6921,319,12689,643,350,431)
print('PASS ledger totals',totals)
if len(sys.argv)<2:
    print('Ledger only: provide complete verifier logs to check their coverage.')
    raise SystemExit(0)
names=('no signed Gram','joint','square','ports','rup')
seen=set()
def unpack(s):
    d=literal_eval(s)
    assert type(d)==dict and set(d)<=set(names)
    assert all(type(n)==int and n>=0 for n in d.values())
    return tuple(d.get(k,0) for k in names)
for logfile in sys.argv[1:]:
    hit=Counter()
    for line in Path(logfile).read_text().splitlines():
        if line.startswith('PASS chart '):
            t=re.fullmatch(r'PASS chart (\d+) (\d+) (\d+) physical product (\d+) surviving orbits (\d+) (\{.*\})',line)
            assert t and not hit['ended']
            i,l,r,n,j=map(int,t.groups()[:5])
            assert i not in seen
            seen.add(i)
            counts=unpack(t.group(6))
            assert expected[i]==(l,r,n,j,*counts),i
            hit.update(dict(zip(names,counts)))
            hit.update(dict(charts=1,labels=n,orbits=j))
        elif line.startswith('PASS '):
            t=re.fullmatch(r'PASS (\d+) charts (\d+) labelled pairs (\d+) surviving orbits (\{.*\})',line)
            assert t and not hit['ended'] and hit['charts']>0
            assert tuple(map(int,t.groups()[:3]))==(hit['charts'],hit['labels'],hit['orbits'])
            assert unpack(t.group(4))==tuple(hit[k] for k in names)
            hit['ended']=1
    assert hit['ended']==1
assert seen==set(expected)
print('PASS all 34 rebuilt charts against the ledger')
