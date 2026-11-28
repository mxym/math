#!/usr/bin/env python3
"""Exact finite-field checks of inverse-cube rigidity and cubic Gold Walsh spectra."""
from itertools import combinations, product
from collections import Counter

MODS=(0,0x3,0x7,0xb,0x13,0x25,0x43,0x83,0x11d,0x211)

def field(n):
    q=1<<n
    p=MODS[n]
    def mul(x,y):
        z=0
        while y:
            if y&1:
                z^=x
            y>>=1
            x<<=1
            if x&q:
                x^=p
        return z
    def pw(x,a):
        z=1
        while a:
            if a&1:
                z=mul(z,x)
            a>>=1
            x=mul(x,x)
        return z
    def trace(x):
        y=0
        for _ in range(n):
            y^=x
            x=mul(x,x)
        assert y in (0,1)
        return y
    assert all(pw(x,q-1)==1 for x in range(1,q))
    return q,mul,pw,trace

def span(basis):
    vs=[0]
    for p in basis:
        vs += [v^p for v in vs]
    return vs

def spaces(n,m):
    ids=range(n)
    for pivs in combinations(ids,m):
        freedoms=tuple((i,j) for i,p in enumerate(pivs) for j in range(p+1,n) if j not in pivs)
        for code in range(1<<len(freedoms)):
            b=[1<<p for p in pivs]
            for k,(i,j) in enumerate(freedoms):
                if code>>k&1:
                    b[i]^=1<<j
            yield b

def coordinates(vs,m):
    pairs={}
    b=[]
    xs=[0]
    for z in sorted(vs):
        if z in pairs or z==0:
            continue
        k=len(b)
        if not b:
            pairs[0]=0
        for v in xs:
            pairs[v^z]=pairs[v]^(1<<k)
        xs += [v^z for v in xs]
        b.append(z)
        if len(b)==m:
            break
    return pairs

def rank_masks(rows):
    bas={}
    for ii in rows:
        x=ii
        while x:
            p=x.bit_length()-1
            if p not in bas:
                bas[p]=x
                break
            x ^= bas[p]
    return len(bas)

def rhs_lifts(image,dim,odd):
    bc=coordinates(image,dim)
    rows=[]
    for x in range(1,1<<dim):
        yy=bc[image[x]]
        mask=sum((yy if x>>k&1 else 0)<<(dim*k) for k in range(dim))
        rows.append(mask)
    rank=rank_masks(rows)
    if not odd and rank_masks(x^(1<<(dim*dim)) for x in rows)>rank:
        return 0
    return 1<<(dim*dim-rank)

def spectrum_formula(n):
    q=1<<n
    d={0:1,1:q-1}
    if n%3==0:
        d[2]=2*(q-1)
    if n%2:
        for m in range(3,n+1,2):
            if n%m==0:
                d[m]=(q-1)//((1<<m)-1)*(1<<m)
    return d

def expected_spaces(n,m):
    q=1<<n
    if m==0:
        return 1
    if m in (1,2):
        return q-1 if m==1 or n%3==0 else 0
    return (q-1)//((1<<m)-1) if m%2 and n%m==0 else 0

def test_subspace_classification(n):
    q,mul,pw,tr=field(n)
    negcube=[0]+[pw(x,(-3)%(q-1)) for x in range(1,q)]
    compat=Counter()
    lifts=Counter({0:1})
    visited=0
    for m in range(1,n+1):
        if m==2 and n%3==0:
            line={a for a in range(q) if pw(a,8)==a and a^pw(a,2)^pw(a,4)==0}
        elif m%2 and n%m==0:
            line={a for a in range(q) if pw(a,1<<m)==a}
        else:
            line=None
        special=set(frozenset(mul(a,x) for x in line) for a in range(1,q)) if line else set()
        assert len(special)==expected_spaces(n,m)
        for basis in spaces(n,m):
            P=span(basis)
            b=[negcube[x] for x in P]
            B=set(b)
            good=len(B)==len(P)
            if good:
                # Compare with elimination via a canonical basis, not pair sampling.
                bc=coordinates(B,m)
                good=set(bc)==B
            assert good==(bool(special) and frozenset(P) in special), (n,m,basis)
            visited+=1
            if good:
                compat[m]+=1
                z=rhs_lifts(b,m,n%2)
                if z:
                    lifts[m]+=z
    assert dict(lifts)==spectrum_formula(n), (n,lifts,spectrum_formula(n))
    return visited,dict(compat),dict(lifts)

def fwht(v):
    v=v[:]; h=1
    while h<len(v):
        for i in range(0,len(v),2*h):
            for j in range(i,i+h):
                v[j],v[j+h]=v[j]+v[j+h],v[j]-v[j+h]
        h*=2
    return v

def test_raw_walsh(n):
    q,mul,pw,tr=field(n)
    cubes=[pw(x,3) for x in range(q)]
    # Use the trace form to map the algebraic first coordinate to Walsh character indices.
    chars=[sum(tr(mul(a,1<<i))<<i for i in range(n)) for a in range(q)]
    assert len(set(chars))==q
    zero={0}
    for b in range(q):
        W=fwht([(-1)**tr(mul(b,f)) for f in cubes])
        zero.update(a+(b<<n) for a in range(q) if not W[chars[a]])
    got=Counter()
    visits=0
    for basis in spaces(2*n,n):
        V=span(basis)
        if all(x in zero for x in V):
            got[len({x>>n for x in V}).bit_length()-1]+=1
        visits+=1
    assert dict(got)==spectrum_formula(n)
    return visits,dict(got)

def orbit(m,e):
    M=(1<<m)-1
    return {(e<<j)%M for j in range(m)}

def check_orbits():
    tests=0
    for m in range(3,100,2):
        cos=[orbit(m,(1<<j)-3) for j in range(m)]
        assert cos[0]==cos[1]
        for j in range(m):
            assert len(cos[j])==m and 0 not in cos[j]
            for i in range(j):
                assert bool(cos[i]&cos[j])==(i==0 and j==1)
                tests+=1
    return tests

def test_even_base(s,n):
    q=1<<s
    Q,mul,pw,tr=field(s*n)
    k=tuple(x for x in range(Q) if pw(x,q)==x)
    assert len(k)==q
    table=[[mul(a,x) for x in range(Q)] for a in range(Q)]
    coords={0}
    basis=[]
    for x in range(1,Q):
        if x not in coords:
            basis.append(x)
            coords={u^table[a][x] for u in coords for a in k}
    assert len(basis)==n and len(coords)==Q
    neg=[0]+[pw(x,(-(q+1))%(Q-1)) for x in range(1,Q)]
    histogram={}
    visits=0
    for m in range(1,n+1):
        model=None
        if m==2 and n%3==0:
            model={x for x in range(Q) if pw(x,q**3)==x and x^pw(x,q)^pw(x,q*q)==0}
        elif m%2 and n%m==0:
            model={x for x in range(Q) if pw(x,q**m)==x}
        admissible={frozenset(table[a][x] for x in model) for a in range(1,Q)} if model else set()
        count=0
        for pivs in combinations(range(n),m):
            freedoms=tuple((i,j) for i,p in enumerate(pivs) for j in range(p+1,n) if j not in pivs)
            for coeffs in product(k,repeat=len(freedoms)):
                rows=[basis[p] for p in pivs]
                for (i,j),a in zip(freedoms,coeffs):
                    rows[i]^=table[a][basis[j]]
                P={0}
                for r in rows:
                    P={x^table[a][r] for x in P for a in k}
                image={neg[x] for x in P}
                yes=len(image)==q**m and all(x^y in image for x in image for y in image)
                # The image is closed under k-scalings by the exponent -2 on k*.
                assert yes==(frozenset(P) in admissible), (q,n,m)
                count+=yes
                visits+=1
        histogram[m]=count
    return visits,histogram

if __name__=='__main__':
    print('PASS cyclotomic exponent orbit separation:',check_orbits(),flush=True)
    for n in range(1,9):
        print('PASS all inverse-cube images and lift ranks, n=',n,test_subspace_classification(n),flush=True)
    for n in range(1,5):
        print('PASS direct Walsh zero-subspace enumeration, n=',n,test_raw_walsh(n),flush=True)
    for s,nmax in ((2,4),(3,3)):
        for n in range(1,nmax+1):
            print('PASS all base-field subspaces, q,n=',1<<s,n,test_even_base(s,n),flush=True)
