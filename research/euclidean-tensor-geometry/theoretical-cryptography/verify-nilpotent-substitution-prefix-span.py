#!/usr/bin/env python3
"""Exact generated algebra/word fixtures; Python 3 and SymPy >= 1.14."""
from fractions import Fraction as F
from itertools import product, combinations
from math import factorial, comb
from random import Random

from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_decomp

ONE = {(): 1}


def add(a, b, factor=1):
    r = dict(a)
    for m, x in b.items():
        r[m] = r.get(m, 0) + factor*x
    return {m:x for m,x in r.items() if x}


def mul(a, b, c):
    r = {}
    for u,x in a.items():
        for v,y in b.items():
            if len(u)+len(v) <= c:
                w = u+v
                r[w] = r.get(w, 0) + x*y
    return {m:x for m,x in r.items() if x}


def power(a, n, c):
    v = add(a, ONE, -1)
    p, r, k = ONE, ONE, 1
    for j in range(1, c+1):
        p = mul(p,v,c)
        q = k*(n-j+1)
        assert q % j == 0
        k = q//j
        r = add(r,p,k)
    return r


def comm(a,b,c):
    r = mul(power(a,-1,c),power(b,-1,c),c)
    return mul(mul(r,a,c),b,c)


def log(a,c):
    v = add(a, ONE, -1)
    r,p = {},ONE
    for j in range(1,c+1):
        p = mul(p,v,c)
        r = add(r,p,F((-1)**(j+1),j))
    return r


def exp(v,c):
    r,p = ONE,ONE
    for j in range(1,c+1):
        p = mul(p,v,c)
        r = add(r,p,F(1,factorial(j)))
    return r


def bracket(u,v,c):
    return add(mul(u,v,c),mul(v,u,c),-1)


def gen(i):
    return {():1,(i,):1}


def mag(word,c):
    r = ONE
    for i in word:
        r = mul(r,power(gen(abs(i)),1 if i>0 else -1,c),c)
    return r


def subst(a, images, c):
    r = {}
    for m,x in a.items():
        p = ONE
        for v in m:
            p = mul(p,images[v-1],c)
        r = add(r,p,x)
    return r


def matrix_images(words,c):
    return [add(mag(w,c),ONE,-1) for w in words]


def direct_word(word, imgs):
    return tuple(v for x in word for v in
            (imgs[x-1] if x>0 else tuple(-i for i in imgs[-x-1][::-1])))


def key(a):
    return tuple(sorted(a.items()))


def uniq(L):
    return list({key(a):a for a in L if a != ONE}.values())


def collected(S, a, c):
    r=ONE
    for s,k in zip(S,a):
        if k:
            r=mul(r,power(s,int(k),c),c)
    return r


def member(g,S,t,c,j=1):
    if g==ONE:
        return True
    if j>c or not S:
        return False
    assert all(len(m)>=j for a in [g,*S] for m in a if m)
    layer = list(product(range(1,t+1),repeat=j))
    m=len(S)
    A=Matrix([[int(a.get(u,0)) for a in S] for u in layer])
    y=Matrix([int(g.get(u,0)) for u in layer])
    D,U,V=smith_normal_decomp(A,domain=ZZ)
    assert U*A*V==D
    d=min(A.shape)
    rank=sum(bool(D[i,i]) for i in range(d))
    assert all(D[i,i] for i in range(rank))
    y=U*y
    if any(y[i] % D[i,i] for i in range(rank)) or any(y[i] for i in range(rank,len(y))):
        return False
    z=Matrix([y[i]//D[i,i] if i<rank else 0 for i in range(m)])
    a=V*z
    rem=mul(power(collected(S,a,c),-1,c),g,c)
    if rem==ONE or j==c:
        return rem==ONE
    seeds=uniq([comm(x,y,c) for x,y in combinations(S,2)]
               +[collected(S,V[:,i],c) for i in range(rank,m)])
    kernel=list(seeds)
    conjugators=uniq(S+[power(x,-1,c) for x in S])
    for _ in range(j+1,c):
        seeds = uniq([comm(x,y,c) for x in seeds for y in conjugators])
        kernel = uniq(kernel+seeds)
    return member(rem,kernel,t,c,j+1)


def coords(t,c):
    return [m for j in range(1,c+1) for m in product(range(1,t+1),repeat=j)]


def new_rank(basis,a,mon,c):
    v=log(a,c)
    col=Matrix([v.get(m,0) for m in mon])
    if Matrix.hstack(*basis,col).rank()>len(basis):
        basis.append(col)
        return True
    return False


def compress(A,t,c):
    B,R,mon=[],[],coords(t,c)
    for i,a in enumerate(A):
        if new_rank(B,a,mon,c):
            R.append(i)
    for i,a in enumerate(A):
        if i not in R and not member(a,[A[j] for j in R],t,c):
            R.append(i)
    return [A[i] for i in R]


def reduce(a,p):
    return {m:int(x)%p for m,x in a.items() if int(x)%p}


def group_finite(S,c,p):
    todo=[ONE]
    seen={key(ONE)}
    S=uniq([reduce(a,p) for a in S])
    for a in todo:
        for s in S:
            b=reduce(mul(a,s,c),p)
            if key(b) not in seen:
                seen.add(key(b))
                todo.append(b)
    return seen


def kernel_and_torsion():
    for c in (2,3):
        x,y=gen(1),gen(2)
        x2=power(x,2,c)
        xy=mul(x,y,c)
        u=comm(x,y,c)
        assert member(u,[x,y,xy],2,c)
        assert not member(x,[x2,y],2,c)
        assert not member(u,[x2,y],2,c)
        assert member(comm(x2,y,c),[x2,y],2,c)
        assert not member(u,[power(u,2,c)],2,c)
        if c==3:
            # The kernel of abelianization is not generated just by [x,y].
            v=comm(u,x,c)
            assert v!=ONE and not member(v,[u],2,c)
            assert member(v,[x,y],2,c)
    return 12


def subgroup_examples():
    rng=Random(420566)
    approx_cases=0
    for c in (1,2,3):
        for _ in range(6):
            W=[tuple(rng.choice((-2,-1,1,2)) for _ in range(rng.randrange(3,8))) for k in range(5)]
            G=[mag(w,c) for w in W]
            R=compress(G,2,c)
            assert all(member(g,R,2,c) for g in G)
            for p in (2,3):
                assert group_finite(G,c,p)==group_finite(R,c,p)
                approx_cases+=1
    return approx_cases


def denominator_examples():
    passed=0
    for c in (1,2,3):
        x,y=gen(1),mag((1,2),c)
        X,Y=log(x,c),log(y,c)
        U=bracket(X,Y,c)
        V=bracket(U,X,c)
        M=1
        for d in range(2,c+1):
            M*=factorial(d)**(d*d+2)
        for a,b,h,k in ((2,-1,3,4),(-1,1,-6,3),(0,-3,1,0)):
            v=add(add(add(add({},X,a),Y,b),U,h),V,k)
            u=exp({m:M*z for m,z in v.items()},c)
            assert all(z.denominator==1 for z in u.values())
            assert member(u,[x,y],2,c)
            passed+=1
    return passed


def layered():
    pool=(
        (((1,1),(2,1)),((2,),(1,-2,1))),
        (((1,-2),(2,2)),((1,2,1),(-1,-2))),
        (((2,1),(2,)),((1,1),(-1,2))),
        (((-2,),(1,2)),((1,-2,-1),(1,2,1))),
    )
    t=2
    checked=0
    for c in (1,2,3):
        v=(1,-2,1)
        R=[mag(v,c)]
        words=[v]
        for choices in pool:
            # Direct expansion is deliberately used only by this tiny verifier.
            old_words=words
            words=[direct_word(w,imgs) for w in old_words for imgs in choices]
            matrices=[matrix_images(imgs,c) for imgs in choices]
            for w in old_words:
                for imgs,A in zip(choices,matrices):
                    assert subst(mag(w,c),A,c)==mag(direct_word(w,imgs),c)
                    assert subst(log(mag(w,c),c),A,c)==log(mag(direct_word(w,imgs),c),c)
                    checked+=1
            R=compress([subst(a,A,c) for a in R for A in matrices],2,c)
            assert all(member(mag(w,c),R,t,c) for w in words)
    return checked


def stationary():
    # Two growing substitutions with a nontrivial rational and integer stage.
    imgs=(((1,1),(2,1)),((2,),(1,-2,1)))
    result=[]
    for c in (1,2,3):
        mats=[matrix_images(img,c) for img in imgs]
        a=mag((1,1,2,2),c)
        mon=coords(2,c)
        q,b=[a],[]
        assert new_rank(b,a,mon,c)
        for u in q:
            for A in mats:
                v=subst(u,A,c)
                if new_rank(b,v,mon,c):
                    q.append(v)
        r=len(q)
        for u in q:
            for A in mats:
                v=subst(u,A,c)
                if not member(v,q,2,c):
                    q.append(v)
        assert all(member(subst(u,A,c),q,2,c) for u in q for A in mats)
        for drive in product(range(len(mats)),repeat=5):
            u=a
            for l in drive:
                u=subst(u,mats[l],c)
            assert member(u,q,2,c)
        result.append((r,len(q)))
    return result


def support_lower():
    ans=[]
    for c in (1,2,3,4):
        t=max(c+1,4)
        pairs=0
        for A in combinations(range(1,t+1),c):
            z={}
            for i in range(1,t+1):
                z[i]=gen(A.index(i)+1) if i in A else ONE
            for ids in product(range(1,t+1),repeat=c):
                a=z[ids[0]]
                for j in ids[1:]:
                    a=comm(a,z[j],c)
                coefficient=a.get(tuple(range(1,c+1)),0)%2
                if len(set(ids))<c or set(ids)!=set(A):
                    assert coefficient==0
                if ids==A:
                    assert coefficient==1
                pairs+=1
        assert pairs == comb(t,c)*t**c
        ans.append(pairs)
    return ans


if __name__ == '__main__':
    for fn in (kernel_and_torsion,subgroup_examples,denominator_examples,layered,stationary,support_lower):
        print('PASS',fn.__name__,fn(),flush=True)
