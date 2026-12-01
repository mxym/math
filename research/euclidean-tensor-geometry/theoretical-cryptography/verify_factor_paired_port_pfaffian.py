"""Exact certificates for the local paired-port Pfaffian screen."""
from itertools import combinations,permutations
from fractions import Fraction as F
from random import Random
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Use ordinary Python without -O")


def bits(mask):
    return [i for i in range(mask.bit_length()) if mask>>i&1]


def put_pair(order):
    at={a:i for i,a in enumerate(order)}
    return [tuple(sorted((at[2*j],at[2*j+1]))) for j in range(len(order)//2)]


def crosses(p,q):
    a,b=p
    c,d=q
    return a<c<b<d or c<a<d<b


def support_pair(x,E):
    return sum((1<<a)|(1<<b) for j,(a,b) in enumerate(E) if x>>j&1)


def signature(E,phase,flip=0,scale=None):
    n=2*len(E)
    out=[0]*(1<<n)
    for x in range(1<<len(E)):
        v=support_pair(x,E)^flip
        c=phase(x)
        if scale:
            for j in bits(v):
                c*=scale[j]
        out[v]=c
    return out


def pf_chart(T):
    d=(len(T)-1).bit_length()
    @lru_cache(None)
    def pf(m):
        if not m:
            return F(1)
        s=bits(m)
        if len(s)%2:
            return F(0)
        u=s[0]
        return sum((-1)**(j+1)*F(T[(1<<u)|(1<<v)],T[0])*pf(m^(1<<u)^(1<<v))
                   for j,v in enumerate(s[1:],1))
    return [T[0]*pf(m) for m in range(1<<d)]


def mgi(T,a,b):
    return sum((-1)**(j+1)*T[a^(1<<p)]*T[b^(1<<p)]
               for j,p in enumerate(bits(a^b)))


def pair_subphase(E,x):
    return (-1)**sum(crosses(E[i],E[j]) for i,j in combinations(bits(x),2))


def cubic(x):
    return -1 if x==7 else 1


def verify():
    r=Random(2026120106)
    # Multiplicative mixed derivative catches every possible nontrivial parity shift.
    shift_count=0
    for m in (3,6,9):
        def f(x):
            return (-1)**sum((x>>j)&7==7 for j in range(0,m,3))
        for s in range(1,1<<m):
            j=bits(s)[0]
            q=[k for k in range(3*(j//3),3*(j//3)+3) if k!=j]
            d=lambda x:f(x)*f(x^s)
            assert d(0)*d((1<<q[0])|(1<<q[1]))==-d(1<<q[0])*d(1<<q[1])
            shift_count+=1
    tested=0
    for order in permutations(range(6)):
        E=put_pair(order)
        # The genuine cubic admits no fixed port order, even before scales.
        T=signature(E,cubic)
        D=pf_chart(T)
        B=min((i for i in range(64) if T[i]!=D[i]),key=int.bit_count)
        l=B & -B
        a,b=l,B^l
        assert mgi(T,a,b)
        e=r.randrange(64)
        u=[r.choice([-3,-2,-1,1,2,4]) for _ in range(6)]
        flip_T=signature(E,cubic,e,u)
        assert mgi(flip_T,a^e,b^e)
        # Positive control: pair-crossing quadratics are single Pfaffian charts.
        G=signature(E,lambda x:pair_subphase(E,x))
        assert pf_chart(G)==G and not mgi(G,a,b)
        tested+=1
    for _ in range(20):
        P=list(range(8))
        r.shuffle(P)
        E=put_pair(P)
        K=signature(E,lambda x:pair_subphase(E,x))
        assert pf_chart(K)==K
    print("exact cubic parity-shift obstructions (3,6,9 variables):",shift_count)
    print("all CCZ port orders, nonzero identity witnesses and positive crossing controls:",tested)
    print("No benchmark, scalar estimate or approximate orbit claim.")


if __name__=="__main__":
    verify()
