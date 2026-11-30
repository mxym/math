#!/usr/bin/env python3
"""Exact local-kernel cancellation and no-key-enumeration regressions."""
from fractions import Fraction
from itertools import combinations
from random import Random
from verify_factor_aligned_cubic_inventory import gauss, solve, span
from verify_factor_uniform_aligned_compilation import (
    WALSH, backwards, cover, exact_circuit, forced_large, get,
    par, physical_compiler, put, sign,
)

if not __debug__:
    raise RuntimeError("Run without -O.")

def rows(comp):
    n,outs,edges,triples,timeline=comp
    B=[0]*n
    for x,y in edges:
        B[x]^=1<<y
        B[y]^=1<<x
    return B

def polar_apply(B,a):
    return sum(par(r&a)<<j for j,r in enumerate(B))

def not_triple(comp):
    n,_,_,ts,_=comp
    in_tri=set(j for t in ts for j in t)
    return [j for j in range(n) if j not in in_tri]

def fixed_eq(comp,B,b):
    return tuple((1<<j,0) for j in comp[1])+tuple((B[j],(b>>j)&1) for j in not_triple(comp))

def project(v0,base,forms,offset=0):
    const=offset^sum(par(v0&f)<<i for i,f in enumerate(forms))
    images=[sum(par(v&f)<<i for i,f in enumerate(forms)) for v in base]
    out={const}
    for m in set(images):
        out |= {a^m for a in out}
    return out

def affine_cancellation(comp,b,tri):
    n,outs,edges,ts,timeline=comp
    B=rows(comp)
    E=solve(n,fixed_eq(comp,B,b))
    assert E is not None
    forms=[1<<j for j in tri]+[B[j] for j in tri]
    es=project(*E,forms,offset=get(b,tri)<<3)
    mask=put(7,tri)
    all_other=[j for j in range(n) if not ((mask>>j)&1)]
    # Uniformly find one touched triple's possible kernel directions.
    # Both a and w of every other cubic must stay fixed; on noncubic
    # sites only w must stay fixed, not a.
    rest={(j) for t in ts if t!=tri for j in t}
    ell_eq=[(1<<j,0) for j in set(outs)|rest]+[(B[j],0) for j in all_other]
    linear=solve(n,ell_eq)
    assert linear is not None and linear[0]==0
    delta_images=project(*linear,forms)
    # Distinct preimages differ by ker B, on which Q is linear.
    invisible=solve(n,ell_eq+[(f,0) for f in forms])[1]
    q=lambda x: sum(((x>>u)&(x>>v))&1 for u,v in edges)&1
    odd=next((v for v in invisible if q(v)),0)
    witnesses=[]
    for d in sorted(delta_images):
        l,_=solve(n,ell_eq+[(f,(d>>i)&1) for i,f in enumerate(forms)])
        for ll in [l]+([l^odd] if odd else []):
            if not ll:
                continue
            aa,bb=d&7,d>>3
            const=q(ll)
            for j in range(6):
                if d>>j&1: # split by a bit invariant under translation
                    continue
                for val in (0,1):
                    sub=[z for z in es if (z>>j)&1==val]
                    activated=False
                    for z in sub:
                        a,w=z&7,z>>3
                        u,v=WALSH[a][w],WALSH[a^aa][w^bb]
                        if v!=-sign(const^par(bb&a))*u:
                            break
                        activated |= bool(u)
                    else:
                        if activated:
                            witnesses.append((ll,j,val))
    return witnesses, es

def quiet_padding(m,es):
    width,circuit,p=cover(m,es,True)
    comp=physical_compiler(width,circuit)
    n,outs,edges,ts,timeline=comp
    b=1<<outs[p]
    # The only final H on p is after its padding CCZ.
    p_site=next(u for op,*params in reversed(timeline) if op=='H' and params[0]==p
                  for _,u,_ in [params])
    tri=next(t for t in ts if p_site in t)
    witnesses,loc=affine_cancellation(comp,b,tri)
    stationary,original,helper=tri
    assert stationary==p_site
    assert all(z&7==1 for z in loc)
    assert any(j==4 and v==1 and
               polar_apply(rows(comp),l)==1<<helper for l,j,v in witnesses)
    # After the full s=1 quotient is zero, s=0 has identity at all
    # original output ports. The original circuit is never traversed.
    assert all(WALSH[1][u<<2]==4 for u in (0,1))
    return sum(Fraction(WALSH[1][u<<2],8) for u in (0,1)),n

def forced_gauss(num):
    width,circ,target=forced_large(num)
    comp=physical_compiler(width,circ)
    n,outs,edges,ts,timeline=comp
    b=1<<outs[target]
    B=rows(comp)
    typ=solve(n,fixed_eq(comp,B,b))
    assert typ is not None
    root,dirs=typ
    assert all(project(root,dirs,[1<<j for j in tri])=={1} for tri in ts)
    # The active phase support is now entirely affine.
    sol=solve(n,fixed_eq(comp,B,b)+tuple((B[t[0]],0) for t in ts))
    assert sol is not None and len(sol[1])==2*num
    z0,basis=sol
    def exponent(z):
        a=z0
        for i,v in enumerate(basis):
            if z>>i&1:
                a^=v
        w=polar_apply(B,a)^b
        phase=sum(((a>>u)&(a>>v))&1 for u,v in edges)
        phase+=sum(((w>>t[1])&(w>>t[2]))&1 for t in ts)
        return phase&1
    return Fraction(gauss(len(basis),exponent),1<<num)

def random_local():
    rng=Random(331)
    checked=0
    # Compare the Walsh sign formula against the computational table.
    for a in range(1,8):
        for w in range(8):
            if par(a&w):
                assert not WALSH[a][w]
                continue
            for i in range(3):
                if not a>>i&1:
                    continue
                j,k=[b for b in range(3) if b!=i]
                assert WALSH[a][w]==4*sign(((w>>j)&(w>>k))^(w>>i))
                checked+=1
    return checked

def quotient_replays():
    rng=Random(3314)
    zero=nonzero=0
    for n in range(1,10):
        for trial in range(24):
            d=rng.randrange(min(n,5)+1)
            n_mask=(1<<n)-1
            terms=[put((1<<len(t))-1,t) for j in range(3)
                   for t in combinations(range(n),j) if rng.randrange(2)]
            terms += [put(7,t) for t in combinations(range(d),3) if rng.randrange(2)]
            trans=[(a,b) for _ in range(2*n) if n>1
                   for a,b in [rng.sample(range(n),2)]]
            offset=rng.randrange(1<<n)
            def phase(x):
                x^=offset
                for a,b in trans:
                    x^=((x>>a)&1)<<b
                return sum(x&t==t for t in terms)&1
            def polar2(x,y):
                return phase(0)^phase(x)^phase(y)^phase(x^y)
            def polar3(x,y,z):
                return polar2(x,y)^phase(z)^phase(z^x)^phase(z^y)^phase(z^x^y)
            directions=[1<<j for j in range(n)]
            rrows=tuple((sum(polar3(x,y,z)*z for z in directions),0)
                         for x,y in combinations(directions,2))
            _,R=solve(n,rrows)
            C=[]
            have=set(span(R))
            for x in directions:
                if x not in have:
                    C.append(x)
                    have|={x^p for p in have}
            A=R[:]
            pairs=[]
            while (pair:=next(((x,y) for x,y in combinations(A,2) if polar2(x,y)),None)):
                x,y=pair
                A=[z ^ (x if polar2(z,y) else 0) ^ (y if polar2(z,x) else 0)
                   for z in A if z not in pair]
                pairs.append(pair)
            part=[]
            def bit(x,w):
                return phase(x)^phase(x^w)
            for w in A:
                part.append((sum((bit(z,w)^bit(0,w))<<j for j,z in enumerate(C)),bit(0,w)))
            eligible=solve(len(C),part)
            total=0
            for x in span(C):
                direct=sum(sign(phase(x^y)) for y in span(R))
                if any(bit(x,w) for w in A):
                    assert not direct
                    zero+=1
                else:
                    exponent=phase(x)^par(sum((bit(x,u)*bit(x,v))<<i
                                               for i,(u,v) in enumerate(pairs)))
                    assert direct==sign(exponent)*(1<<(len(R)-len(pairs)))
                    total+=direct
                    nonzero+=1
            assert total==sum(sign(phase(x)) for x in range(1<<n))
            if eligible is None:
                assert not total
            else:
                e,es=eligible
                def getpoint(t):
                    return span(C)[t]
                by=0
                for s in span(es):
                    x=getpoint(e^s)
                    by += sign(phase(x) ^ (sum(bit(x,u)*bit(x,v) for u,v in pairs)&1))
                assert total==by*(1<<(len(R)-len(pairs)))
    return zero,nonzero

def main():
    tested=random_local()
    q_zero,q_nonzero = quotient_replays()
    for r in range(1,8):
        assert forced_gauss(r)==1
        if r<=4:
            assert len(backwards(physical_compiler(*forced_large(r)[:2]),0))==4**r
    assert forced_gauss(64)==1
    rng=Random(331)
    tested_graphs=0
    for n in range(2,5):
        edges=list(combinations(range(n),2))
        for mask in range(1<<len(edges)):
            es=[p for i,p in enumerate(edges) if mask>>i&1]
            val,_=quiet_padding(n,es)
            assert val==1
            w,c,p=cover(n,es,True)
            if w<=13:
                assert val==exact_circuit(w,c,p)
            tested_graphs+=1
    large=list(e for e in combinations(range(25),2) if rng.randrange(3)==0)
    val,s=quiet_padding(25,large)
    assert val==1
    print("PASS",q_zero,q_nonzero,"radical zero/nonzero fibres;",tested,"local anchor signs;",tested_graphs,
          "small padded covers and one large padded cover with",
          len(large),"clauses and",s,"physical sites; star at 64 gates (2^128 keys not enumerated)")
if __name__=="__main__":
    main()
