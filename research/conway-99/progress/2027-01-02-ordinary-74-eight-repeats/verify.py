"""Rebuild the local conditions and check each integer separating functional."""
from pathlib import Path
from collections import Counter
import json,sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from moment import cases,specification,rows
if not __debug__:
    raise RuntimeError('enable assertions')
data=json.loads((here/'prices.json').read_text())
keys=list(cases())
assert len(data)==len(keys)==len(set(keys))==104
nc=Counter()
gaps=[]
for case,(tag,n,mul,gap) in zip(keys,data):
    assert tuple(tag)==case and n>0
    high,sizes,pairs,b=specification(case)
    assert sum(z*(f.bit_count()+s) for f,s,z in high)==28
    assert all(sum(z for f,s,z in high if f&j)==14-case[0]//2 for j in (1,2))
    assert len(mul)==len(b) and all(type(v) is int for v in mul)
    assert mul[-1]>=0 and sum(a*c for a,c in zip(mul,b))==-gap<0
    sparse=[(j,c)for j,c in enumerate(mul)if c]
    count=0
    for col in rows(case):
        assert len(col)==len(b)
        assert sum(col[j]*c for j,c in sparse)>=0
        count+=1
    assert n==count
    nc[case[0]]+=count;gaps.append(gap)
print('PASS:',len(keys),'cases,',sum(nc.values()),'columns, smallest integer gap',min(gaps),dict(nc))
