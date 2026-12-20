"""No positive semidefinite rank-40 mean Gram can have 74 or more root lines."""
from fractions import Fraction as F
from itertools import combinations

def partitions(total, top=21):
    if total == 0:
        yield ()
        return
    for a in range(min(top,total),1-1,-1):
        for tail in partitions(total-a,a):
            yield (a+1,)+tail

def run():
    assert F(1852,100)**2<343<F(1853,100)**2
    single=F(100,11653)
    rhs=F(15000,36152)
    candidates=[]
    for S in range(45):
        for sizes in partitions(S):
            d=len(sizes)
            trace=sum((F(1,m) for m in sizes),F(0))
            schur=sum((F(100*m,9800+1853*m) for m in sizes),F(0))
            if schur>rhs:
                continue
            for c in range(23):
                cap=22-c
                if (sizes and sizes[0]>cap) or S>44-2*c or cap<1:
                    break
                k=max(74-c-S,d,1)
                if k>75 or trace+(k-d)>F(9,2)*(44-2*c-S):
                    continue
                if schur+(k-d)*single>rhs:
                    continue
                if any(m+n>cap and m*n>196 for m,n in combinations(sizes,2)):
                    continue
                assert c+S+k==74
                if k<75:
                    assert (trace+(k+1-d)>F(9,2)*(44-2*c-S)
                            or schur+(k+1-d)*single>rhs)
                candidates.append((c,k,S,sizes))
    assert sorted(candidates)==sorted((0,38,36,t) for t in
                  [(21,9,9),(19,10,10),(17,11,11),(16,12,11)])
    for c,k,S,(a,b,z) in candidates:
        assert a+b>22 and a+z>22 and min(a*b,a*z,b*z)>49
        determinant=2744-14*(a*b+a*z+b*z)+2*a*b*z
        assert determinant<0
        print((a,b,z),determinant)
    print("maximal possible shell size at rank forty: at most 73 opposite pairs")

if __name__=="__main__":
    run()
