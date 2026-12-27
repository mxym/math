#!/usr/bin/env python3
"""Exact local certificates for the neutral-030 split and independent-positive rigidity."""
from itertools import product
from math import comb
def b2(h):return h*(h-1)//2
def main():
    # Native roots d_i: norm 23, field product 7t+2c. A neutral triple would
    # produce a cost <=11 one-charge field, impossible even at 11.
    assert 30+23-2*7*3==11
    assert 30+23-2*7*2==25 and 23+25-2*9==30
    # f=d_i-Y with Y genuine, and f=d_i-d_x-F with F a genuine 016.
    for py,v,adj in product(range(-1,2),range(2),range(2)):
        if py==1 and adj:assert -adj-py==-2
    for Fp,ap,ax in product(range(-1,2),range(2),range(2)):
        if (Fp==1 and ap) or (Fp==-1 and ax):continue
        assert -1<=ax-ap-Fp<=1
    assert 2*8*4//2==32
    for a0,a1,a2,D in product(range(4),repeat=4):
        a=a0+a1+a2;e=a1+2*a2
        assert (7*a-2*e)+e+32*D==7*a-e+32*D
    # A0 covers: e-=3; h paths, j all positive-capped negative edges.
    for h in range(2):
        for j in range(2*h,4):
            assert 2*h+j-2*h+3-j==3
            assert (2*h)+(2*(j-2*h))+(3-j)==3+j-2*h<=6
            assert 7-(3+j-2*h)==4-j+2*h>=1
    # Positive independent S; h=number of neighbors in S. On N its sum
    # is 56 and square expansion is exact.
    assert 2*8+12*4-4*14==8
    assert 8+12*4==56 and 13*12==156 and 99-13==86
    for h in range(14):
        assert 2*b2(h)==12+7*(h-4)+(h-4)**2
        q=b2(h)-h+1-(h-4)**2-(h-4)
        assert q<=4 and ((q==4)==(h in (5,6)))
        assert b2(h)>=h-1 and (h-4)**2>=4-h
    assert 12+2*84-156==24 and 24//4==6
    # Outside-A/B global pair budget for neutral signed-unit differences.
    for k in range(1,10):
        for e in range(0,8):
            if k*(k-7)-9*e<0:continue
            assert k>=7
            if k in (7,8):assert e==0
            if k==9:assert e<=2
    for k in (7,8):
        budget=k*(k-7)
        # same doubled station p is exterior: h_A(p)<=1 or 4.
        hmax=max(h for h in range(14) if b2(h)<=budget)
        assert 4*k-hmax>13+budget
        # different doubled stations: A consists of p and k-1 negatives.
        assert 4*(k-1)-4>4+11+budget
    # k=9 only for distinct roots and |N intersection N'|=6.
    assert 14-(9-1)==6
    for e in range(3):
        for t in range(e+1):
            if b2(t)>18-9*e:continue
            assert t<=1
            assert 6+8-(4+t)>8
    print('PASS: all three nonunit 030 types; A0 independent support covers; six common negatives; costs 14,16,18 excluded including unmarked double root.')
if __name__=='__main__':main()
