"""Independent exact small-instance checks for the precision refinement."""
from fractions import Fraction
from itertools import combinations, product
from collections import Counter
from random import Random

if not __debug__:
    raise RuntimeError("Use ordinary Python, not -O.")

PC = int.bit_count
R = Random(92183417)


def rk(vs):
    bas={}
    for x in vs:
        while x:
            b=x.bit_length()
            if b not in bas:
                bas[b]=x
                break
            x^=bas[b]
    return len(bas)


def tv(rows, x):
    return sum((PC(r&x)&1)<<i for i,r in enumerate(rows))


def cols(rows, n):
    return [sum((r>>j&1)<<i for i,r in enumerate(rows)) for j in range(n)]


def products(n,m):
    return product(range(1<<n), repeat=m)


def inv_prob(d,k):
    ans=Fraction(1)
    for i in range(d):
        ans*=1-Fraction(2**i,2**k)
    return ans


def dual_projector(x,n):
    return sum((-1)**(PC(x&h)&1) for h in range(1<<n))


def alt(n,v):
    ans=[0]*n
    for i,(a,b) in enumerate(combinations(range(n),2)):
        if v>>i&1:
            ans[a]|=1<<b
            ans[b]|=1<<a
    return ans


def choose_minor(H,k,j):
    if not j:
        return (),()
    for I in combinations(range(k),j):
        for J in combinations(range(k),j):
            if rk([sum((H[i]>>l&1)<<p for p,l in enumerate(J)) for i in I])==j:
                return I,J
    raise RuntimeError("inconsistent rank")


def check(A,C,k,full):
    b=len(A)
    Acol=cols(A,b)
    Dcol=[(1<<i)^tv(C,v) for i,v in enumerate(Acol)]
    D=cols(Dcol,b)
    delta =rk(D)
    null=b-rk(A)
    assert null<=delta
    K=[v for v in range(1<<b) if not tv(A,v)]
    assert len(K)==1<<null and all(tv(D,v)==v for v in K)
    good=bad=0
    examples=Counter()
    rank_cases=0
    for S,T in product(products(b,k),repeat=2):
        DT=[tv(D,t) for t in T]
        H=cols([tv(S,e) for e in DT],k)
        j=rk(H)
        if not full and (j==delta and examples["pass"]>130 or
                         j!=delta and examples["fail"]>130):
            continue
        I,J=choose_minor(H,k,j)
        E=[DT[j0] for j0 in J]
        # Build L by a direct exhaustive solve of the tiny equations on each
        # unit vector, independently of the earlier matrix-helper implementation.
        coords=[]
        for y in Dcol:
            w=[i for i in range(1<<j)
               if all((PC(S[s]&y)&1)==(sum(PC(S[s]&v)&1 for ii,v in enumerate(E) if i>>ii&1)&1)
                      for s in I)]
            assert len(w)==1
            coords.append(w[0])
        diff=[y^tv(cols(E,b),l) for y,l in zip(Dcol,coords)]
        residual=sum(x<<(b*i) for i,x in enumerate(diff))
        assert (residual==0)==(j==delta)
        if residual:
            if bad<4:
                assert dual_projector(residual,b*b)==0
                # Small-matrix chart mismatch can be appended as another block.
                assert dual_projector(residual|(1<<(b*b)),b*b+1)==0
            bad+=1
            examples["fail"]+=1
            continue
        examples["pass"]+=1
        if good<=2:
            assert dual_projector(residual,b*b)==1<<(b*b)
        good+=1
        Tstar=[T[z] for z in J]
        Z=[tv(Tstar,tv(A,e)) for e in E]
        assert j-rk(Z)==null
        rank_cases+=1
        assert tv(cols(E,b),coords[0])==Dcol[0]
    if full:
        denominator=1<<(2*b*k)
        assert good+bad==denominator
        if delta<=k:
            assert Fraction(good,denominator)==inv_prob(delta,k)**2
        else:
            assert not good
    # The exact prefix probability is measured by an independent full-rank
    # computation on the physically bordered alternating matrix.
    ng=0
    for W in products(b,null):
        Wt=cols(W,b)
        bordered=[x|(w<<b) for x,w in zip(A,Wt)]+list(W)
        ok=rk(bordered)==b+null
        pair_ok=len({tv(W,x) for x in K})==1<<null
        assert ok==pair_ok
        ng+=ok
    assert Fraction(ng,1<<(b*null))==inv_prob(null,null)
    if full and delta<=k:
        p=inv_prob(delta,k)**2*inv_prob(null,null)
        confidence=Fraction(good*ng,1<<(2*b*k+b*null))
        assert p==confidence and Fraction(1,p)*confidence==1
    return delta,null,rank_cases,bad


def c0():
    b,k=1,0
    assert check([0],[0],k,True)[:2]==(1,1)
    # Invertible polar with D=0 and the empty list of probes.
    assert check([2,1],[2,1],k,True)[:2]==(0,0)


def main():
    c0()
    tally=Counter()
    cases=[]
    for b in (1,2):
        Ps=[alt(b,j) for j in range(1<<(b*(b-1)//2))]
        cases.extend((A,C,k,True) for A,C,k in product(Ps,Ps,range(b+1)))
    for b in (3,4):
        # 3x3, k=1 exhaustive; k=2 samples both success and failure
        # descriptions, and exact dependent columns exercise the projector.
        for i in range(8):
            A=alt(b,R.randrange(1<<(b*(b-1)//2)))
            C=alt(b,R.randrange(1<<(b*(b-1)//2)))
            cases.append((A,C,1,True))
            if i<3:
                cases.append((A,C,2,False))
    for A,C,k,full in cases:
        delta,null,s,f=check(A,C,k,full)
        tally["cases"]+=1
        tally["aligned"]+=s
        tally["misaligned"]+=f
        tally["high cutoff"]+=int(delta>k)
        tally["full"]+=int(full)
        tally["nullity witnesses"]+=int(null>0)
    assert all(tally[x]>0 for x in ("aligned","misaligned","high cutoff","full","nullity witnesses"))
    # The positive-density normalization remains bounded for larger k as well.
    for k in range(25):
        assert inv_prob(k,k)>=Fraction(1,4)
    print(dict(tally),"exact weighted probe and Fourier rejection PASS")


if __name__=="__main__":
    main()
