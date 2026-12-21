"""Exact small-m checks for the uniform counterexample band."""
from fractions import Fraction as F
from pathlib import Path
from types import SimpleNamespace
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"ten"))
from curve import add, check, polys, positive, product, scale, value

# m -> (first n, b in millionths, k)
FIRST = {
    10: (38, 136250, 148),
    11: (40, 119424, 171),
    12: (41, 103948, 190),
    13: (42, 92719, 210),
    14: (42, 80909, 221),
    15: (43, 74729, 244),
    16: (44, 69614, 267),
    17: (44, 63113, 280),
    18: (45, 59871, 306),
    19: (45, 55144, 320),
    20: (46, 52916, 348),
    21: (46, 49310, 363),
    22: (46, 46105, 377),
    23: (47, 44809, 408),
    24: (47, 42252, 423),
    25: (47, 39975, 439),
    26: (47, 37912, 454),
    27: (47, 36038, 469),
    28: (48, 35503, 504),
    29: (48, 33921, 520),
    30: (48, 32489, 537),
    31: (48, 31153, 553),
    32: (48, 29916, 569),
    33: (48, 28768, 585),
    34: (49, 28600, 624),
    35: (49, 27594, 641),
    36: (49, 26657, 658),
    37: (49, 25772, 675),
    38: (49, 24956, 692),
    39: (49, 24173, 709),
    40: (49, 23441, 725),
    41: (49, 22755, 742),
    42: (49, 22102, 759),
    43: (49, 21490, 776),
    44: (50, 21576, 823),
    45: (50, 21013, 841),
    46: (50, 20475, 858),
    47: (50, 19969, 876),
    48: (50, 19476, 893),
    49: (50, 19021, 911),
    50: (50, 18575, 928),
    51: (51, 18684, 980),
    52: (52, 18749, 1033),
}
# For 10 <= m <= 26, rational z in hundredths.
Z = (437,379,345,322,306,293,284,276,269,264,259,255,252,248,246,243,241)
EXCEPTIONS = {10,11,12,15,16,19,20,23,24}


def last(m):
    return (m*m+5*m+7)//4+int(m in EXCEPTIONS)


def H(m,z):
    return 4*m*(m+z)*(z*(m+z+1)+2)/((2*m+z)*(z+2)**2)


def compare_peak(m,n,k):
    N = m*n
    T,Q = polys(SimpleNamespace(m=m),N,k)
    return add(scale(N+8,product(T,T)), scale(-(N+2)**2,Q))


def verify():
    checks = 0
    check(set(FIRST)==set(range(10,53)))
    for m,(n,t,k) in FIRST.items():
        check(m<=n<4*m and 1<=k<=m*n and n<=last(m))
        b = F(t,10**6)
        check(0<b<F(2,m-1) and value(compare_peak(m,n,k),b)<0,m)
        if m>=50:
            check(n==m)
        else:
            check(n>m)
            # Monotonicity in N for fixed b,k gives all earlier n.
            for j in range(1,m*(n-1)+1):
                P = compare_peak(m,n-1,j)
                check(value(P,F(0))==0 and value(P,F(2,m-1))>0)
                positive(P,F(0),F(2,m-1))
                checks += 1
    print("First witnesses",len(FIRST),"previous-dimension rank intervals",checks)
    for m in range(10,27):
        z = F(Z[m-10],100)
        check(2<=z<=5 and H(m,z)>last(m)+F(1,100),m)
    print("Last witnesses checked through m = 26")
    for m in range(10,28):
        gap = F(1,8) if m<=12 else F(1,64)
        u = last(m)+1-gap
        check(last(m)>=4*m)
        # z = x/(1-x), multiply by (1-x)^3.
        v,w = [2*m,1-2*m],[2,-1]
        lhs = scale(u,product(v,product(w,w)))
        rhs = scale(4*m,product([m,1-m],add(product([0,1],[m+1,-m]),
                                          scale(2,product([1,-1],[1,-1])))))
        A = add(lhs,scale(-1,rhs))
        P = scale(u.denominator,A)
        check(min(value(P,F(0)),value(P,F(1)))>0)
        positive(P,F(0),F(1))
    print("Global H upper checks through m = 27")
    print("PASS")


if __name__ == "__main__":
    verify()
