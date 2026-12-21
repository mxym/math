"""Check all signed coefficients in both filed identities."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json,sys
P=Path(__file__).resolve().parent
expected={'angle':(1518,267,36,682),'mixed':(3696,256,18,279)}
for i,k in enumerate(expected,1):
    p=Path(sys.argv[i]) if len(sys.argv)>i else P/(k+'.json')
    C=json.loads(p.read_text())
    X=json.loads((P/(k+'.json')).read_text())
    assert C==X
    R,r,n,d=expected[k]
    assert (C['rows'],C['rank'],len(C['terms']),len(C['v']))==(R,r,n,d)
    T=[Q()]*d; indices=set()
    for i,w,row in C['terms']:
        assert i not in indices and 0<=i<R and len(row)==d and Q(w)
        indices.add(i)
        for j,x in enumerate(row):T[j]+=Q(x)*Q(w)
    assert T==list(map(Q,C['v']))
    assert [int(x)for x in T if x]==[1,1,1,-1,-1,-1,-1,1]
    print('PASS',k,R,r,n,d)
assert sum(sum((-1 if 3<=i<=6 else 1)*v[i] for i in range(8))==0
           for v in product((0,1),repeat=8))==70
