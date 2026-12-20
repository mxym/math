"""Exact threshold sieve for 73 or more norm-14 lines at mod-seven rank 40."""
from fractions import Fraction as F
from itertools import combinations

def partitions(total, top=21):
    if not total:
        yield ()
        return
    for a in range(min(top,total),0,-1):
        for tail in partitions(total-a,a):
            yield (a+1,)+tail

def triple_bad(x,y,z,cap):
    if x+z<=cap or y*z<=49:
        return False
    # Different rays, all three absolute pairings 1.
    det=2744-14*(x*y+x*z+y*z)
    phase=2*x*y*z
    return det+phase<0 or (x>=7 and y+z>=16 and det-phase<0)

def run():
    assert F(1852,100)**2 < 343 < F(1853,100)**2
    rhs,single=F(15000,36152),F(100,11653)
    passes=0
    for S in range(45):
        for sizes in partitions(S):
            largest=max(sizes,default=1)
            d=len(sizes)
            trace=sum((F(1,m) for m in sizes),F(0))
            schur=sum((F(100*m,9800+1853*m) for m in sizes),F(0))
            if schur>rhs:
                continue
            for c in range(23):
                cap=22-c
                lim=44-2*c-(largest if largest>=16 else 0)
                if largest>cap or S>lim:
                    break
                k=max(73-c-S,d,1)
                if k>75 or trace+k-d>F(9,2)*(lim-S):
                    continue
                if schur+(k-d)*single>rhs:
                    continue
                if any(m+n>cap and m*n>(49 if m>=16 else 196) for m,n in combinations(sizes,2)):
                    continue
                if any(triple_bad(x,y,z,cap) for x,y,z in combinations(sizes,3)):
                    continue
                passes+=1
    assert passes==0
    print("At rank 40, no profile with at least 73 lines survives.")

if __name__=="__main__":
    run()
