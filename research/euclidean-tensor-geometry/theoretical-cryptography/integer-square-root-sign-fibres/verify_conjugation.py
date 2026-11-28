"""Depth-two similarity / square recurrence check, with exact fractions."""
from fractions import Fraction as F
from itertools import product
from random import Random


def mul(A, B):
    BT = list(zip(*B))
    return [[sum(a*b for a,b in zip(row,col) if a and b) for col in BT] for row in A]


def diag(d):
    return [[x if i==j else 0 for j in range(len(d))] for i,x in enumerate(d)]


def inverse(P):
    n=len(P)
    out=diag([1]*n)
    for j in range(n):
        for i in range(j-1,-1,-1):
            out[i][j]=-sum(P[i][k]*out[k][j] for k in range(i+1,j+1))
    return out


def solve(A,d):
    n=len(A)
    B=diag(d)
    for k in range(1,n):
        for i in range(n-k):
            j=i+k
            residual=A[i][j]-sum(B[i][u]*B[u][j] for u in range(i+1,j))
            B[i][j]=F(residual,d[i]+d[j])
    return B


def check(m, clauses, h):
    M=h if h%2 else 2*h
    r=len(clauses); n=m+r+1; s=n-1
    b=[M*M*j for j in range(1,r+1)]
    b += [M*(M*(r+i)+1) for i in range(1,m+1)]
    b += [M*(2*M*n+1)]
    P=diag([1]*n)
    for j,clause in enumerate(clauses):
        for i in clause:
            P[j][r+i] += F(1,M)
        P[j][s]=F(M*M-1,M*M)
    for i in range(m):
        P[r+i][s]=F(1,M)
    R=inverse(P)
    assert mul(P,R)==diag([1]*n)
    A=mul(mul(P,diag([x*x for x in b])),R)
    assert all(v>=0 and F(v).denominator==1 for row in A for v in row)
    assert max(map(max,A)) <= (M*(2*M+1)*n)**2
    assert list(A[i][i] for i in range(n))==sorted(set(x*x for x in b))
    U=[[A[i][j] if i!=j else 0 for j in range(n)] for i in range(n)]
    assert all(sum(bool(v) for v in row)<=4 for row in U)
    assert mul(mul(U,U),U)==diag([0]*n)
    solutions=sum(all(sum(bits[i] for i in cl)==1 for cl in clauses)
                  for bits in product((0,1),repeat=m))
    count=0
    observed=False
    for eps in product((1,-1),repeat=n):
        d=[x*y for x,y in zip(b,eps)]
        B=solve(A,d)
        assert B==mul(mul(P,diag(d)),R)
        assert all(F(v*h).denominator==1 for row in B for v in row)
        ok=all(F(v).denominator==1 for row in B for v in row)
        assert ok==all(sum(eps[r+i]==eps[s] for i in cl)==1 for cl in clauses)
        if ok:
            assert mul(B,B)==A
            count+=1
        if h==4:
            observed |= any(F(v).denominator==4 for row in B for v in row)
    assert count==solutions*2**(r+1)
    return 2**n,count,observed


def main():
    rng=Random(28047)
    patterns=[(0,()),(3,((0,1,2),)),(1,((0,0,0),)),
              (2,((0,0,1),)),(3,((0,0,1),(1,1,2),(2,2,0)))]
    for _ in range(22):
        m=rng.randrange(1,5)
        clauses=tuple(tuple(rng.randrange(m) for _ in range(3))
                      for _ in range(rng.randrange(4)))
        patterns.append((m,clauses))
    cases=branches=integral=0
    quarter=False
    for h in (3,4,5,6,8,11):
        for m,clauses in patterns:
            b,c,o=check(m,clauses,h)
            cases+=1; branches+=b; integral+=c; quarter|=o
    assert quarter
    print(f"exact conjugation and triangular square recurrence: {cases} matrices, {branches} sign words, {integral} integral roots")
    print("quarter-integral promise has roots of exact denominator 4: PASS")


if __name__=="__main__":
    main()
