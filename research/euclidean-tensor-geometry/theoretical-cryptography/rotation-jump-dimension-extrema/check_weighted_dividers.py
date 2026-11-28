#!/usr/bin/env python3
"""Weighted divider and tail bounds with polynomial-order exact rational jumps."""

from bisect import bisect_right
from fractions import Fraction as F


def cf(digits):
    p,q,u,v = 0,1,1,0
    for a in digits:
        p,q,u,v = a*p+u,a*q+v,p,q
    return p,q


def cutset(P,T,n):
    lo = -((n-1)//2)
    return sorted(((i*P)%T,i) for i in range(lo,lo+n))


def weight(i):
    # Dyadic proxy between (|i|+1)^-2 and 4(|i|+1)^-2.
    e=(abs(i)+1).bit_length()-1
    return F(1,1<<(2*e))


def check():
    divider_count = tail_count = obstructed = 0
    for n0 in (8,9,10,11):
        prefix = [1]*n0
        p,q = cf(prefix)
        _,Q = cf(prefix+[q])
        P,T = cf(prefix+[q]+[1]*9)
        err = q*P-p*T
        parent = cutset(P,T,q)
        A = F(max(b-a for (a,_),(b,_) in zip(parent,parent[1:]+[(T,0)])),T)
        # s=3/4 and t=3/8 (delta=1/2).
        B=1
        while (F(B)/A)**4 < Q**3:
            B+=1
        release = 2*(B+1)*q
        assert q<release<Q and 2*B*q*abs(err)<T
        if A**4*release**3>1:
            obstructed+=1
        for (a,i),(b,j) in zip(parent,parent[1:]+[(T,0)]):
            origin = i if err>0 else j
            mass = F(b-a,T)/B
            prefix_gaps = [F(0)]
            for u in range(1,B):
                prefix_gaps.append(prefix_gaps[-1]+weight(origin+u*q))
            for u in range(B):
                for v in range(u+1,B):
                    length = prefix_gaps[v]-prefix_gaps[u]
                    k=v-u+1
                    assert length >= F(k-1,(release+1)**2)
                    assert (k*mass)**8 <= 12**8*length**3
                    divider_count+=1
        for depth,r in ((release,q),(Q,Q),(2*Q,Q)):
            cuts = cutset(P,T,depth)
            grid = [x for x,_ in cuts]+[T]
            vals = [F(0)]*depth
            # Use a large finite subset of the tail; no rounding or floats.
            U = {i for _,i in cuts}
            for i in range(-3*Q,3*Q+1):
                if i not in U:
                    j=bisect_right(grid,(i*P)%T)-1
                    vals[j]+=weight(i)
            for v in vals:
                assert v<=F(100,r*depth)
                tail_count += 1
    assert obstructed==4
    print("interval divider tests / finite weighted tails / crude prefix-cap failures:",
          divider_count,tail_count,obstructed)


if __name__=="__main__":
    check()
