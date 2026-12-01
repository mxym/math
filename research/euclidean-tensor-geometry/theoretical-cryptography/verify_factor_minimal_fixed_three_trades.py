"""Exact minimal fixed-three obstruction.  Uses only Python's standard library."""
from itertools import combinations
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Run without -O")

WIDTH, N = 9, 512
TRIPLES = [
    [(3*r,3*r+1,3*r+2) for r in range(3)],
    [(c,c+3,c+6) for c in range(3)],
    [tuple(3*r+(j-r)%3 for r in range(3)) for j in range(3)] ]


def mask(t):
    return sum(1<<j for j in t)


def as_bank(B):
    return tuple(sorted(map(mask,B)))


ROW,COL,DIAG=map(as_bank,TRIPLES)


def perm(x, wire):
    return sum(1<<wire[j] for j in range(WIDTH) if x>>j&1)


def relabel_bank(B, wire):
    return tuple(sorted(perm(t,wire) for t in B))


def relabel_trade(A, wire):
    return tuple(sorted(relabel_bank(B,wire) for B in A))


def all_trades():
    f=set()
    for S in combinations(range(WIDTH),6):
        p=[]
        for a,b in combinations(S[1:],2):
            t=mask((S[0],a,b))
            p.append(tuple(sorted((t,mask(S)^t))))
        f.update(tuple(sorted((a,b))) for a,b in combinations(p,2))
    assert len(f)==3780
    return f


def orbit_representatives(F):
    # These 18 permutations preserve each of the three matchings separately.
    S=[tuple(3*((a*i+b)%3)+(a*j+c)%3 for i in range(3) for j in range(3))
       for a in [1,2] for b in range(3) for c in range(3)]
    assert len(set(S))==18
    for R in S:
        assert all(relabel_bank(B,R)==B for B in (ROW,COL,DIAG))
    pending=F.copy()
    result=[]
    while pending:
        x=min(pending)
        orbit={relabel_trade(x,R) for R in S}
        assert orbit<=pending
        pending-=orbit
        result.append((x,len(orbit)))
    assert sum(k for _,k in result)==len(F)
    # This permutation takes the entire ordered period to its cyclic shift.
    C=tuple(3*((-i-j)%3)+i for i in range(3) for j in range(3))
    assert [relabel_bank(B,C) for B in (ROW,COL,DIAG)]==[COL,DIAG,ROW]
    return result


def raw_walsh(v):
    v=v[:]
    h=1
    while h<N:
        for a in range(0,N,2*h):
            for i in range(a,a+h):
                x,y=v[i],v[i+h]
                v[i],v[i+h]=x+y,x-y
        h*=2
    return v


def literal_walsh(v):
    return [sum((-1)**(i&j).bit_count()*u for j,u in enumerate(v)) for i in range(N)]


def phase(B):
    return [(-1)**sum(i&t==t for t in B) for i in range(N)]


def hadamard_sign_product(d,v):
    return [a*b for a,b in zip(d,v)]


def witnesses(reps, use_raw=raw_walsh):
    """Measured squared commutator norm on |0^9>, scaled as exact Fractions."""
    D=list(map(phase,(ROW,COL,DIAG)))
    def T(v):
        for f in D:
            v=use_raw(hadamard_sign_product(f,v))
        return v
    def LT(r,v):
        for f in reversed(D[:r]):
            v=hadamard_sign_product(f,use_raw(v))
        return v
    e0=[1]+[0]*(N-1)
    Te0=T(e0)
    data={}
    for A,_ in reps:
        s=phase(A[0]+A[1])
        for xbasis in range(2):
            def V(v):
                if xbasis:
                    return use_raw(hadamard_sign_product(s,use_raw(v)))
                return hadamard_sign_product(s,v)
            VTe0,Ve0=V(Te0),V(e0)
            for r in range(3):
                w=LT(r,VTe0)
                t=T(LT(r,Ve0))
                value=Fraction(sum((a-b)**2 for a,b in zip(w,t)),N**(3+r+2*xbasis))
                k=(r,xbasis)
                if k not in data or value<data[k][0]:
                    data[k]=(value,A)
    return data


def verify(fast=True):
    F=all_trades()
    reps=orbit_representatives(F) if fast else [(x,1) for x in sorted(F)]
    assert len(orbit_representatives(F))==228
    table=witnesses(reps)
    target=[(Fraction(167,256),Fraction(11,16)),(Fraction(285,256),Fraction(39,32)),
            (Fraction(285,256),Fraction(73,64))]
    for r in range(3):
        assert tuple(table[r,x][0] for x in range(2))==target[r]
    proof_minima=list({A for x,A in table.values()})
    cross=witnesses([(A,1) for A in proof_minima],literal_walsh)
    assert all(cross[k][0]==table[k][0] for k in table)
    print("trades:",len(F),"orbit representatives:",len(reps),"all start phases by relabeling")
    print("minimum squared commutator norm by leftover length and Z/X axis:",target)
    print("independent literal Walsh at all attaining representatives:",len(proof_minima))
    print("uniform distance at least sqrt(167)/32 > 0.4 for this whole trade class")


if __name__=="__main__":
    verify()
