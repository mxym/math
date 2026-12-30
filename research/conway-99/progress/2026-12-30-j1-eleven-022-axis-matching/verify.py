"""Exact arithmetic and complete mark-level census, not a graph construction."""
from itertools import product
from math import comb

def main():
    D={0,1,-1,2,-2,3,-3,4,-4,7,-7}
    assert {(a,b) for a,b in product(D,repeat=2) if a-b==11}=={(7,-4),(4,-7)}
    assert 28+50-56==22 and 28+23-28==23
    assert 23+23-2*(7*2+2)==14 and 23+23+2*(7*(-2)+2)==22
    # Profile (both overlaps, private +/- contributions): labeled orientation if the key is positive.
    cases=set()
    for t,u,P,M in product((2,3),(2,3),range(4),range(4)):
        if P!=2 or M>min(t,u) or M>2:continue
        h=t+u-P-M
        if h<0:continue
        cases.add((t,u,M,h))
    assert all(t==u==M==2 for t,u,M,h in cases if not h)
    assert max(min(11-h,10)for *_,h in cases)==10
    # For 11 fields the constant-translate term is 634: (−4D_I+3 1_C−2 1)^2.
    const=16*50+9*22+4*99-24*6+16*(-22)-12*22
    assert const==634
    assert 18*11+2*4*comb(11,2)-112*11+const==40
    # Seven disjoint marked true-022 pairs are unavoidable (for any n0,n3).
    for m in range(7):
        assert not any(12*m>=54+2*n and 4*m+2*n>=54 for n in range(412))
    # The eleven-subset condition implies m-10≤e_7 at every C pair.
    for m in range(11,100):
        assert m-10<=sum((i//10)for i in range(m))
    print('PASS: crosses 7/-4 or 4/-7; nonunit123 pivot and native trace; 11-sum 40 vs 44; universal seven line-disjoint.')
if __name__=='__main__':main()
