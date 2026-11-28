#!/usr/bin/env python3
"""Independent local Hilbert check and exact parsimonious gadget replay."""
from itertools import combinations, product
from math import prod
from random import Random

def v(p,a):
    e=0
    while a%p==0:
        a//=p
        e+=1
    return e,a

def h(p,a,b):
    if p==0:
        return a<0 and b<0
    k,u=v(p,a); l,w=v(p,b)
    if p==2:
        return (((u-1)//2)*((w-1)//2)+k*((w*w-1)//8)+l*((u*u-1)//8))%2
    leg=lambda x: int(pow(x%p,(p-1)//2,p)==p-1)
    return (k*l*((p-1)//2)+k*leg(w)+l*leg(u))%2

def local_square(p,c):
    if p==0:
        return c>0
    k,u=v(p,c)
    if k%2:
        return False
    return u%8==1 if p==2 else pow(u%p,(p-1)//2,p)==1

def multiply(x,y):
    # Positive squarefree representatives in the given multiquadratic span.
    from math import gcd
    d=gcd(x,y)
    return (x//d)*(y//d)

def reps(D):
    table=[1]
    for d in D:
        table+=[multiply(x,d) for x in table]
    assert len(table)==len(set(table))
    return table

def find_lines(D,P):
    X=reps(D); out={}
    for k in range(1,8):
        C=X[k]
        for i,j in product(range(1,8),repeat=2):
            if len({0,k,i,j,k^i,k^j,i^j,k^i^j})!=8:
                continue
            for sa,sb,sc in product((-1,1),repeat=3):
                x,y,c=sa*X[i],sb*X[j],sc*C
                if all(not h(p,x,y) or not local_square(p,c) for p in (0,2)+P):
                    out.setdefault(k,(x,y,c))
    return out

def parity(x):
    return x.bit_count()&1

def compile_cnf(n,clauses):
    N=1+3*n+3*len(clauses)
    V=2*N
    idx={e:t for t,e in enumerate(combinations(range(V),2))}
    def mask(i,j):
        if i==j:
            return 0
        return 1<<idx[tuple(sorted((i,j)))]
    def at(i,j):return mask(i,N+j)
    # Keep precisely the cross-block entries that are not prescribed zero.
    allow={(0,0)}
    eq=[]
    diag_map=[]
    aux=[]
    for x in range(n):
        q=1+3*x
        allow.update((q+j,q+j) for j in range(3))
        allow.update(((q,q+1),(q,q+2)))
        diag_map.extend((q+j,q+j) for j in range(3))
        eq.append(at(q,q)^at(q,q+1)^at(q,q+2))
        aux.append((at(q,q+1),at(q,q+2)))
    def cross_equality(i,j,k,l):
        # A decomposable constraint, including its two forced-zero cross terms.
        return at(i,j)^at(k,l)^at(i,l)^at(k,j)
    for c,cl in enumerate(clauses):
        q=1+3*(n+c)
        for j in range(3):
            allow.add((q+j,q+j))
            diag_map.append((q+j,q+j))
        for (i,j),lit in zip(((q,q+1),(q+1,q+2),(q+2,q)),cl):
            allow.add((i,j))
            t=1+3*(abs(lit)-1)
            eq.append(cross_equality(i,j,t,t+(2 if lit>0 else 1)))
    for i,j in diag_map:
        eq.append(cross_equality(0,0,i,j))
    for i,j in idx:
        if (i<N)==(j<N) or (i,j-N) not in allow:
            eq.append(mask(i,j))
    return N,idx,eq,aux

def kernel(eq,n):
    P={}
    for z in eq:
        while z:
            i=z.bit_length()-1
            if i not in P:
                P[i]=z
                break
            z^=P[i]
    F=[i for i in range(n) if i not in P]
    for z in range(1<<len(F)):
        x=sum(1<<p for j,p in enumerate(F) if z>>j&1)
        for i in sorted(P):
            if parity(P[i]&x):
                x|=1<<i
        yield x

def binary_rank(rows):
    P={}
    for z in rows:
        while z:
            i=z.bit_length()-1
            if i in P:
                z^=P[i]
            else:
                P[i]=z
                break
    return len(P)

def replay_cnf(n,C):
    N,idx,eq,aux=compile_cnf(n,C)
    W=[]
    for x in kernel(eq,len(idx)):
        assert not any(parity(x&e) for e in eq)
        rows=[sum(1<<j for j in range(N) if x>>idx[i,N+j]&1) for i in range(N)]
        if binary_rank(rows)==N:
            W.append(tuple(int(bool(x&a)) for a,b in aux))
    truth=[x for x in product(range(2),repeat=n)
           if all(any(bool(x[abs(a)-1])==(a>0) for a in cl) for cl in C)]
    assert sorted(W)==truth
    return len(W)

def main():
    D=(17,41,73*89);P=(17,41,73,89)
    yes=find_lines(D,P)
    no=find_lines((787688761,105155857,7081),(17,41,73,97,113,137,193))
    assert set(yes)=={3,4,7} and not no
    assert {p for p in (0,2)+P if h(p,17,41)}=={17,41}
    assert all(not local_square(p,6497) for p in (17,41))
    basises=0
    # At p=17 check every lift of each ordered quotient basis, every sign,
    # and independently both roots at each of the two quadratic centers.
    for neg in (False,True):
        C=(-1 if neg else 1)*257
        roots=[z for z in range(1,17) if (z*z-C)%17==0]
        assert len(roots)==2
        for z in roots:
            a=z*(4 if neg else 1)  # convert the negative radical by local i
            assert (a*a-257)%17==0
            for i,j in product(range(1,4),repeat=2):
                if i==j:
                    continue
                for e,g,sa,sb in product((0,1),(0,1),(-1,1),(-1,1)):
                    # c-lift multiplies the positive square parameter by 257.
                    x=sa*a**(i&1)*17**(i>>1)*257**e
                    y=sb*a**(j&1)*17**(j>>1)*257**g
                    assert h(17,x,y)==1
                    basises+=1
    assert basises==384
    print(f"quartic-plus-quadratic Hilbert replay: {basises} center/root/basis/lift/sign choices fail")
    rnd=Random(945601)
    cases=[(1,()),(1,((1,1,1),(-1,-1,-1))),
           (2,((1,-1,2),(2,1,-2))),(3,((1,1,1),))]
    for n in range(1,5):
        pool=list(range(-n,0))+list(range(1,n+1))
        for j in range(24):
            cases.append((n,tuple(tuple(rnd.choice(pool) for _ in range(3)) for _ in range(j%7))))
    accepted=sum(replay_cnf(n,cl) for n,cl in cases)
    print(f"Hilbert replay: {len(yes)} admissible and {len(no)} inadmissible-list central lines; two obstruction primes")
    print(f"parsimonious replay: {len(cases)} exact CNFs, {accepted} nondegenerate witnesses")

if __name__=="__main__":
    main()
