#!/usr/bin/env python3
"""Exact short-code replay of masked teleportation and wire-prefix claims."""
from itertools import combinations, product
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")


def mul(x,y,p):
    z=0
    a=p.bit_length()-1
    while y:
        if y&1:
            z^=x
        y>>=1
        x<<=1
        if x>>a:
            x^=p
    return z


def trace(x,p):
    z=0
    for _ in range(p.bit_length()-1):
        z^=x
        x=mul(x,x,p)
    assert z in (0,1)
    return z


def dot(x,y):
    return (x&y).bit_count()&1


def rank(v):
    r={}
    for x in v:
        while x:
            j=x.bit_length()-1
            if j not in r:
                r[j]=x
                break
            x^=r[j]
    return len(r)


def css(p):
    a=p.bit_length()-1
    q=1<<a
    n=a*(q-1)
    primal=[1<<j for j in range(a)]
    dual=[next(y for y in range(q)
               if tuple(trace(mul(x,y,p),p) for x in primal)==tuple(int(j==i) for i in range(a)))
          for j in range(a)]
    def exp(v,basis):
        base_table=[next(sum(bit<<j for j,bit in enumerate(c))
                         for c in product((0,1),repeat=a)
                         if sum_e(basis,c)==v0) for v0 in range(q)]
        return sum(base_table[b]<<(a*i) for i,b in enumerate(v))
    def evaluate(c):
        def horner(t):
            r=0
            for w in reversed(c):
                r=mul(r,t,p)^w
            return r
        return tuple(horner(t) for t in range(1,q))
    dx,dz,cx,cz={}, {}, set(), set()
    for c in product(range(q),repeat=q//2):
        v=evaluate(c)
        x,z=exp(v,primal),exp(v,dual)
        assert x not in dx and z not in dz
        dx[x]=c[0]
        dz[z]=sum(trace(mul(t,c[0],p),p)<<j for j,t in enumerate(primal))
        if c[0]==0:
            cx.add(x); cz.add(z)
        if any(c):
            assert sum(map(bool,v))>=q//2
    assert rank(cx)==rank(cz)==n-a*len(range(q//2))
    assert rank(dx)==rank(dz)==a*(q//2)
    assert set(dx)=={v for v in dx if not any(dot(v,w) for w in cz)}
    assert set(dz)=={v for v in dz if not any(dot(v,w) for w in cx)}
    assert all(x.bit_count()>=q//2 for x in (dx.keys()|dz.keys()) if x)
    E=[{x for x in dx if dx[x]==u} for u in range(q)]
    assert all(len(row)==len(cx) for row in E)
    return n, q, dx, dz, cx, cz, E


def sum_e(basis, bits):
    z=0
    for u,b in zip(basis,bits):
        if b:
            z^=u
    return z


def check_bell_and_t():
    n,q,dx,dz,cx,cz,E=css(7)
    N=1<<n
    good=0
    # Compress every physical Pauli using the actual superpositions, with no
    # normalizer formula in the computation of the signed numerators.
    logical=set()
    for x,z in product(range(N),repeat=2):
        output_rows=tuple(tuple(sum((1-2*dot(w,z)) for w in src if (w^x) in dst)
                                for dst in E) for src in E)
        if x not in dx or z not in dz:
            assert all(not any(row) for row in output_rows)
            continue
        X,Z=dx[x],dz[z]
        good+=1
        assert output_rows==tuple(tuple((1-2*dot(u,Z))*len(cx) if v==u^X else 0
                                        for v in range(q)) for u in range(q))
        logical.add((X,Z))
    assert good==1<<(n+q.bit_length()-1) and len(logical)==q*q
    # Check T followed by the claimed Pauli then S^b on bit zero.  Compare
    # cyclotomic exponents modulo 8 for every logical basis vector.
    t_products=0
    for X,Z in logical:
        b=X&1
        for U,V in logical:
            # Second Bell gate implements S^b with byproduct X^U Z^V.
            # Its conjugate by S is, up to phase, X^U Z^(V^b*U_0).
            expected=[]
            for j in range(q):
                i=j^X
                s=4*dot(j,Z)+(i&1)    # T P
                s+=4*dot(j,Z)         # P^dagger: X 1st then Z
                y=j^U
                s+=4*dot(j,V)+2*b*(y&1)
                s+=4*dot(y,V^(b*(U&1)))  # second Pauli correction
                expected.append((s-(j&1))%8)
            assert len(set(expected))==1
            t_products+=1
    print("Bell labels 4096, allowed=%d, exact T/two-Bell corrections=%d" %(good,t_products))


def check_triples():
    n,q,dx,dz,cx,cz,_=css(11)
    k=q//2-1
    mask=(1<<n)-1
    rng=Random(724922)
    # The raw Bell transcript is uniform on D_X times D_Z.  Check every
    # small projection directly by an independent binary rank computation.
    X=[v for v in dx if v]
    Z=[v<<n for v in dz if v]
    # Replace big lists with a basis for actual projections.
    def basis(v):
        b=[]
        for x in v:
            if rank(b+[x])>len(b):
                b.append(x)
        return b
    D=basis(X)+basis(Z)
    subsets=[ss for s in range(1,k+1) for ss in combinations(range(2*n),s)]
    for ss in subsets:
        a=sum(1<<i for i in ss)
        assert rank(x&a for x in D)==len(ss)
    # Every supported (partial) two-wire tile has one coordinate per block.
    # Independently check actual Pauli pullbacks through mixed Bell prefixes.
    checked=0
    for step in ([0]*n,[1]*n,[2]*n,[4]*n,
                 [rng.randrange(5) for _ in range(n)]):
        for ss in subsets:
            x=z=0
            for i in ss:
                Pauli=rng.randrange(1,4)
                x|=(Pauli&1)<<i
                z|=(Pauli>>1)<<i
            corners={i%n for i in ss}
            for i in corners:
                j=i+n
                if (step[i]>=3 and (x>>i)&1) or (step[i]>=4 and (x>>j)&1):
                    break   # adjoint dephasing killed an X or Y
                if step[i]>=2 and (((x^z)>>i)&1):
                    x^=1<<i; z^=1<<i
                if step[i]>=1:
                    x^=((x>>i)&1)<<j
                    z^=((z>>j)&1)<<i
            else:
                assert x or z
                assert ((x|z)&mask).bit_count()<=len(ss)
                assert ((x|z)>>n).bit_count()<=len(ss)
                assert x&mask not in dx or x>>n not in dx or z&mask not in dz or z>>n not in dz
            checked+=1
    print("Raw record projections=%d, intermediate Pauli pullbacks=%d" %(len(subsets),checked))


if __name__=="__main__":
    check_bell_and_t()
    check_triples()
    print("PASS")
