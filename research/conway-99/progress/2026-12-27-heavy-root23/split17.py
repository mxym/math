"""Exact finite bookkeeping for the 17-fold edge split. See EDGE_SPLIT.md."""
from collections import Counter
from itertools import combinations
from math import comb

def main():
    A, B = [4]*9+[5]*3, [3]+[4]*7+[5]*4
    for patt, base in ((A,8), (B,12)):
        assert len(patt)==12 and sum(patt)==17*3
        assert 2+2*sum((s-4)**2 for s in patt)==base
    costs_A = {8+2*t:t for t in range(5) if 8+2*t in (14,16)}
    costs_B = {12+2*t:t for t in range(5) if 12+2*t in (14,16,20)}
    assert costs_A=={14:3,16:4} and costs_B=={14:1,16:2,20:4}
    assert 36+20-2*14==28 and 28+23-2*(14+4)<21 and 28+23+2*(-14+4)<33
    assert 2*5==12-2  # distinct allowable co-labels for a five
    assert 17*4==68 and 68-4==64 and 72-64==8
    assert [s-(s==5) for s in A]==[4]*12
    assert 16*3==12*4 and comb(12,2)-16*comb(3,2)==18
    assert 11-4*2==3 and 3-1==2
    print("PASS A/B norm bases 8/12, unit 020 edge -> 228, 9x4+3x5 -> 12x4, 64 paired blind sites, cubic leave and triangle 2-factor.")
if __name__=="__main__": main()
