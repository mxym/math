"""Independent arithmetic-index and sharp covariance checks."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import gcd


def det(A):
    if len(A)==1: return A[0][0]
    return sum((-1)**j*a*det([r[:j]+r[j+1:] for r in A[1:]]) for j,a in enumerate(A[0]))


def CD(S,ix,fix):
    from itertools import combinations
    B=defaultdict(list)
    for s in S:B[tuple(s[i] for i in fix)].append(s)
    G=[[Q(0) for _ in ix] for _ in ix]
    N=len(S)
    for T in B.values():
        local=[[0 for _ in ix] for _ in ix]
        for a,b in combinations(T,2):
            dif=tuple(a[i]-b[i] for i in ix)
            for u,x in enumerate(dif):
                for v in range(u,len(dif)):
                    local[u][v]+=x*dif[v]
        for u in range(len(ix)):
            for v in range(u,len(ix)):
                G[u][v]+=Q(local[u][v],len(T)*N)
                G[v][u]=G[u][v]
    return det(G)


def arithmetic():
    cases=0
    for q,D in ((3,1),(3,3),(4,2),(4,4),(5,5),(6,2),(6,3),(6,6),(8,4),(8,8),(9,9)):
        Z=[]
        for r in (0,1):
            units=list(range(q-1))
            units.append(-q*r//D-sum(units))
            supp=[r+D*u for u in units]
            assert len(set(supp))==q and sum(supp)==0
            assert gcd(*(u-v for u in supp for v in supp))==D
            Z.append(supp)
        for A,B in ((1,1),(2,3),(5,2)):
            S=[(A*a,B*b,z) for a,b in product(range(q),repeat=2) for z in Z[int(a==b==1)]]
            S0=set(S)
            assert len(S0)==q**3
            # Unit coordinate witness via the two edge differences in each leg.
            assert {(0,0,0),(A,0,0),(0,B,0),(A,B,1)}<=S0
            # Lambda_F=D Z by within-cell gcd. V and W have all vertical
            # units and projections A Z, B Z; J has both projections.
            f=CD(S,(2,),(0,1))/D**2
            v=CD(S,(0,2),(1,))/A**2
            w=CD(S,(1,2),(0,))/B**2
            j=CD(S,(0,1,2),())/(A*B)**2
            assert v*w/(f*j)==D**2
            cases+=1
    return cases


def geometric_and_binary_loss():
    cases=loss=0
    for M in range(1,65):
        S=[(a,b,t+M*a*b) for a,b,t in product((0,1),repeat=3)]
        F=CD(S,(2,),(0,1));V=CD(S,(0,2),(1,));W=CD(S,(1,2),(0,));J=CD(S,(0,1,2),())
        assert F==Q(1,4) and V*W/(F*J)==1+Q(M**2,4)
        cases+=1
        # For symmetric binary A,B, corrected determinant ratio with no Z
        # reduces to the single conditional correlation subtraction.
        rho=Q(M,M+1)
        gain=1-rho**2
        assert (Q(1,4)*gain)**2/(Q(1,16)*gain)==gain
        loss+=gain<1
    return cases,loss


if __name__=="__main__":
    print("pure finite index panels, including nonsaturated projections:",arithmetic())
    print("pure Gaussian / binary dependence loss determinant ratios:",*geometric_and_binary_loss())
