#!/usr/bin/env python3
"""Exact symmetric-norm and trace-commutator checks; no enveloping library."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product

def reduce_dict(d,p):
    return {a:(v%p if p else Q(v)) for a,v in d.items() if (v%p if p else v)}
def rank(cols,p):
    piv={}
    for col in cols:
        a=reduce_dict(col,p)
        while a:
            k=min(a); v=a[k]
            if k not in piv:
                inv=pow(v,-1,p) if p else 1/v
                piv[k]=reduce_dict({x:b*inv for x,b in a.items()},p)
                break
            for x,b in piv[k].items():
                z=a.get(x,0)-v*b
                if p:z%=p
                if z:a[x]=z
                else:a.pop(x,None)
    return len(piv)

@lru_cache(None)
def norm_word(w):
    return Counter(permutations(w))

def step(w,ordered):
    # D(z)=0 and D(y_i)=y_(i+1); letters 1,2,... are y_0,y_1,...
    a=Counter()
    for i,u in enumerate(w):
        if u==0:continue
        v=w[:i]+(u+1,)+w[i+1:]
        a[tuple(sorted(v)) if ordered else v]+=1
    return a

def extend(d,f):
    a=defaultdict(int)
    for w,c in d.items():
        for v,b in f(w).items():a[v]+=c*b
    return a

pull=ordinary=truncated=0
for p in (0,2,3,5):
    for d in range(6):
        sym=list(combinations_with_replacement(range(4),d))
        eligible=[w for w in sym if not p or max(Counter(w).values(),default=0)<p]
        projections=[]
        for w in sym:
            a=reduce_dict(extend(norm_word(w),lambda v:step(v,False)),p)
            b=reduce_dict(extend(step(w,True),norm_word),p)
            assert a==b
            assert bool(reduce_dict(norm_word(w),p))==(w in eligible)
            pull+=1
            if w in eligible: projections.append(a)
        # D cannot kill a tensor containing y: in each slot the nonzero
        # orbit in the whole infinite shift is linearly independent.
        # Here verify the finite-degree instance on the bounded trial inputs.
        assert len(eligible)-rank(projections,p)==int(not p or d<p)
        if p:truncated+=1
        else:ordinary+=1

def key(w):
    # Dependence ab, ac, bc, cd, de, plus all unary projections.
    return tuple("".join(a for a in w if a in e) for e in ("a","b","c","d","e","ab","ac","bc","cd","de"))
def plus(a,b,s=1):
    z=defaultdict(int,a)
    for t,v in b.items():z[t]+=s*v
    return {t:v for t,v in z.items() if v}
def mul(a,b):
    z=defaultdict(int)
    for t,v in a.items():
        for s,u in b.items():z[tuple(x+y for x,y in zip(t,s))]+=v*u
    return {t:v for t,v in z.items() if v}
def comm(a,b):return plus(mul(a,b),mul(b,a),-1)
F={key("ab"):1,key("ba"):-1,key("c"):1}
C={key("c"):1}
D={key("d"):1}
H=plus(F,C,-1)
assert not comm(H,D) and comm(F,D)
cols=single=joint=0
for p in (0,2,3,5):
    W=set()
    for d in range(5):
        W.update(key("".join(w)) for w in product("abcde",repeat=d))
        c1=[];c2=[]
        for w in sorted(W):
            x={w:1}; a=comm(F,x); b=comm(C,x)
            c1.append(a)
            c2.append({(0,u):v for u,v in a.items()}|{(1,u):v for u,v in b.items()})
        predicted=sum(d-2*i+1 for i in range(1+d//2))
        assert len(W)-rank(c1,p)==predicted
        assert len(W)-rank(c2,p)==d+1
        single+=1;joint+=1;cols+=2*len(W)
print("norm comparisons / characteristic-zero symbol ranks / truncated symbol ranks:",pull,ordinary,truncated)
print("mixed primitive / common-centralizer comparisons / trace columns:",single,joint,cols)
