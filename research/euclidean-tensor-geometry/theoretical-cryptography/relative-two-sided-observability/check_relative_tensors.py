"""Independent exact coefficient slicing and base-field examples."""
from collections import defaultdict
from itertools import product
from random import Random


def fold(rows, p):
    a = defaultdict(int)
    for k,c in rows:
        a[k] = (a[k]+c) % p
    return {k:c for k,c in a.items() if c}


def mul(f,g,p):
    return fold(((tuple(x+y for x,y in zip(a,b)),c*d)
                 for a,c in f.items() for b,d in g.items()),p)


def add(*f,p):
    return fold(((a,c) for F in f for a,c in F.items()),p)


def neg(f):
    return {a:-c for a,c in f.items()}


def coord(d,i):
    return {tuple(int(k==i) for k in range(d)):1}


def twisted_tensors():
    # G=Q^2 ⋊ Z with positive diagonal action diag(M,1/N).
    # A=Z^2. AbA has index cosets left first coordinate mod M,
    # right second coordinate mod N; shared output lattice (M Z,N Z).
    rng=Random(7048115)
    panels=nonzero=decoded=0
    for M,N,p in product((2,3,4),(2,3,5),(2,3,7)):
        def side(size):
            ans=[]
            for i in range(size):
                D={}
                for j in range(i,size):
                    # Triangular in the outer coordinate; diagonal monomial.
                    D[j]={ (rng.randrange(-2,3),rng.randrange(-2,3)):1 }
                    if j!=i:
                        D[j]=add(D[j],{(rng.randrange(-2,3),rng.randrange(-2,3)):
                                       rng.randrange(1,p)},p=p)
                ans.append(D)
            return ans
        F=side(M); H=side(N)
        def lift_left(f):
            return {(M*a+i,b):c for i,R in f.items() for (a,b),c in R.items()}
        def lift_right(f):
            return {(a,N*b+j):c for j,R in f.items() for (a,b),c in R.items()}
        for _ in range(11):
            C={(i,j):{(0,0):rng.randrange(p),(1,-1):rng.randrange(p)}
                    for i in range(M) for j in range(N)}
            if _==0:
                C={(i,j):{} for i,j in C}
            # Row-and-column decomposition over the shared Laurent field.
            S=defaultdict(dict)
            for i,j in C:
                for r,f in F[i].items():
                    for t,h in H[j].items():
                        S[r,t]=add(S[r,t],mul(C[i,j],mul(f,h,p),p),p=p)
            via={(M*a+r,N*b+t):c for (r,t),d in S.items() for (a,b),c in d.items()}
            direct=fold((((u+M*v+M*a,N*x+y+N*b),f*h*c)
                         for i,j in C for (a,b),c in C[i,j].items()
                         for (u,x),f in lift_left(F[i]).items()
                         for (v,y),h in lift_right(H[j]).items()),p)
            assert direct==via
            assert bool(via)==any(c%p for t in C.values() for c in t.values())
            decoded+=len(via); nonzero+=bool(via); panels+=1
    # The familiar one-sided twist, independent of the 2D above panels:
    for i,j in product(range(16),repeat=2):
        assert (i+2)+2*j == i+2*(j+1)  # a^2 b = b a
        assert (i+1)+2*j != i+2*(j+1)
    return panels,nonzero,decoded


def symmetric_alias():
    tested=0
    for p in (2,3,5,7,11,31):
        def horner(u,v,w,z):
            d1=add(u,neg(w),p=p)
            d2=add(v,neg(z),p=p)
            return add(mul(d2,d2,p),neg(mul(u,mul(d2,d1,p),p)),
                       mul(v,mul(d1,d1,p),p),p=p)
        u,v,w,z=(coord(4,i) for i in range(4))
        assert horner(u,v,w,z).get((0,2,0,0))==1
        x,y,z=(coord(3,i) for i in range(3))
        assert not horner(add(x,y,p=p),mul(x,y,p),add(x,z,p=p),mul(x,z,p))
        tested+=1
    return tested


if __name__=="__main__":
    print("Twisted double-coset panels / nonzero tensors / folded coordinates:",
          *twisted_tensors())
    print("Symmetric observation cross relation in exact characteristic:",symmetric_alias())
