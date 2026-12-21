#!/usr/bin/env python3
"""Finite arithmetic in the five-edge 028 inverse price; no external inputs."""
from math import comb
from itertools import product
def choose2(k): return k*(k-1)//2
def main():
    total=14*14-10-(14*4+10)
    sec=2*comb(14,2)-5-10*comb(5,2)-4*comb(4,2)
    rem=sec-total+71
    assert (total,sec,rem)==(120,53,4)
    # r>=4 alone spends >=6. Enumerate the remaining H multiplicities.
    sol=[]
    for n2,n3 in product(range(5),range(2)):
        n1=28-2*n2-3*n3; n0=32-n1-n2-n3
        if n0<8 or n1<0 or n2+3*n3>rem: continue
        J=[1]*n0+[2]*n1+[3]*n2+[4]*n3
        left=rem-sum(choose2(j-1) for j in J)
        assert left==0
        o2=total-sum(J)-39
        sol.append(((n0,n1,n2,n3),(39-o2,o2)))
    assert sol==[((8,20,4,0),(18,21))]
    weights=(0,0,13,6,4,1)
    assert all(w<=21-4*e for e,w in enumerate(weights))
    print('PASS: H eight/twenty/four, O eighteen/twenty-one; line prices',weights)
if __name__=='__main__': main()
