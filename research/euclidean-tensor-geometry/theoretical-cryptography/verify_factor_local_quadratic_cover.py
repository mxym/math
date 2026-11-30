"""Constructive polynomial-budget guard trees for locally quadratic Boolean phases."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from collections import Counter
from fractions import Fraction as F
from random import Random

from verify_factor_fixed_affine_guard_search import (
    affine, affine_forms, average, contraction, contraction_matrix, echelon,
    gauss, ix, odd, out, sample_poly, space, spaces, subst,
)
from verify_factor_single_gauss_leaf_search import degree, find

def form_basis(forms):
    # Gaussian elimination where coefficient keys are exterior monomial masks.
    piv={}
    chosen=[]
    for P in forms:
        Q=set(P)
        while Q:
            p=max(Q)
            if p in piv:
                Q^=piv[p]
            else:
                piv[p]=Q
                chosen.append(frozenset(P))
                break
    return chosen

def all_forms(B):
    ans=[set()]
    for Q in B:
        ans.extend(P^set(Q) for P in ans[:])
    return ans[1:]

def cover_covectors(rows,n):
    # At most half of remaining rows annihilate each chosen vector.
    pending=set(rows)
    assert 0 not in pending
    tests=[]
    while pending:
        active=set(pending)
        direction=0
        for i in range(n):
            b=1<<i
            # Rows with highest bit at i settle at this step; other rows have
            # one still-uniform bit, so contribute the same conditional mean.
            ended=[u for u in active if u.bit_length()==i+1]
            zero=sum(not odd(u&direction) for u in ended)
            if zero>len(ended)-zero:
                direction|=b
            active.difference_update(ended)
        assert direction
        tests.append(direction)
        new={u for u in pending if not odd(u&direction)}
        assert len(new)*2<=len(pending)
        pending=new
    return echelon(tests)

def common_hit(T,n,q):
    G=[]
    stages=[]
    B=[frozenset(T)]
    for d in range(degree(T),1,-1):
        table=[(P,echelon(contraction_matrix(P).values())) for P in all_forms(B)]
        limit=2*q if d==2 else q
        light=form_basis(P for P,S in table if len(S)<=limit)
        for Q in light:
            G.extend(contraction_matrix(Q).values())
        if d==2:
            stages.append((d,len(B),len(light),0))
            break
        heavy={v for P,S in table if len(S)>q for v in space(S[:q+1])[1:]}
        if not heavy:
            stages.append((d,len(B),len(light),0))
            break
        X=cover_covectors(heavy,n)
        assert len(X)<=len(B)+q+2
        stages.append((d,len(B),len(light),len(X)))
        B=form_basis(contraction(Q,v) for Q in B for v in X)
    return echelon(G),stages

def simulation(P,n,k,allow_partial=False):
    counts=Counter()
    max_cost=0
    def visit(Q,n,q,cost):
        nonlocal max_cost
        max_cost=max(max_cost,cost)
        d=degree(Q)
        if d<=2:
            counts["leaves"]+=1
            return gauss(Q),F(0)
        if q<=0:
            return (F(0),F(1)) if allow_partial else None
        G,stage=common_hit({t for t in Q if t.bit_count()==d},n,q)
        counts["nodes"]+=1
        if not G:
            return (F(0),F(1)) if allow_partial else None
        a=len(G)
        S=M=F(0)
        for z in range(1<<a):
            b,W=affine(tuple((g,z>>j&1) for j,g in enumerate(G)),n)
            assert len(W)==n-a
            C=subst(Q,affine_forms(b,W,0,n))
            r=visit(C,n-a,q-1,cost+a)
            if r is None:
                return None
            S+=r[0]
            M+=r[1]
        return S/(1<<a),M/(1<<a)
    ans=visit(P,n,k,0)
    if allow_partial:return ans,counts,max_cost
    assert ans is None or ans[1]==0
    return None if ans is None else ans[0],counts,max_cost

def flat_degree(A):
    B=list(A)
    n=len(B).bit_length()-1
    for i in range(n):
        for s in range(1<<n):
            if s>>i&1:
                B[s]^=B[s^(1<<i)]
    return max((s.bit_count() for s in range(1<<n) if B[s]),default=0)

def cover_volume(P,n,k):
    uncovered=set(range(1<<n))
    values=[out(P,v) for v in range(1<<n)]
    for G in spaces(n,k):
        for h in range(1<<k):
            b,W=affine(tuple((g,h>>i&1) for i,g in enumerate(G)),n)
            V=[b^v for v in space(W)]
            if flat_degree([values[v] for v in V])<=2:
                uncovered.difference_update(V)
                if not uncovered:
                    return F(0)
    return F(len(uncovered),1<<n)

def tests():
    rng=Random(394);check=Counter();cover=Counter()
    for j in range(90):
        n=3+j%4
        T=sample_poly(n,rng,min(5,n))
        if j%4==1:
            T={7|8,7} if n>=4 else {7}
        vals=[out(T,v) for v in range(1<<n)]
        for q in range(1,min(3,n)):
            d=degree(T)
            if d>=3:
                G,_=common_hit({t for t in T if t.bit_count()==d},n,q)
                # Direct top-form test on every linear argument flat.
                for A in spaces(n,q):
                    b,W=affine(tuple((u,0) for u in A),n)
                    top={t for t in T if t.bit_count()==d}
                    Ftest=[out(top,v) for v in space(W)]
                    if flat_degree(Ftest)<d:
                        assert len(echelon(list(G)+list(A)))<len(G)+len(A)
                        check[d]+=1
            uncovered=cover_volume(T,n,q)
            local=not uncovered
            ans,C,_=simulation(T,n,q)
            (center,omitted),_,_=simulation(T,n,q,True)
            assert abs(average(T,n)-center)<=omitted<=uncovered
            assert ans is not None or not local
            if ans is not None:
                assert ans==average(T,n)
            cover[local,ans is not None]+=1
    assert all(check[d] for d in (3,4,5))
    blocked={7,7<<3,7<<6}
    assert cover_volume(blocked,9,1)==1
    assert simulation(blocked,9,1)[0] is None
    (center,omitted),_,_=simulation(blocked,9,1,True)
    assert (center,omitted)==(0,1)
    cover[False,False]+=1
    for r in (2,3,4):
        P={(7<<(3*i+1))|1 for i in range(r)}
        got,_,_=simulation(P,3*r+1,1,True)
        assert got==(F(1,2),F(1,2))
    return dict(check),dict(cover)

def branches(r):
    P=set()
    for i in range(r):
        X=7<<(1+3*i)
        Y=7<<(1+3*(i+r))
        P^={X|1,Y|1,Y}
    return P

def fixture():
    table=[]
    for r in range(1,7):
        P=branches(r)
        n=6*r+1
        # Verify unrestricted disjoint-cube Walsh lower in the two relevant sizes.
        for m in [r,2*r]:
            one=[1]*7+[-1]
            h=[sum(s*(-1 if odd(i&v) else 1) for i,s in enumerate(one)) for v in range(8)]
            assert all((c//2)&1 and not c%2 for c in h)
        T={u for u in P if u.bit_count()==4}
        G,tr=common_hit(T,n,r+1)
        assert G
        expect=F(3,4)**r
        if r<=2:
            assert find(P,n,r) is None
            ans,C,cost=simulation(P,n,r+1)
            assert ans==expect==average(P,n)
        if r==1:
            assert cover_volume(P,n,r)==1 and cover_volume(P,n,r+1)==0
        table.append((r,r+1,2*r+1,expect,len(G)))
    return table

if __name__=="__main__":
    print("exact guard intersections and independently listed local covers:",tests(),flush=True)
    print("degree-four adaptive/local vs fixed guard fixtures:",fixture(),flush=True)
    print("local quadratic cover compilation: exact PASS")
