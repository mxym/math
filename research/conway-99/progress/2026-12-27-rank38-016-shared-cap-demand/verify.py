#!/usr/bin/env python3
"""Zhang, Yongxian. Two cap-sharing prices and original-coordinate E=0 certificate."""
import json,base64,gzip
from fractions import Fraction as F
from itertools import product
from math import comb
def geom():
    q=[(a,b,s,comb(a,2)+comb(b,2)+s*(a+b)+comb(s,2))for s in range(6)for a in range(6-s)for b in range(6-s)]
    facets=[(0,0,0,1),(1,2,-2,2),(2,3,-4,2),(5,8,-12,4),
       (2,3,-6,1),(8,12,-30,3),(15,22,-60,5),(4,6,-20,1)]
    for A,B,C,T in facets:
        assert min(T*H-A*(a+b)-B*s-C for a,b,s,H in q)==0
    tested=0
    for v in product(range(3),repeat=4):
        a,b,c,d=v;t=a+d-b-c;k=b+c
        if t not in (0,1,2,4):continue
        if t==0 and max(v)>1:continue
        if t in (1,4) and k:continue
        # Each sign cell of size two needs a shared opposite cell containing a tip of the path.
        h=sum(x==2 and y>=1 for x,y in [(a,d),(d,a),(b,c),(c,b)])
        assert h<=(2 if t==4 else k if t==2 else 0)
        tested+=1
    masks=(53,77,83,106,154,166,169,212)
    tr=tuple(sum(1<<i for i,m in enumerate(masks) if m>>j&1)for j in range(8))
    common=[(u&v).bit_count() for sh in (masks,tr)for i,u in enumerate(sh)for v in sh[:i]]
    assert common.count(1)==16 and common.count(2)==40
    print('PASS',len(q),'nonedge capacity triples, eight integer supporting planes,',tested,
      'acute overlap templates, and both shore incidence banks')
def check(R,K,so,eq,N,D,o,ar,E,J,L,C,U,g,I,Q):
    geom()
    rec=json.loads(gzip.decompress(base64.b64decode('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')))
    r=R.copy();k=K.copy()
    r.update(N3=3*o-N,L8=8*o-L-2*N)
    k['Ezero']=E
    # Plane six: 3(a+b)+(22/5)s-12, summed over 4158 nonedges.
    low=224*D-49896*o
    r['tangent6']=ar['G024']+2772*o-2*g+2*U-low
    good=so-{'fourFields','physicalW'}
    signed=eq-{'Dfield','Nfield','LF','Edata','saturated'}
    req={'N3':F(45,19768),'L8':F(66,353),'tangent6':F(13,2824)}
    total=0*o
    for tag,table,allowed in [('i',r,good|set(req)),('e',k,signed|{'Ezero'})]:
        assert len(dict(rec[tag]))==len(rec[tag])
        for label,c in rec[tag]:
            a=F(c);assert label in allowed and (tag=='e' or a>0)
            if label in req:assert req.pop(label)==a
            total+=a*table[label]
    assert not req and len(total)==221 and (len(rec['i']),len(rec['e']))==(38,54)
    assert -D-total==F(rec['v'])*o==-F(8071313,19768)*o
    assert 408<F(8071313,19768)<409
    print('PASS 38 positive/54 signed original-coordinate rows; D<=408')
if __name__=='__main__':geom()
