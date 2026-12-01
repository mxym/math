#!/usr/bin/env python3
"""Exact replay for the centroid and non-radical cubic return theorem."""
from fractions import Fraction as F
from itertools import product
from random import Random


def bits(x):
    while x:
        a=x&-x
        yield a.bit_length()-1
        x ^= a


def dot(x,y):
    return (x&y).bit_count()%2


def null(rows,n):
    piv={}
    for r in rows:
        while r:
            i=r.bit_length()-1
            if i in piv:
                r ^= piv[i]
            else:
                piv[i]=r
                break
    out=[]
    for i in range(n):
        if i in piv:
            continue
        v=1<<i
        for j,w in sorted(piv.items()):
            if dot(w,v):
                v ^= 1<<j
        out.append(v)
    return out


def mul(a,b,n):
    out=0
    for i in range(n):
        row=0
        for j in bits((a>>(i*n)) & ((1<<n)-1)):
            row ^= (b>>(j*n)) & ((1<<n)-1)
        out |= row<<(i*n)
    return out


def c_rank(a,n):
    return n-len(null([(a>>(i*n)) & ((1<<n)-1) for i in range(n)],n))


def pack(xs):
    return sum(x<<i for i,x in enumerate(xs))


def orient(edges,n):
    assert all(len(set(e))==3 for e in edges)
    es={tuple(sorted(e)) for e in edges}
    return [[pack(int(tuple(sorted((i,j,k))) in es) for k in range(n))
             for j in range(n)] for i in range(n)]


def orthogonal_primitive(T):
    n=len(T)
    fixed=lambda row,col: sum(1<<(n*r+col) for r in bits(row))
    cs=[]
    for i,j,k in product(range(n),repeat=3):
        a=fixed(T[j][k],i)
        cs.append(a ^ fixed(T[i][k],j))
        cs.append(a ^ fixed(T[i][j],k))
    B=null(cs,n*n)
    L=[mul(x,x,n)^x for x in B]
    rhs=[pack((x>>i)&1 for x in L) for i in range(n*n)]
    selec=null(rhs,len(B))
    Eb=[]
    for a in selec:
        r=0
        for i in bits(a):
            r ^= B[i]
        Eb.append(r)
    identity=sum(1<<(n*i+i) for i in range(n))
    stack=[identity]
    for e in Eb:
        assert mul(e,e,n)==e
        ns=[]
        for p in stack:
            f=mul(p,e,n)
            if f:
                ns.append(f)
            if p^f:
                ns.append(p^f)
        stack=ns
    assert sum(c_rank(x,n) for x in stack)==n
    return stack


def eval_T(T,x,y,z):
    a=0
    for i in bits(x):
        for j in bits(y):
            a ^= dot(T[i][j],z)
    return a


def transform_tensor(T,cols):
    return [[pack(eval_T(T,x,y,z) for z in cols) for y in cols] for x in cols]


def test_centroid():
    rng=Random(78711)
    for m in (2,3):
        n=3*m
        T=orient([(3*i,3*i+1,3*i+2) for i in range(m)],n)
        for _ in range(9):
            cols=[1<<i for i in range(n)]
            for repeat in range(5*n):
                i,j=rng.sample(range(n),2)
                cols[i] ^= cols[j]
            R=transform_tensor(T,cols)
            assert len(null([r for row in R for r in row],n))==0
            assert sorted(c_rank(v,n) for v in orthogonal_primitive(R)) == [3]*m
    print("18 exact hidden centroid decompositions after dense binary basis changes")


def test_fourier():
    for policy in range(5):
        n=9
        couplings={(1,3),(4,6)}
        if policy>=1: couplings.add((2,8))
        if policy>=2: couplings.add((0,5))
        if policy>=3: couplings.add((1,7))
        if policy>=4: couplings.add((0,8))
        h=lambda x: sum(((x>>i)&(x>>j))&1 for i,j in couplings)%2
        xphi=lambda x: sum(int((x>>(3*j))&7==7) for j in range(3))%2
        want=sum((-1)**(h(x)^xphi(x)) for x in range(1<<n))
        M=[pack(int(tuple(sorted((i,j))) in couplings) for j in range(n)) for i in range(n)]
        rank=n-len(null(M,n))
        coeff=[]
        for f in range(1<<n):
            w=sum((-1)**(h(x)^dot(x,f)) for x in range(1<<n))
            if w:
                coeff.append((f,F(w,1<<n)))
        assert len(coeff)==1<<rank
        ans=F(0)
        for f,w in coeff:
            for j in range(3):
                w*=sum((-1)**(int(x==7)^dot(x,(f>>(3*j))&7)) for x in range(8))
            ans+=w
        assert ans==want
    print("5 exact cross-factor Walsh contractions with physical scale retained")


def unnormalized_h(state,q):
    new=state[:]
    for i,a in enumerate(state):
        j=i^(1<<q)
        if j>i:
            new[i],new[j] = a+state[j], a-state[j]
    return new


def signed_phase(state,mask):
    return [-a if x&mask==mask else a for x,a in enumerate(state)]


def physical_return(m):
    # x,y,compute wires in contiguous m-bit registers, with unnormalized
    # Hadamards accounted back in the final dyadic exponent.
    v=[1]+[0]*((1<<(3*m))-1)
    for i in range(2*m):
        v=unnormalized_h(v,i)
    def tof(s,j):
        s=unnormalized_h(s,2*m+j)
        s=signed_phase(s,(1<<j)|(1<<(m+j))|(1<<(2*m+j)))
        return unnormalized_h(s,2*m+j)
    for i in range(m):
        v=tof(v,i)
    for i in range(m):
        mask=(1<<(2*m+i))|(1<<(m+(i+1)%m))
        v=signed_phase(v,mask)
        v=signed_phase(v,mask|(1<<i))
    v=signed_phase(v,3)
    for i in range(m):
        v=tof(v,i)
    for i in range(2*m):
        v=unnormalized_h(v,i)
    return F(v[0],1<<(4*m))


def split_gate_fibre(m):
    mask=(1<<m)-1
    for x,y in product(range(1<<m),repeat=2):
        h=(x&1)&((x>>1)&1)
        e=x&y
        rot=(y>>1)|((y&1)<<(m-1))
        ell=(x^mask)&rot
        assert dot(e,ell)==0
        if m<=3:
            direct=sum((-1)**(h^dot(v,u^e)^dot(u,ell))
                       for v,u in product(range(1<<m),repeat=2))
            assert direct==((-1)**h)*(1<<m)
    return True


def test_connected():
    for m in (3,4,5):
        n=4*m
        triples = [(2*m+i,i,m+i) for i in range(m)] + [
                   (3*m+i,i,m+(i+1)%m) for i in range(m)]
        T=orient(triples,n)
        assert len(null([r for row in T for r in row],n))==0
        assert len(orthogonal_primitive(T))==1
        ranks=[n-len(null(row,n)) for row in T]
        assert ranks==[4]*(2*m)+[2]*(2*m)
        assert split_gate_fibre(m)
        assert physical_return(m)==F(1,2)
    print("3 exact native connected returns, radical and centroid tests, and conditional Gaussian fibres")


if __name__=="__main__":
    test_centroid()
    test_fourier()
    test_connected()
