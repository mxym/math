#!/usr/bin/env python3
"""Generated finite fixtures for the submodule incidence cone and exact law equality."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm
from random import Random


def module_submodules(points, zero, add, scalars):
    cyclic={x:frozenset(a(x) for a in scalars) for x in points}
    spans={frozenset((zero,))}
    todo=list(spans)
    while todo:
        H=todo.pop()
        for x in points:
            if x in H:
                continue
            K=frozenset(add(y,z) for y in H for z in cyclic[x])
            if K not in spans:
                spans.add(K)
                todo.append(K)
    return spans,set(cyclic.values())


def saturation_check(spans, zero, maps, expected_nonextreme):
    results=[0,0]
    for H in spans:
        if len(H)==1:
            continue
        proper=[]
        for K in spans:
            if len(K)==1 or not K<H:
                continue
            if all(all(f(x) not in K or f(x)==zero for f in maps) for x in H-K):
                proper.append(K)
        if expected_nonextreme(H):
            lines=[K for K in proper if not any(len(L)>1 and L<K for L in spans)]
            assert all(sum(x in L for L in lines)==1 for x in H-{zero})
            results[1]+=1
        else:
            assert set().union(*proper) < H and (H-{zero})-set().union(*proper)
            results[0]+=1
    return results


def group(mods):
    ps=list(product(*(range(p) for p in mods)))
    zero=(0,)*len(mods)
    add=lambda x,y:tuple((a+b)%n for a,b,n in zip(x,y,mods))
    exp=lcm(*mods)
    scales=[lambda x,a=a:tuple(a*y%n for y,n in zip(x,mods)) for a in range(exp)]
    H,C=module_submodules(ps,zero,add,scales)
    return ps,zero,add,scales,H,C


def order(x, mods):
    return lcm(*(n//gcd(n,y) for n,y in zip(mods,x)))


def finite_group_geometry():
    cases=0
    local=0
    for m in ((2,2),(3,3),(4,2),(4,4),(8,2),(6,2),(6,3),(5,5),(3,9)):
        points,zero,add,scales,subs,cycs=group(m)
        def decomposable(H):
            o={order(x,m) for x in H if x!=zero}
            if len(o)!=1 or H in cycs:
                return False
            a=next(iter(o))
            return all(a%d for d in range(2,a))
        cases+=sum(saturation_check(subs,zero,scales,decomposable))
        # Direct reconstruction of the signed local cyclic expansion.
        if all(x & (x-1)==0 for x in m) or all(x in (3,9) for x in m) or m==(5,5):
            p=2 if not m[0]%2 else m[0]
            Z=frozenset((zero,))
            for H in subs:
                pH={scales[p%len(scales)](x) for x in H}
                sz=sum(scales[p%len(scales)](x)==zero for x in H)
                b={C:1-sz//p if C<=pH else 1 for C in cycs if C<=H and C!=Z}
                b[Z]=1-(sz-1)//(p-1)
                assert all(sum(v for C,v in b.items() if x in C)==(x in H) for x in points)
                local+=1
    return cases,local


def matrix_module():
    counts=[]
    for d in (1,2,3):
        mask=2**d-1
        def leftmult(x,A):
            h=x&mask
            l=x>>d
            v=[0, h, l, h^l]
            return v[A&3] | (v[A>>2]<<d)
        sm=[lambda x,A=A:leftmult(x,A) for A in range(16)]
        subs,cycs=module_submodules(range(2**(2*d)),0,int.__xor__,sm)
        counts.extend(saturation_check(subs,0,sm,lambda H:False))
    return counts


def local_nonchain():
    m=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
    tab=[[1<<m.index((i+k,j+l)) if i+j+k+l<=2 else 0
          for k,l in m] for i,j in m]
    def mul(a,b):
        x=0
        for i,j in product(range(6),repeat=2):
            if (a>>i)&(b>>j)&1:
                x^=tab[i][j]
        return x
    sm=[lambda x,A=A:mul(A,x) for A in range(64)]
    subs,cycs=module_submodules(range(64),0,int.__xor__,sm)
    # The cyclic regular module has a noncyclic, nonsemisimple ideal.
    J=frozenset(range(0,64,2))
    assert J in subs and J not in cycs and mul(2,2)!=0
    return saturation_check(subs,0,sm,lambda H:len(H)>=4 and all(mul(2,x)==mul(4,x)==0 for x in H))


def gf4_mult(a,b):
    x=0
    for i in range(2):
        if (b>>i)&1:
            x^=a<<i
    return x^7 if x&4 else x


def field_case():
    sm=[lambda x,a=a:gf4_mult(x&3,a)|(gf4_mult(x>>2,a)<<2) for a in range(4)]
    subs,cycs=module_submodules(range(16),0,int.__xor__,sm)
    return saturation_check(subs,0,sm,lambda H:len(H)==16)


def refine(bases):
    k=len(bases)
    b={}
    def ingest(v,col):
        if v>1:
            if v not in b:
                b[v]=[0]*k
            for j,w in enumerate(col):
                b[v][j]+=w
    for i,v in enumerate(bases):
        ingest(v,[int(i==j) for j in range(k)])
    while True:
        pair=next(((u,v,gcd(u,v)) for u in b for v in b
                   if u<v and gcd(u,v)>1),None)
        if pair is None:
            break
        u,v,d=pair
        a=b.pop(u)
        c=b.pop(v)
        ingest(u//d,a)
        ingest(v//d,c)
        ingest(d,[x+y for x,y in zip(a,c)])
    assert all(gcd(u,v)==1 for u,v in product(b,b) if u<v)
    for j,v in enumerate(bases):
        x=1
        for u,col in b.items():
            x*=u**col[j]
        assert x==v
    return list(b.values())


def power_identity(rs,exps):
    bs=[x for r in rs for x in (r.numerator,r.denominator)]
    powers=[x for z in exps for x in (z,-z)]
    return all(sum(x*y for x,y in zip(row,powers))==0 for row in refine(bs))


def direct(points, zero, add, fs, b):
    P={b:Q(1)}
    for H,r in fs:
        D=defaultdict(Q)
        for x,v in P.items():
            D[x]+=v*r
            for y in H:
                D[add(x,y)]+=v*(1-r)/len(H)
        P=D
    return tuple(P.get(x,Q(0)) for x in points)


def plus(H,K,add):
    return frozenset(add(x,y) for x in H for y in K)


def gram_equals(points,zero,add,F,G,b,c):
    def pure(S):
        J=frozenset((zero,))
        for H,r in S:
            if not r:
                J=plus(J,H,add)
        return J
    J=pure(F)
    if J!=pure(G) or c not in {add(b,x) for x in J}:
        return False
    mo=len(points)//len(J)
    Hs=[(plus(H,J,add),r,sg) for S,sg in ((F,1),(G,-1)) for H,r in S if r]
    rs=[r for H,r,sg in Hs]
    for H,r,_ in Hs:
        row=[sg*(mo//(len(K)//len(J)))*(len(H&K)//len(J)-1) for K,u,sg in Hs]
        assert all(mo % (len(K)//len(J))==0 for K,u,sg in Hs)
        if not power_identity(rs,row):
            return False
    return True


def law_checks():
    rng=Random(25)
    n=0
    huge=2**512+27
    assert power_identity([Q(2),Q(4)],[2*huge,-huge])
    assert not power_identity([Q(2),Q(4)],[2*huge+1,-huge])
    for m in ((2,2),(4,2),(6,2),(9,3)):
        ps,z,add,maps,S,C=group(m)
        S=list(S)
        H=frozenset(ps)
        for k in range(200):
            f=[(rng.choice(S),rng.choice((Q(0),Q(1),Q(1,2),Q(4,9),Q(9,16)))) for _ in range(rng.randrange(4))]
            g=[(rng.choice(S),rng.choice((Q(0),Q(1),Q(1,2),Q(4,9),Q(9,16)))) for _ in range(rng.randrange(4))]
            b,c=rng.choice(ps),rng.choice(ps)
            if k%7==0:
                g=f[::-1]
                c=b
            if k%17==0:
                f=[(H,Q(1,2**len(H)))]
                if m==(2,2):  # Field partition
                    g=[(L,Q(1,4)) for L in S if len(L)==2]
                elif m==(4,2):  # Signed local cyclic expansion, moved to positive sides
                    F=frozenset(maps[2](x) for x in ps)
                    f.append((F,Q(1,4)))
                    g=[(L,Q(1,2**len(L))) for L in C if L!=F and len(L)>1]
                else:
                    J=rng.choice(S)
                    F0=rng.choice(S)
                    f=[(J,Q(0)),(F0,Q(1,3))]
                    g=[(J,Q(0)),(plus(F0,J,add),Q(1,3))]
                    b=add(c,next(iter(J)))
                if m in ((2,2),(4,2)):
                    c=b
                assert direct(ps,z,add,f,b)==direct(ps,z,add,g,c)
            assert gram_equals(ps,z,add,f,g,b,c)==(direct(ps,z,add,f,b)==direct(ps,z,add,g,c))
            n+=1
    return n


if __name__=="__main__":
    print("PASS abelian cones and local signatures",finite_group_geometry())
    print("PASS full matrix-block certificates",matrix_module())
    print("PASS non-chain radical and genuine field block",local_nonchain(),field_case())
    print("PASS exact convolution/Gram fixtures and large exponents",law_checks())
