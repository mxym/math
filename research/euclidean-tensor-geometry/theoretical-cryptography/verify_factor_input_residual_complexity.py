#!/usr/bin/env python3
"""Exact regression for FactorInputResidualComplexity.md."""
from fractions import Fraction as F
from math import comb


def dot(v,w):
    return sum(x*y for x,y in zip(v,w))


def minus(v,w):
    return [x-y for x,y in zip(v,w)]


def diagonal(d,v):
    return [x*y for x,y in zip(d,v)]


def bit(x,i):
    return x>>i&1


def X(i, v):
    return [v[x^(1<<i)] for x in range(len(v))]


def ry(i,a,b,v,inverse=False):
    s=-b if inverse else b
    out=v[:]
    for k in range(len(v)):
        if not bit(k,i):
            l=k^(1<<i)
            out[k],out[l]=a*v[k]-s*v[l],s*v[k]+a*v[l]
    return out


def witness_case(a,b,r):
    assert a*a+b*b==1
    # Order t,a,dummy; actual native padding gates are X on dummy.
    v=[F(1)]+[F(0)]*7
    states=[v,ry(1,a,b,v)]
    for _ in range(2*r):
        states.append(X(2,states[-1]))
    T=len(states)-1
    assert T<=3*r
    Z=[F(1-2*bit(x,0)) for x in range(len(v))]
    Lambda=F(1,20)
    lam=Lambda/(2*r)
    signed = sum(z*u*u for z,u in zip(Z,states[-1]))
    assert signed==1
    for column in (0,1):
        # The mask selects the accepted flag for one record, the
        # rejected flag for the other. Work states are not supplied to
        # the record constructors.
        Q=[Z[:]]
        for j in range(1,T+1):
            Q.append([z*(1-lam*(bit(k,1)==column)) for k,z in enumerate(Z)]
                     if j<=2*r and j%2 else Z[:])
        p=b*b if column else a*a
        sqrt_p=abs(b) if column else abs(a)
        A,B2,total=F(0),F(0),F(0)
        for j in range(1,T+1):
            state=states[T-j]
            out_state=diagonal(Q[j-1],states[T-j+1])
            pull=X(2,out_state) if j<=2*r else ry(1,a,b,out_state,inverse=True)
            action=minus(diagonal(Q[j],state),pull)
            val=dot(state,action)
            assert val==(lam*p*(-1)**j if j<=2*r else 0)
            assert dot(action,action)==(lam*lam*p if j<=2*r else 0)
            total+=val
            A+=abs(val)
            B2+=dot(action,action)
        assert total==0
        assert A==Lambda*p
        assert B2==(Lambda*sqrt_p)**2/(2*r)
        if p<=F(1,3):
            assert sqrt_p<F(3,5)
        if p>=F(2,3):
            assert sqrt_p>F(4,5)
        assert Q[-1]==Z
        # Exact identity: R_j oscillator signs cancel, even after we
        # choose a sufficiently accurate scalar identity record instead.
        rounded=signed-F(1,137)
        v_out=diagonal([1 if not bit(k,0) else -1 for k in range(8)],states[-1])
        err=minus([rounded*x for x in states[-1]],v_out)
        assert abs(dot(states[-1],err))==F(1,137)


def majority_bias(x,r):
    return -1 if x.bit_count()>r//2 else 1


def local_majority_budget():
    for r in (3,5,7,9):
        coef=[sum(majority_bias(x,r)*(1-2*((mask&x).bit_count()&1))
                  for x in range(1<<r)) for mask in range(1<<r)]
        assert sum(c*c for c in coef)==(1<<r)**2
        assert sum(map(abs,coef))<=(1<<r)**2
        L=F(7,5)
        cost=sum(abs(v)*L**m.bit_count() for m,v in enumerate(coef))/(1<<r)
        assert cost<=(1<<r)*L**r
    # Explicit independent noisy bits; polynomial inequality is then
    # tested without relying on a Monte Carlo estimate of success.
    for epsilon,r in ((F(1,4),65),(F(1,10),145),(F(1,20),199)):
        e=sum(comb(r,k)*F(1,3)**k*F(2,3)**(r-k) for k in range(r//2+1,r+1))
        assert 4*e<epsilon**2
        s_beta=1-2*e
        assert 2-2*s_beta==4*e
    print("exact terminal majority coefficients and norm budgets; fixed-repetition action bounds")


if __name__ == "__main__":
    for a,b in ((F(12,13),F(5,13)),(F(5,13),F(12,13)),(F(4,5),F(3,5)),
                (F(1),F(0)),(F(0),F(1))):
        for r in (2,4,9):
            witness_case(a,b,r)
    print("30 exact padded single-input records; both unsigned budgets and signed cancellations")
    local_majority_budget()
