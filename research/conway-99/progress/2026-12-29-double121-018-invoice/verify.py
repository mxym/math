#!/usr/bin/env python3
"""Exact branch, receipt, neighbourhood and raw atlas checks. Zhang, Yongxian."""
from fractions import Fraction as F
from itertools import product,combinations
from pathlib import Path
import gzip,hashlib,json,sys,tarfile

def main():
    cases=[]
    for r,s,t in product(range(-1,2),range(-1,2),range(-24,25)):
        if 7*abs(r+s)+12+abs(t)>18:continue
        if (7*(r+s)+12+t)%2:continue
        if r==s==0:
            if 27-abs(t)==21:continue # fifth 121 would be orthogonal to the split companion
            assert 27-abs(t) in (23,25,27)
            cases.append(('off',abs(t)))
        else:
            assert r==-s and abs(r)==1
            if 18-abs(t)<14:continue
            cases.append(('on',abs(t)))
    assert set(cases)==set(product(['on','off'],[0,2,4]))
    for t in (-4,-2,0,2,4):
        # Coordinates in Q'/2, p; p can be reversed for an avoiding split.
        vv=[(epsilon,delta,27+epsilon*delta*t,12*epsilon+delta*t)
            for epsilon,delta in product([-1,1],repeat=2)]
        paid=[v for v in vv if v[2]==27-abs(t)]
        assert len(paid)==(2 if t else 4)
        assert all((dp>0)==(eps>0) for eps,d,k,dp in paid)
        assert len({(e,d) for e,d,_,_ in paid})==len(paid)
    # The root-neighborhood calculation does not need to choose its cycle lengths.
    # Each contact has one selected neighbour of its own and one of the other wing.
    v=[F(1),F(-1),F(0)]+[F(-1,2)]*6+[0]*6+[F(1,2)]*6+[0]*6
    assert v==[F(v) for v in v]
    dot=lambda x,y:sum(a*b for a,b in zip(x,y))
    assert dot(v,v)==5
    assert F(7,6)*(sum(v[15:21])-sum(v[3:9]))==7
    assert 3*(12-7)+6*(4-7)<0
    assert 4*dot(v,v)==20<28 and [a for a in range(-2,3)if a%3==0]==[0]
    assert {s for s in range(-4,5)if 2*(12-7)+2*(s-7)>=0 and 6+s!=9}=={2,4}
    # Eight high zeroes, 11 blinds. High zero sees four support neighbours; on
    # its ten zero neighbours height sum 6. A blind sees 14 zeroes, sum 16.
    assert [(h,k,z) for h in range(11) for k in range(11) for z in range(11)
            if h+k+z==10 and k+2*h==6]==[(0,6,4),(1,4,5),(2,2,6),(3,0,7)]
    assert (8*7-11*2)//2==17
    print('PASS both root modes have exactly three necessary absolute-product bins 0/2/4; inverse signs, 27-site projection, two-split red payment, 17 blind-edge cap')
    p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'2026-12-21-rank38-six-type-convex'/'replay.tar.gz'
    assert hashlib.sha256(p.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
    with tarfile.open(p) as t:rows=json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))['raw']
    for n,w,c in [(23,769,770),(25,772,None),(27,774,None)]:
        k=[1,n,1,1];assert rows[w]==[1,'W',k]
        assert (rows.index([1,'C',k])if [1,'C',k]in rows else None)==c
    print('PASS three original marked ++ edge terms at costs 23/25/27: 769+770, 772, 774; physical factor 693')
if __name__=='__main__':main()
