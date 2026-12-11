#!/usr/bin/env python3
"""Check the compact exact 738-source terminal index (not a geometric search replay)."""
from pathlib import Path
import hashlib
import sys
import json

def check(A,B):
    assert A['range']==[0,368] and B['range']==[369,737]
    assert A['scope']==B['scope'] and A['scope'].startswith('K8 only')
    rows=A['rows']+B['rows']
    assert [r[0] for r in rows]==list(range(738))
    counts=[0,0,0,0]
    for r in rows:
        i=r[0]
        if i<43:
            assert r==[i,(15 if i<3 else 13)]
            continue
        assert len(r)==14+2
        z,b,e,expected,N,inverse,initial,raw,tail,legal,prec,coarse,k,exit,u9,u8=r
        assert z==k and exit==0 and b==0 and e==expected==N and N<=u9 and legal==0
        assert (i not in (720,721)) or (u9==u8==N==0)
        assert all(type(v) is int and v>=0 for v in r)
        counts=[counts[0]+N,counts[1]+inverse,counts[2]+raw,counts[3]+legal]
    for d in [A,B]:
        assert counts==[d['ownerCount'],d['inverseCandidates'],d['rawCompletions'],d['legal']]
        assert d['concatenationSHA256']=='deaee25fe64f352dc2851b7ae8d99851db010dabbc34a328ae535e663ac9e8e2'
    print('K8 conditional catalogue:', len(rows), 'rows;', counts, '[owners, inverse, raw, legal]')

if __name__=='__main__':
    A,B=(json.loads(Path(x).read_text()) for x in sys.argv[1:3])
    if len(sys.argv)==5:
        assert hashlib.sha256(Path(sys.argv[3]).read_bytes()+Path(sys.argv[4]).read_bytes()).hexdigest()==A['concatenationSHA256']
    check(A,B)
