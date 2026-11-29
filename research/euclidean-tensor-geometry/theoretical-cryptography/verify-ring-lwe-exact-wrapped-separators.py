#!/usr/bin/env python3
"""Exact small synthetic checks for the wrapped-forward separator note."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd

def plus(x,y): return tuple(a+b for a,b in zip(x,y))
def sub(x,y): return tuple(a-b for a,b in zip(x,y))
def mul(s,x): return tuple(s*a for a in x)
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def addmod(x,y,q): return tuple((a+b)%q for a,b in zip(x,y))
def mulmod(k,x,q): return tuple(k*a%q for a in x)

def extend(H,x,q):
    return frozenset(addmod(h,mulmod(k,x,q),q) for h in H for k in range(q))

def all_groups(q,d):
    zero=(0,)*d
    elements=list(product(range(q),repeat=d))
    start=frozenset((zero,))
    seen={start}
    queue=[start]
    for H in queue:
        for x in elements:
            if x not in H:
                new=extend(H,x,q)
                if new not in seen:
                    seen.add(new); queue.append(new)
    return queue

def defect(W,Z,a,b):
    aa=sum(v for (i,j),v in W.items() if i==a)
    bb=sum(v for (i,j),v in W.items() if j==b)
    return W.get((a,b),0)*Z-aa*bb

def group_condition(q,C,K=8):
    fibers=defaultdict(list)
    for a,b,s in C: fibers[s].append((a,b))
    d=len(fibers)
    assert set(fibers)==set(range(0,q,q//d))
    D=fibers[0]
    A,B=set(a for a,b in D),set(b for a,b in D)
    flat=(len(D)==len(A)*len(B))
    ha_zero=all(a in A for a,b,s in C)
    hb_zero=all(b in B for a,b,s in C)
    formal=flat and (ha_zero or hb_zero)
    # Equivalent unconditional split verified without using the fiber quotient.
    split_A=(len(C)==len(set(a for a,b,s in C))*len(set((b,s) for a,b,s in C)))
    split_B=(len(C)==len(set(b for a,b,s in C))*len(set((a,s) for a,b,s in C)))
    assert formal==(split_A or split_B)
    W=defaultdict(F)
    Z=F(0)
    for k in range(-K,K+1):
        weight=F(1,2**(k*k))
        D=fibers[k*(q//d)%q]
        Z+=weight
        for a,b in D: W[a,b]+=weight/len(D)
    assert sum(W.values())==Z<3
    # Both the normalizer and any unnormalized marginal gain at most T.
    # Each product changes by at most 6T; the defect by at most 12T.
    T=F(4,2**((K+1)**2))
    gap=max(abs(defect(W,Z,a,b)) for a,b in product(range(q),repeat=2))
    assert gap==0 if formal else gap>16*T
    return formal,flat

def regression_case(d,Q,a,b,expected,K=6):
    # At zero, the lift z has weight 2^{-z^T Q z}.
    # g_A,g_B are specified half-integer regression maps into scalar circles.
    W=defaultdict(F)
    Z=F(0)
    for z in product(range(-K,K+1),repeat=d):
        expo=sum(Q[i][j]*z[i]*z[j] for i in range(d) for j in range(d))
        assert expo>=dot(z,z)
        weight=F(1,2**expo)
        W[dot(a,z)%2,dot(b,z)%2]+=weight
        Z+=weight
    total_tail=d*3**(d-1)*F(4,2**((K+1)**2))
    assert Z+total_tail<3**d
    gap=max(abs(defect(W,Z,x,y)) for x,y in product(range(2),repeat=2))
    assert gap==0 if expected else gap>4*3**d*total_tail

def identity(d): return tuple(tuple(F(i==j) for j in range(d)) for i in range(d))
def zero_matrix(d): return tuple((F(0),)*d for _ in range(d))
def msum(U,V,s=1): return tuple(plus(u,mul(s,v)) for u,v in zip(U,V))
def app(M,x): return tuple(dot(r,x) for r in M)
def outer_proj(v):
    sq=dot(v,v)
    return tuple(tuple(F(x*y,sq) for y in v) for x in v)
def projector(vectors,d):
    ortho=[]
    for v in vectors:
        v=tuple(map(F,v))
        for u in ortho: v=sub(v,mul(dot(v,u)/dot(u,u),u))
        if any(v): ortho.append(v)
    E=zero_matrix(d)
    for v in ortho:
        sq=dot(v,v)
        E=msum(E,tuple(tuple(x*y/sq for y in v) for x in v))
    return E

def from_grid(z,q): return tuple(F(a,q) for a in z)
def contain(v,q,G):
    z=mul(q,v)
    return all(F(a).denominator==1 for a in z) and tuple(int(a)%q for a in z) in G

def valuation(a,p):
    out=0
    while a%p==0: a//=p; out+=1
    return out

def prime_divisors(q):
    ans=[]
    for p in range(2,q+1):
        if q%p==0:
            ans.append(p)
            while q%p==0: q//=p
    return ans

def test_splittings(q,d,C,short_grid,small_exact):
    zero=(0,)*d
    units=tuple(tuple(F(i==j) for j in range(d)) for i in range(d))
    short={z for z in short_grid if tuple(a%q for a in z) in C}
    unsplit=[]
    for v in sorted(short):
        if not any(dot(u,u)<dot(v,v) and (w:=sub(v,u)) in short
                   and dot(w,w)<dot(v,v) for u in short):
            unsplit.append(v)
    G=frozenset((zero,))
    for v in unsplit: G=extend(G,tuple(a%q for a in v),q)
    assert all(tuple(a%q for a in x) in G for x in short)
    todo=set(unsplit)
    comps=[]
    while todo:
        seed=min(todo); todo.remove(seed); current=[seed]
        for x in current:
            adjacent={z for z in todo if dot(z,x)}
            todo-=adjacent; current.extend(sorted(adjacent))
        comps.append(current)
    E=[projector(component,d) for component in comps]
    e=len(E)
    total=1<<e
    All=total-1
    L=[*units, *(from_grid(z,q) for z in C)]
    ps=prime_divisors(q)
    lens={}
    good=[]
    preserves={}
    for mask in range(total):
        P=zero_matrix(d)
        for i in range(e):
            if mask>>i&1: P=msum(P,E[i])
        reps=[]
        for z in C:
            v=app(P,from_grid(z,q))
            if not any(contain(sub(v,w),q,G) for w in reps): reps.append(v)
        lens[mask]=len(reps)
        is_projection=all(contain(app(P,v),q,C) for v in L)
        preserves[mask]=is_projection
        if is_projection: good.append(P)
        if mask==All: assert P==identity(d)
    values={}
    for mask in range(total):
        num=lens[mask]*lens[All^mask]
        assert num%lens[All]==0
        values[mask]=sum(valuation(num//lens[All],p) for p in ps)
    assert all(preserves[mask]==(values[mask]==0) for mask in range(total))
    for a,b in product(range(total),repeat=2):
        assert values[a]+values[b]>=values[a|b]+values[a&b]
    if small_exact:
        # Independent complete enumeration in dimension <=3. The rank-one
        # projector ww^T/(w.w) has grid denominator dividing q exactly if
        # w.w divides q, because w is primitive. Use its complement too.
        known={zero_matrix(d),identity(d)}
        for w in product(range(-q,q+1),repeat=d):
            sq=dot(w,w)
            if sq and q%sq==0 and gcd(*w)==1:
                P=outer_proj(w)
                if all(contain(app(P,v),q,C) for v in L):
                    known.add(P); known.add(msum(identity(d),P,-1))
        assert known==set(good)
    else:
        assert len(good)==2 and len(comps)==5
    return total,total**2

def grid_short(q,d):
    return [v for v in product(range(-q,q+1),repeat=d) if 0<dot(v,v)<=q*q]

def main():
    n_cond=n_yes=n_flat=0
    for q in (2,3,4):
        for C in all_groups(q,3):
            yes,flat=group_condition(q,C)
            n_cond+=1; n_yes+=yes; n_flat+=flat
    regression_case(1,((1,),),(2,),(1,),True)
    regression_case(1,((1,),),(1,),(1,),False)
    regression_case(2,((1,0),(0,1)),(2,1),(1,2),True)
    regression_case(2,((2,1),(1,2)),(1,0),(0,1),False)
    n_group=cuts=submod=0
    for q,d in ((2,3),(3,3),(4,2),(6,2)):
        grid=grid_short(q,d)
        for C in all_groups(q,d):
            m,t=test_splittings(q,d,C,grid,True)
            n_group+=1; cuts+=m; submod+=t
    C=frozenset(((0,)*5,(1,)*5))
    m,t=test_splittings(2,5,C,grid_short(2,5),False)
    print("PASS: conditional subgroups/yes/flat",n_cond,n_yes,n_flat,
          "; regression fixtures",4)
    print("PASS: independent projector inventories/cuts/submodular pairs",
          n_group,cuts,submod,"; nonsmall glue fixture",m,t)

if __name__=="__main__": main()
