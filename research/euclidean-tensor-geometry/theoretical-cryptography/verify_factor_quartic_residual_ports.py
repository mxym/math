#!/usr/bin/env python3
"""Exact finite checks of the quartic Gaussian-residual note."""
from fractions import Fraction as F
from itertools import product, combinations
from random import Random


def dot(a,b):
    return (a&b).bit_count()%2


def rank(rows):
    piv={}
    for x in rows:
        while x:
            i=x.bit_length()-1
            if i not in piv:
                piv[i]=x
                break
            x ^= piv[i]
    return len(piv)


def additive_span(gens):
    d={0}
    for x in gens:
        d |= {y^x for y in d}
    return d


def quartic_fourier():
    rng=Random(193)
    q=lambda v: dot(v&15,v>>4)
    for trial in range(22):
        n=5
        coeff=[rng.randrange(256) for i,j in combinations(range(n),2)]
        if trial%3==0:
            coeff=[v&15 for v in coeff]
        if trial%3==1:
            coeff=[(v&3)|((v>>2&3)<<4) for v in coeff]
        U=sorted(additive_span(coeff))
        pairs=list(combinations(range(n),2))
        def w(a):
            b=0
            for c,(i,j) in zip(coeff,pairs):
                if a>>i&1 and a>>j&1:
                    b ^= c
            return b
        phase=lambda a: ((a&3)==3)^((a&17)==17)
        pairing=lambda a,b: q(a^b)^q(a)^q(b)
        rho=rank([sum(pairing(u,v)<<i for i,v in enumerate(coeff)) for u in coeff])
        coeffs={}
        for z in range(256):
            character=tuple(dot(u,z) for u in U)
            if character not in coeffs:
                coeffs[character]=(z,F(sum((-1)**(q(u)^dot(u,z)) for u in U),len(U)))
        assert sum(c!=0 for z,c in coeffs.values())==1<<rho
        a=sum((-1)**(phase(x)^q(w(x))) for x in range(1<<n))
        b=sum(c*sum((-1)**(phase(x)^dot(z,w(x))) for x in range(1<<n))
              for z,c in coeffs.values() if c)
        assert a==b
    print("22 exact quadratic-image ranks and quartic Fourier reductions")


def hr(vec,j):
    out=vec[:]
    for x,v in enumerate(vec):
        y=x^(1<<j)
        if x<y:
            out[x],out[y]=v+vec[y],v-vec[y]
    return out


def phase(vec,mask):
    return [-v if (x&mask)==mask else v for x,v in enumerate(vec)]


def copy_or_set(vec,z,src):
    vec=hr(vec,z)
    vec=phase(vec,(1<<z) | (0 if src is None else 1<<src))
    return hr(vec,z)


def gadget_natively(d,srcstate):
    n=d+5
    vec=[0]*(1<<n)
    vec[srcstate]=1
    zs=list(range(d,d+4))
    controls=[j if j<d else None for j in range(4)]
    for z,s in zip(zs,controls):
        vec=copy_or_set(vec,z,s)
    a=d+4
    v=hr(vec,a)
    v=phase(v,(1<<a)|(1<<zs[0])|(1<<zs[1]))
    v=hr(v,a)
    v=phase(v,(1<<a)|(1<<zs[2])|(1<<zs[3]))
    v=hr(v,a)
    v=phase(v,(1<<a)|(1<<zs[0])|(1<<zs[1]))
    v=hr(v,a)
    for z,s in reversed(list(zip(zs,controls))):
        v=copy_or_set(v,z,s)
    # Exactly 20 Hadamards, all matrices above unnormalized.
    answer=(-1 if srcstate==((1<<d)-1) else 1) * (1<<10)
    assert v[srcstate]==answer
    assert not any(a for i,a in enumerate(v) if i!=srcstate)


def gadget_chart(d,srcstate):
    s=srcstate | (((1<<(4-d))-1)<<d)
    after=before=0
    for z,w in product(range(16),repeat=2):
        copy=dot(w,z^s)
        mon=int(z==15)
        after+=(-1)**(copy^mon)
        g=int((z&3)==3)
        b=int((z&12)==12)
        for v,u in product(range(2),repeat=2):
            before+=(-1)**(copy^(v&(u^g))^(u&b))
    p=F(after,16)
    assert F(before,32)==p
    assert p==(-1 if srcstate==((1<<d)-1) else 1)


def native_and_forests():
    for d in (1,2,3):
        for x in range(1<<d):
            gadget_chart(d,x)
            gadget_natively(d,x)
    # Independent three-wire example with interleaved source layers and
    # gates placed on repeated wires. Reed-Muller/ANF support is explicit.
    word=[(0,),(1,2),(0,1,2),(2,),(1,)]
    n=3
    edges=[]
    pos=[None]*n
    count=0
    def newH(j,terminal=False):
        nonlocal count
        w=None if terminal else count
        if not terminal:
            count+=1
        if pos[j] is not None and w is not None:
            edges.append((pos[j],w))
        pos[j]=w
    quartets=[]
    linear=set()
    for g in word:
        root=[]
        for j in g:
            newH(j)
            newH(j)
            root.append(pos[j])
        for j in range(4):
            w,z=count,count+1
            count+=2
            quartets.extend([z])
            edges.append((w,z))
            if j<len(root):
                edges.append((root[j],w))
            else:
                linear.add(w)
    for j in range(n):
        newH(j)
        newH(j,True)
    nbr=[set() for i in range(count)]
    for i,j in edges:
        nbr[i].add(j)
        nbr[j].add(i)
    assert max(map(len,nbr))<=3
    seen=set()
    for r in range(count):
        if r in seen: continue
        stack=[(r,None)]
        while stack:
            i,p=stack.pop()
            assert i not in seen
            seen.add(i)
            stack.extend((j,i) for j in nbr[i] if j!=p)
    assert len(set(quartets))==4*len(word)
    assert max(len(ngh)+(i in quartets)+(i in linear)
               for i,ngh in enumerate(nbr))<=3
    print("14 exact native/post-Gaussian quartic gadgets and rail-forest incidence checks")


def check_projected_ports():
    # Use two local nonlinear cubic signs (two 3-bit ports) in the projected
    # lemma. Sample nonlocal constraints and cross quadratic terms; compare
    # double Fourier expansion with the constrained Boolean sum.
    rng=Random(463)
    n=6
    fl=lambda z: int(z&7==7)^int(z>>3==7)
    for _ in range(18):
        check=[rng.randrange(1,1<<n) for _ in range(2)]
        if rank(check)<2:
            continue
        rhs=rng.randrange(4)
        edges={e for e in product(range(3),range(3,6)) if rng.random()<.5}
        q=lambda z: sum(((z>>i)&(z>>j))&1 for i,j in edges)%2
        s=0
        for z in range(1<<n):
            bits=dot(z,check[0])+(dot(z,check[1])<<1)
            if bits==rhs:
                s+=(-1)**(q(z)^fl(z))
        coeff=[]
        for a in range(1<<n):
            c=F(sum((-1)**(q(z)^dot(a,z)) for z in range(1<<n)),1<<n)
            if c:
                coeff.append((a,c))
        M=[sum(1<<j for j in range(n) if tuple(sorted((i,j))) in edges)
           for i in range(n)]
        assert len(coeff)==1<<rank(M)
        res=F(0)
        for eta in range(4):
            ell=(check[0] if eta&1 else 0) ^ (check[1] if eta&2 else 0)
            for a,c in coeff:
                par=a^ell
                left=sum((-1)**(int(x==7)^dot(x,par&7)) for x in range(8))
                rite=sum((-1)**(int(y==7)^dot(y,par>>3)) for y in range(8))
                res+=c*left*rite*(-1)**dot(eta,rhs)/4
        assert res==s
    print("exact projected constraint/cross-polar contractions on small ports")


if __name__=="__main__":
    quartic_fourier()
    native_and_forests()
    check_projected_ports()
