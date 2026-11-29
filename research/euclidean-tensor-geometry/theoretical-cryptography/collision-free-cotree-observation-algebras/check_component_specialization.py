"""Exact squarefree component products, marker extraction and radix slopenorm."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import isqrt, prod


def root(h, *t):
    return h,t


def leaves(t):
    return (t,) if isinstance(t,int) else sum(map(leaves,t[1]),())


def geometry(t):
    ls=leaves(t)
    n=len(ls)
    d=[[0 for _ in range(n)] for _ in range(n)]
    def walk(t):
        if isinstance(t,int):
            return
        for a,b in combinations(t[1],2):
            for i in leaves(a):
                for j in leaves(b):
                    d[i][j]=d[j][i]=t[0]
        for k in t[1]:
            walk(k)
    walk(t)
    return tuple(map(tuple,d))


def comps(D,S,r):
    seen=set()
    groups=[]
    for a in S:
        if a in seen:
            continue
        z=[a]
        seen.add(a)
        for b in z:
            for c in S:
                if c not in seen and D[b][c]!=r:
                    z.append(c);seen.add(c)
        groups.append(tuple(sorted(z)))
    return groups


@lru_cache(None)
def canon(D,S):
    if len(S)==1:
        return (0,)
    splits=[]
    for r in sorted({D[a][b] for a,b in combinations(S,2)}):
        cs=comps(D,S,r)
        if len(cs)>1:
            splits.append((r,tuple(sorted(canon(D,x) for x in cs))))
    assert len(splits)==1
    return splits[0]


@lru_cache(None)
def size(Q):
    return 1 if Q==(0,) else sum(map(size,Q[1]))


def table(D,S,w,r):
    out=defaultdict(F,{():F(1)})
    for d in range(1,len(S)+1):
        for A in combinations(S,d):
            q=tuple(sorted(canon(D,V) for V in comps(D,A,r)))
            out[q]+=prod(w[j] for j in A)
    return dict(out)


def multiply(P,Q):
    R=defaultdict(F)
    for a,x in P.items():
        for b,y in Q.items():
            R[tuple(sorted(a+b))]+=x*y
    return dict(R)


def mark(P,test,order):
    Q=defaultdict(F)
    for v,x in P.items():
        if sum(map(test,v))==order:
            Q[tuple(q for q in v if not test(q))]+=x
    scalar=Q[()]
    assert scalar>0
    return {v:x/scalar for v,x in Q.items()},scalar


def quotient(P,Q):
    out={():F(1)}
    for v in sorted((v for v in P if v),key=lambda v:sum(map(size,v))):
        val=P[v]
        for a,x in Q.items():
            if not a or Counter(a)-Counter(v):
                continue
            diff=tuple(sorted((Counter(v)-Counter(a)).elements()))
            val-=x*out.get(diff,0)
        assert val>=0
        if val:
            out[v]=val
    return out


def choose_pow(C,n):
    variables=sorted({x for v in C for x in v})
    if not variables:
        return {}
    bound=max(n,(len(variables)-1)*len(C)*(len(C)-1)//2,1)
    p=next(k for k in range(bound+1,2*bound+3)
           if all(k%b for b in range(2,isqrt(k)+1)))
    for t in range(p):
        d={v:pow(t,j,p) for j,v in enumerate(variables)}
        if len({sum(d[v] for v in m)%p for m in C})==len(C):
            return d
    raise AssertionError("no collision-free weight")


trees=[
    root(1,0,root(2,1,root(1,2,3))),
    root(2,root(1,0,root(2,1,2)),root(1,3,root(2,4,5)),6),
    root(1,root(2,0,root(1,1,2)),root(3,root(1,3,4),5),6),
    root(3,root(2,0,root(1,1,2)),root(1,3,root(3,4,5)),root(1,6,7)),
    root(1,root(2,0,root(1,1,2)),root(2,3,root(1,4,5)),
         root(2,6,root(1,7,8)),9),
]
count=Counter()
for t in trees:
    n=len(leaves(t)); D=geometry(t); S=tuple(range(n)); h=t[0]
    cs=comps(D,S,h)
    M=max(map(len,cs))
    la=[c for c in cs if len(c)==M]; small=[c for c in cs if len(c)<M]
    groups=defaultdict(list)
    for c in la:
        groups[canon(D,c)].append(c)
    assert canon(D,S)[0]==h
    for trial in range(4):
        mass=[1+(77*j*j+10*j+trial*(j+2)**3)%37 for j in S]
        den=sum(mass); w=[F(j,den) for j in mass]
        P=table(D,S,w,h)
        parts={cs_i:table(D,cs_i,w,h) for cs_i in cs}
        full={():F(1)}
        for Q in parts.values():
            full=multiply(full,Q)
        assert full==P
        # Even if intermediate weights are subsequently specialized to a
        # finite field, the full marker has no competing monomial in each factor.
        for c in cs:
            k=canon(D,c)
            assert {v for v in parts[c] if k in v}=={(k,)}
            assert parts[c][(k,)]==prod(w[j] for j in c)
        lower,anchor=mark(P,lambda q:size(q)==M,len(la))
        assert lower==table(D,tuple(sorted(sum(small,()))),w,h)
        assert anchor==prod(w[j] for c in la for j in c)
        big=quotient(P,lower)
        for marker,gg in groups.items():
            Q,_=mark(big,lambda q:size(q)==M and q!=marker,len(la)-len(gg))
            check={():F(1)}
            leading=prod(parts[c][(marker,)] for c in gg)
            for c in gg:
                check=multiply(check,parts[c])
            assert Q==check and Q[(marker,)*len(gg)]==leading
            candidates={m for m in Q if marker not in m}
            H=choose_pow(candidates,n)
            assert len({sum(H[v] for v in m) for m in candidates})==len(candidates)
            delta=prod(mass); base=delta*den**n+1
            polynomial=defaultdict(F)
            for m,z in Q.items():
                exponent=sum(H[q] for q in m if q!=marker)
                polynomial[m.count(marker)]+=z*base**exponent/leading
            fact=[F(1)]
            for c in gg:
                a=parts[c][(marker,)]
                row={m:z/a for m,z in parts[c].items() if marker not in m}
                x=sum(z*base**sum(H[q] for q in m) for m,z in row.items())
                integer=x*delta
                assert integer.denominator==1
                value=int(integer)
                recovered={m: F((value//base**sum(H[q] for q in m))%base,delta)
                           for m in candidates}
                assert recovered[()]==1/a
                assert all(recovered[m]==row.get(m,0) for m in candidates)
                assert value==sum(int(z*delta)*base**sum(H[q] for q in m)
                                  for m,z in recovered.items())
                tmp=[F(0)]*(len(fact)+1)
                for i,z in enumerate(fact):
                    tmp[i]+=x*z
                    tmp[i+1]+=z
                fact=tmp
                count['digit']+=len(candidates)
            assert fact==[polynomial[i] for i in range(len(fact))]
            count['groups']+=1
        # Bernoulli odds normalization matches the same exact subset table.
        prob=[a/(1+a) for a in w]
        empty=prod(1-z for z in prob)
        T=defaultdict(F)
        for d in range(n+1):
            for A in combinations(S,d):
                key=tuple(sorted(canon(D,V) for V in comps(D,A,h)))
                T[key]+=prod(prob[j] if j in A else 1-prob[j] for j in S)/empty
        assert T==P
        count['p']+=1;count['terms']+=len(P)
print('Cotree products / positive monomials / full-marker type groups:',
      count['p'],count['terms'],count['groups'])
print('Exact encoded coefficient digits and reciprocal leading constants:',count['digit'])
