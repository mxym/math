#!/usr/bin/env python3
"""Exact checks for radical contraction and joint path slices."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

assert __debug__

def parity(x):
    return x.bit_count() & 1

def span(bas):
    ans=[0]
    for v in bas: ans += [w^v for w in ans]
    return ans

def rank(rows):
    B={}
    for x in rows:
        while x:
            k=x.bit_length()-1
            if k not in B: B[k]=x; break
            x^=B[k]
    return len(B)

def ker(rows,n):
    B={}
    for x in rows:
        while x:
            k=x.bit_length()-1
            if k not in B: B[k]=x; break
            x^=B[k]
    ans=[]
    for j in range(n):
        if j in B: continue
        x=1<<j
        for i in sorted(B):
            x|=parity(B[i]&x)<<i
        assert not any((a&x).bit_count()&1 for a in rows)
        ans.append(x)
    assert len(ans)+len(B)==n
    return ans

def pull(b,x):
    a=0
    for j,v in enumerate(b):
        if x>>j&1:a^=v
    return a

def vanish(T,V):
    return not any(T(*p) for p in combinations(V,3))

def get_rows(T,V,v):
    return [sum(T(v,x,y)<<j for j,y in enumerate(V)) for x in V]

rng=Random(258244922)
trials=cuts=outsider=0
for _ in range(160):
    n=rng.randrange(4,10)
    r=rng.randrange(1,min(n-2,4))
    while True:
        L=[rng.randrange(1,1<<n) for i in range(n)]
        if rank(L)==n:break
    allowed=[p for p in combinations(range(n),3) if min(p)<r]
    C3=[sum(1<<i for i in p) for p in allowed if rng.getrandbits(1)]
    table=[]
    for x in range(1<<n):
        z=sum(parity(a&x)<<j for j,a in enumerate(L))
        table.append(sum((z&m)==m for m in C3)&1)
    def T(a,b,c):
        return table[a]^table[b]^table[c]^table[a^b]^table[a^c]^table[b^c]^table[a^b^c]^table[0]
    V=[1<<i for i in range(n)]
    assert vanish(T,ker(L[:r],n))
    def eff(V):
        C=ker([sum(parity(a&w)<<j for j,w in enumerate(V)) for a in L[:r]],len(V))
        Rp=[sum(T(v,x,y)<<j for j,v in enumerate(V)) for x,y in combinations(V,2)]
        R=ker(Rp,len(V))
        return len(V)-rank(C+R),set(span(C+R))
    inp_eff,_=eff(V)
    assert 0<=inp_eff<=r
    for j in range(r):
        if vanish(T,V):break
        old,W=eff(V)
        assert old<=r-j and old>0
        # Exhaustive finite analogue of hitting set: choose arbitrary,
        # deliberately not globally smallest-rank, valid direction.
        dirs=list(range(1,1<<len(V)))
        rng.shuffle(dirs)
        for u in dirs:
            M=get_rows(T,V,pull(V,u))
            k=rank(M)
            if 0<k<=2*(r-j):break
        else:raise AssertionError("no valid contraction")
        outsider += u not in W
        E=[pull(V,x) for x in ker(M,len(V))]
        new,_=eff(E)
        assert len(V)-len(E)==k and new<old
        V=E
        cuts+=1
    assert vanish(T,V) and n-len(V)<=r*(r+1)
    trials+=1
print(trials,"hidden-sector tensors,",cuts,"strict radical cuts,",outsider,"outside-witness directions")

# Independent signed histories over actual real gate words. For the joint
# slice, compute every entry by direct enumeration and then compare with a
# quadratic affine-mask normal form after symbolic elimination.
def entry(g,n,x):
    y=[0]*n;t=b=0
    for gate,*v in g:
        j=v[0]
        if gate=="H":
            d=(x>>b)&1; b+=1
            t^=y[j]&d;y[j]=d
        elif gate=="C":
            y[v[1]]^=y[j]
        else:
            q=1
            for k in v:q&=y[k]
            t^=q
    return sum(a<<j for j,a in enumerate(y)),t

def bpoly(vals,m):
    coeff=vals.copy()
    for i in range(m):
        for b in range(1<<m):
            if b>>i&1: coeff[b]^=coeff[b^(1<<i)]
    return {i for i,v in enumerate(coeff) if v}

def subst_eliminate(poly,m):
    S=1
    while (p:=next((x for x in poly if x.bit_count()==2 and x < 1<<m),None)) is not None:
        i=p&-p;j=p^i
        A={x^i for x in poly if x&i and not x&j}
        B={x^j for x in poly if x&j and not x&i}
        C={x for x in poly if not x&p}
        for a in A:
            for b in B: C.symmetric_difference_update({a|b})
        S*=2
        poly=C
    return S,poly

sectors=points=folded=0
for jj in range(75):
    h=rng.randrange(2,6)
    circ=[]
    for _ in range(h):
        circ.append(("H",rng.randrange(3)))
        circ.append(rng.choice([("CCZ",0,1,2),("CZ",1,2),("C",1,2),("Z",0)]))
    vals=[entry(circ,3,x) for x in range(1<<h)]
    n=2*h
    L=[sum((((vals[1<<i][0]^vals[0][0])>>j)&1)*((1<<i)|(1<<(i+h))) for i in range(h)) for j in range(3)]
    M=ker(L,n)
    m=len(M)
    def P(p):
        x=p&((1<<h)-1);y=p>>h
        return vals[x][1]^vals[y][1]^(vals[x][0]&1)
    joint=[P(pull(M,w)) for w in range(1<<m)]
    pol=bpoly(joint,m)
    assert max((i.bit_count() for i in pol),default=0)<=3
    # Fix only a coordinate cover of the actual joint cubic after the output
    # restriction; the arbitrary-basis radical algorithm is checked above.
    fix=set()
    for e in pol:
        if e.bit_count()==3 and not any(e>>i&1 for i in fix):
            fix.add((e&-e).bit_length()-1)
    fix=sorted(fix);free=[i for i in range(m) if i not in fix]
    U=[sum(1<<pos for pos,i in enumerate(fix) if z>>i&1) for z in range(1<<m)]
    for cos in range(1<<len(fix)):
        a=sum(1<<i for pos,i in enumerate(fix) if cos>>pos&1)
        zs=[a|sum(1<<i for pos,i in enumerate(free) if w>>pos&1) for w in range(1<<len(free))]
        qs=bpoly([joint[w] for w in zs],len(free))
        assert max((i.bit_count() for i in qs),default=0)<=2
        b0=pull(M,a)
        for j in range(h):
            if parity(b0&((1<<j)|(1<<(j+h)))): qs.symmetric_difference_update({1<<(len(free)+j)})
            for i,w in enumerate(free):
                if parity(M[w]&((1<<j)|(1<<(j+h)))):
                    qs.symmetric_difference_update({(1<<i)|(1<<(len(free)+j))})
        S,qs=subst_eliminate(qs,len(free))
        for z in range(1<<h):
            want=0
            for w in zs:
                v=pull(M,w);x=v&((1<<h)-1);y=v>>h
                want+=(-1)**(P(v)^parity(z&(x^y)))
            out=set()
            for e in qs:
                if (e>>len(free))&z==(e>>len(free)):
                    out.symmetric_difference_update({e&((1<<len(free))-1)})
            v=0 if out-{0} else (-1)**(0 in out)*Q(1,S)
            v*=Q(2**len(free),2**h)
            assert v==Q(want,1<<h) and abs(v)<=1
            points+=1
        sectors+=1
    F=bpoly([x[1] for x in vals],h)
    folded+=max((a.bit_count() for a in F),default=0)>max((a.bit_count() for a in pol),default=0)
print(sectors,"joint affine slices,",points,"exact cross-mask values,",folded,"circuits with cubic degree drop PASS")
