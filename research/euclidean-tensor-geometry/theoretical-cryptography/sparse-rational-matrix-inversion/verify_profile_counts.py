#!/usr/bin/env python3
"""Profile counting against independent integer-partition enumeration."""
from collections import defaultdict
from itertools import product
from math import comb
from random import Random


def targets(n,lo=1):
    if n==0:
        yield ()
    else:
        for j in range(lo,n+1):
            for z in targets(n-j,j): yield (j,)+z


def types(spec,n):
    return [(s,e,k) for s,e in spec for k in range(1,n//s+1)]


def vec_of(t,n):
    s,e,k=t
    q,r=divmod(k,e)
    out=[0]*(n+1)
    if q: out[q]=s*(e-r)
    if r: out[q+1]=s*r
    return tuple(out)


def profile_enum(tt,n):
    result=defaultdict(list)
    def rec(i,remaining,profile,dest):
        if i==len(tt):
            if not remaining:
                result[tuple(sorted(dest))].append(tuple(profile))
            return
        s,e,k=tt[i]
        desc=[]
        # Count each residue chain individually, independent of the fast case formula.
        for j in range(min(k,e)):
            desc += [len(range(j,k,e))]*s
        for q in range(1+remaining//(s*k)):
            rec(i+1,remaining-q*s*k,profile+[q],dest+desc*q)
    rec(0,n,[],[])
    return result


def dp(tt,need):
    n=len(need)-1
    if any(c<0 for c in need): return 0
    layers=[[] for j in range(n+1)]
    for s,e,k in tt:
        j,r=divmod(k,e)
        layers[j].append((s*(e-r) if j else 0,s*r))
    sizes=need+(0,)
    curr={0:1}
    for j,items in enumerate(layers):
        amax,bmax=sizes[j:j+2]
        F={(0,0):1}
        for a,b in items:
            assert a or b
            T=defaultdict(int)
            for (u,v),m in F.items():
                x,y=u,v
                while x<=amax and y<=bmax:
                    T[x,y]+=m
                    x,y=x+a,y+b
            F=T
        curr={b:sum(m*F.get((amax-a,b),0) for a,m in curr.items())
              for b in range(bmax+1)}
        curr={a:b for a,b in curr.items() if b}
    return curr.get(0,0)


def unrank(tt,need,i):
    ret=[]
    n=len(need)-1
    for j,t in enumerate(tt):
        z=vec_of(t,n)
        for b in range(n+1):
            nxt=tuple(x-b*y for x,y in zip(need,z))
            c=dp(tt[j+1:],nxt)
            if i<c:
                ret.append(b);need=nxt;break
            i-=c
        else: raise AssertionError
    assert i==0 and all(x==0 for x in need)
    return tuple(ret)


def rank(tt,need,p):
    ans=0
    n=len(need)-1
    for j,(t,b) in enumerate(zip(tt,p)):
        z=vec_of(t,n)
        ans+=sum(dp(tt[j+1:],tuple(x-a*y for x,y in zip(need,z))) for a in range(b))
        need=tuple(x-b*y for x,y in zip(need,z))
    assert not any(need)
    return ans


rnd=Random(581190)
counts=index_checks=cases=0
for spec,n in [(((1,1),(1,1)),2),(((2,1),),2),(((1,2),(2,1)),9),
               (((1,2),(1,3),(2,1)),9)]+[
        (tuple((rnd.randrange(1,4),rnd.choice((1,1,2,3,4,9,2**157)))
               for _ in range(rnd.randrange(1,5))),rnd.randrange(1,10)) for _ in range(65)]:
    tt=types(spec,n)
    bb=profile_enum(tt,n)
    for z in targets(n):
        cc=tuple(z.count(j) for j in range(n+1))
        w=sorted(bb[z])
        assert dp(tt,cc)==len(w)
        counts+=1
        if w:
            for i in sorted({0,len(w)//2,len(w)-1}):
                p=unrank(tt,cc,i)
                assert p==w[i] and rank(tt,cc,p)==i
                index_checks+=1
    cases+=1
assert dp(types(((1,1),(1,1)),2),(0,2,0))==3 # A=I_2, roots ±1
assert dp(types(((2,1),),2),(0,2,0))==1     # A=2I_2, irreducible companion root


def pair_mul(a,b,p):
    return (a[0]*b[0]-a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p


def truncated_mul(a,b,p):
    c=[(0,0)]*len(a)
    for i,j in product(range(len(a)),repeat=2):
        k=i+j
        if k>=len(a): continue
        x,y=pair_mul(a[i],b[j],p)
        c[k]=((c[k][0]+x)%p,(c[k][1]+y)%p)
    return c


units=((1,0),(0,1),(-1,0),(0,-1))
power_tests=0
for m,k,p in product((1,2,6,7,10,2**84,2**277-1,3**403),range(1,7),(5,7,11,97)):
    zero=(0,0)
    base=[(0,1)]+([(1,0)]+[zero]*(k-2) if k>1 else [])
    u=[(1,0)]+[zero]*(k-1)
    a=m
    while a:
        if a&1: u=truncated_mul(u,base,p)
        base=truncated_mul(base,base,p)
        a>>=1
    v=[tuple((comb(m,j)*z)%p for z in units[(m-j)%4]) if j<=m else zero for j in range(k)]
    assert u==v
    power_tests+=1
print(f"adjacent-profile panels / exact counts / random-access pairs: {cases} {counts} {index_checks}; huge torsion powers: {power_tests}")
