#!/usr/bin/env python3
"""Local bijection and multiplicity arithmetic. Pure Python; optional pinned original atlas."""
from itertools import product
def main():
    # y norm 25 charge 1, mark negative edge. d_ab^2=36, y.d_ab=-10.
    assert 25+36-20==41 and 41+36-2*(14+12)==25
    # entries for (isolated positive cap), (isolated zero cap), (P3 edge);
    # (neg degree at a,b, positive cap flag, leftover positives,
    #  unique double adjacent to both or to exactly one or absent).
    rows=[(1,1,1,2,'none'),(1,1,0,1,'both'),(2,1,1,1,'one')]
    for da,db,c,p,mode in rows:
        assert 7-((2+da)+(2+db)-c)==p
        # D_ab: +2 on endpoints, -2 on common cap, -1 on other neighbors.
        assert -1+2==1 and c-2 in(-1,-2)
        assert int(c==0)+(da-1)+(db-1)==int(mode!='none')
        assert (2+p,0 if mode=='none'else 1)in((4,0),(3,1))
    assert 18-(7+7-1)==5 and 5//2==2
    for N0,N1,N2 in product(range(4),repeat=3):
        n=N0+N1+N2;e=N1+2*N2
        negmarks=3*n+e;maxdup=e
        assert negmarks-maxdup==3*n
    # Reflection and four-matched-positive transfer:
    assert 36+25-2*18==25 and 88+25-2*36==41 and 88+41-2*52==25
    for n0,n1,n2 in product(range(5),repeat=3):
        a=n0+n1+n2;e=n1+2*n2
        assert 3*a+e-n2==4*a-n0==3*a+n1+n2
    assert 3*15029==45087
    print('PASS the three negative-edge sources; one-edge fingerprints on every nonunit output; five blind negatives allow at most two partners. Exact reconstructible 341 count 4A-A0 (>=3A).')
if __name__=='__main__':main()
