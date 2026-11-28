"""Check subfield lines and full graph charts, including nilpotents and noncommutativity."""
from itertools import product


def subfield_charts():
    # GF(4) = GF(2)[a]/(a^2+a+1), represented in the polynomial basis.
    def mul(x,y):
        z=(x if y&1 else 0)^((x<<1) if y&2 else 0)
        return z^7 if z&4 else z

    F=set(range(4))
    B={0,1}
    cases=tests=0
    for groups,expect in (((F,),F),((B,),B),((F,B),B),((B,{0}),B)):
        good=[]
        for slope in range(4):
            meet=[sum(mul(slope,x) in H for x in H) for H in groups]
            if meet==[len(H) for H in groups]:
                good.append(slope)
            tests+=1
        assert set(good)==expect
        cases+=1
    return cases,tests


def fn(rows,x):
    return sum(((r&x).bit_count()%2)<<i for i,r in enumerate(rows))


def mat(n,f):
    return tuple(sum(((f(1<<j)>>i)&1)<<j for j in range(n)) for i in range(n))


def commutes(a,b,n):
    return all(fn(a,fn(b,1<<i))==fn(b,fn(a,1<<i)) for i in range(n))


def upper_product(a,b):
    # e11, e12, e22 coefficient bits for upper triangular 2x2 matrices.
    x,y,z=((a>>i)&1 for i in range(3))
    u,v,w=((b>>i)&1 for i in range(3))
    return (x*u)|(((x*v)^(y*w))<<1)|((z*w)<<2)


def chart(n,mul,noncommutative):
    q=1<<n
    T=[mat(n,lambda x:mul(x,1<<i)) for i in range(n)]
    left={mat(n,lambda x:mul(a,x)) for a in range(q)}
    cc={M for M in product(range(q),repeat=n) if all(commutes(M,t,n) for t in T)}
    assert cc==left
    assert any(not commutes(a,b,n) for a in cc for b in cc)==noncommutative
    if n<=2:
        # Exhaust every map on W=V⊕V, not only block-diagonal matrices.
        ax={x for x in range(q)}
        ay={y<<n for y in range(q)}
        diag={x|(x<<n) for x in range(q)}
        graphs=[{x|(fn(t,x)<<n) for x in range(q)} for t in T]
        H=[ax,ay,diag,*graphs]
        theory={tuple(M)+tuple(z<<n for z in M) for M in cc}
        actual=set()
        N=1<<(2*n)
        for s in product(range(N),repeat=2*n):
            if all(all(fn(s,u) in h for u in h) for h in H):
                actual.add(s)
        assert actual==theory and len(actual)==q
        # Check group-intersection factors as well for chart survivors and a bad map.
        for s in actual:
            assert all(sum(fn(s,u) in hh for u in hh)==len(hh) for hh in H)
        bad=next(s for s in product(range(N),repeat=2*n) if s not in actual)
        assert any(sum(fn(bad,u) in hh for u in hh)<len(hh) for hh in H)
        return N**(2*n),q
    return q**n,q


if __name__=="__main__":
    print("subfield panels / scalar graph checks:",*subfield_charts())
    # Dual numbers over F2.
    dual=lambda a,b:(a&b&1)|((((a&1)&(b>>1))^((a>>1)&(b&1)))<<1)
    print("dual-number chart / noncommutative commutant:",chart(2,dual,False),chart(3,upper_product,True))
