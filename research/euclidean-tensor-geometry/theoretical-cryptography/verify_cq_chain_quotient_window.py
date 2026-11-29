#!/usr/bin/env python3
"""Exact finite checks for the ordered chain-quotient hashing proof."""
from fractions import Fraction as Q
from itertools import product


I = ((Q(1),Q(0)),(Q(0),Q(1)))
O = ((Q(0),Q(0)),(Q(0),Q(0)))
Z = ((Q(1),Q(0)),(Q(0),Q(-1)))
X = ((Q(0),Q(1)),(Q(1),Q(0)))


def add(a,b):
    return tuple(tuple(a[i][j]+b[i][j] for j in range(2)) for i in range(2))


def mul(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def scale(c,a):
    return tuple(tuple(c*v for v in row) for row in a)


def sub(a,b):
    return add(a,scale(-1,b))


def adj(a):
    return tuple(zip(*a))


def tr(a):
    return a[0][0]+a[1][1]


def square(a,p):
    return mul(p,mul(a,adj(p)))


def psd(a):
    return (a==adj(a) and min(a[0][0],a[1][1])>=0
            and a[0][0]*a[1][1]>=a[0][1]**2)


def ordered_checks():
    count = 0
    # The second case has rank-one input blocks: include support loss.
    for a,b,r in [(Q(3,10),Q(2,5),Q(1,2)), (Q(3,5),Q(4,5),Q(1))]:
        blocks, fine = {}, {}
        coarse = {u:scale(Q(1,2),sub(I,scale((-1)**u,Z))) for u in range(2)}
        for u,v in product(range(2),repeat=2):
            axis = add(scale(a*(-1)**u,Z),scale(b*(-1)**v,X))
            f = fine[u,v] = scale(Q(1,2),sub(I,scale(1/r,axis)))
            R = blocks[u,v] = scale(Q(1,8),add(I,axis))
            assert psd(R)
            assert mul(f,f) == f and mul(f,R)==mul(R,f)
            assert mul(f,coarse[u]) != mul(coarse[u],f)
            count += 1
        for u in range(2):
            Rcoarse = add(blocks[u,0],blocks[u,1])
            inner = O
            wrong = O
            unitary_inner = O
            for v in range(2):
                f = fine[u,v]
                R = blocks[u,v]
                inner = add(inner,square(R,f))
                wrong = add(wrong,square(R,mul(f,coarse[u])))
                unitary_inner = add(unitary_inner,square(R,sub(I,scale(2,f))))
            assert psd(sub(Rcoarse,inner))
            assert mul(Rcoarse,coarse[u])==mul(coarse[u],Rcoarse)
            assert psd(sub(scale(Q(1,4),I),square(inner,coarse[u])))
            assert tr(mul(sub(I,coarse[u]),wrong)) > 0
            assert unitary_inner == Rcoarse
            count += 1
    return count


def weighted_hs(a):
    return sum(d*v*v for d,row in zip((Q(3,2),Q(3)),a) for v in row)


def collision_checks():
    rows = 0
    for which in range(2):
        def plus(a,b):
            return (a+b)%4 if which==0 else a^b
        def times(a,b):
            if which==0:
                return (a*b)%4
            return (a&b&1) | ((((a>>1)*(b&1))^((b>>1)*(a&1)))<<1)
        for n,k in [(1,1),(2,1),(2,2)]:
            words = list(product(range(4),repeat=n))
            ys = list(product(range(4),repeat=k))
            K = len(ys)
            blocks = {
                x:((Q((i%7)-4,11),Q((i%3)+1,6)),
                   (Q((i%5)-3,8),Q(2-(i%6),9)))
                for i,x in enumerate(words)
            }
            total = O
            for z in blocks.values():
                total = add(total,z)
            ideal = scale(Q(1,K),total)
            numer = Q(0)
            count = 0
            for mat in product(range(4),repeat=n*k):
                b = {y:O for y in ys}
                for x,z in blocks.items():
                    y = []
                    for i in range(k):
                        v = 0
                        for j in range(n):
                            v = plus(v,times(mat[i*n+j],x[j]))
                        y.append(v)
                    y = tuple(y)
                    b[y] = add(b[y],z)
                numer += sum(weighted_hs(sub(z,ideal)) for z in b.values())
                count += 1
            group = {}
            for x,z in blocks.items():
                q = tuple(v&1 for v in x)
                group[q] = add(group.get(q,O),z)
            K1 = 2**k
            rhs = (K1-1)*sum(map(weighted_hs,group.values()))
            rhs += (K-K1)*sum(map(weighted_hs,blocks.values()))
            assert K*numer/count == rhs, (which,n,k)
            rows += count
    return rows


def entropy_bounds(t,n=40):
    # B(t) = log(2) - h((1+t)/2), all positive Taylor terms.
    a = sum(t**(2*j)/Q(2*j*(2*j-1)) for j in range(1,n+1))
    return a,a+t**(2*(n+1))/(1-t*t)


def entropy_checks():
    a,b = entropy_bounds(Q(1,2))
    assert entropy_bounds(Q(2,3))[1] < 2*a
    assert 2*b < entropy_bounds(Q(3,4))[0]
    for i in range(21,24):
        r = Q(i,32)
        a = Q(1,2)
        var1,var2,cov = 1-a*a,1-r*r,a*(1-r*r)/r
        assert var1*var2-cov*cov == (1-r*r)*(1-a*a/(r*r)) > 0
    return "(2/3, 3/4)"


if __name__ == "__main__":
    print("PASS noncommuting filter/order, including rank-one blocks:", ordered_checks())
    print("PASS arbitrary non-Hermitian blocks and exact collision rows:", collision_checks())
    print("PASS exact entropy bracket and covariance determinant:", entropy_checks())
