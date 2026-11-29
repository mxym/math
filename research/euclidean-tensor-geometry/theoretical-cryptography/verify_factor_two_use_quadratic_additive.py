#!/usr/bin/env python3
"""Exact tests of shared-pair path normal forms and signed rank pruning."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

if not __debug__:
    raise SystemExit("Run without -O.")


def par(a):
    return a.bit_count()&1


def solve(n,eqs):
    rows={}
    for a,b in eqs:
        while a:
            j=a.bit_length()-1
            if j not in rows:
                rows[j]=a,b
                break
            u,v=rows[j]
            a,b=a^u,b^v
        else:
            if b:
                return None
    def lift(x):
        for j,(a,b) in sorted(rows.items()):
            x^=(par(a&x)^b)<<j
        return x
    x=lift(0)
    return x,tuple(lift(1<<j)^x for j in range(n) if j not in rows)


def value(x,S):
    o,U=S
    for j,u in enumerate(U):
        if x>>j&1:
            o^=u
    return o


def restrict(S, eqs):
    o,U=S
    T=solve(len(U),((sum(par(row&u)<<j for j,u in enumerate(U)),val^par(row&o))
                    for row,val in eqs))
    if T is None:
        return None
    a,V=T
    return value(a,S),tuple(value(t,(0,U)) for t in V)


def matrix_rank(rows):
    p={}
    for a in rows:
        while a:
            bit=a.bit_length()
            if bit not in p:
                p[bit]=a
                break
            a^=p[bit]
    return len(p)


def bitlist(mask):
    while mask:
        low=mask&-mask
        yield low.bit_length()-1
        mask^=low


def mul_mask(xs):
    return sum(1<<i for i in xs)


def phase_form(n,f):
    c=f(0)
    lin=[f(1<<j)^c for j in range(n)]
    E=[(i,j) for i,j in combinations(range(n),2)
       if f((1<<i)|(1<<j))^lin[i]^lin[j]^c]
    return c,sum(x<<j for j,x in enumerate(lin)),E


def phase(Q,x):
    c,l,E=Q
    return c^par(l&x)^(sum(((x>>i)&(x>>j))&1 for i,j in E)&1)


def gauss_average(n,Q):
    c,l,E=Q
    if not E:
        return F(0) if l else F((-1)**c)
    a,b=E[0]
    V=tuple(1<<j for j in range(n) if j not in (a,b))
    def reduced(x):
        y=value(x,(0,V))
        z=phase(Q,y)
        u=phase(Q,y^(1<<a))^z
        v=phase(Q,y^(1<<b))^z
        return z^(u&v)
    return gauss_average(n-2,phase_form(n-2,reduced))/2


def rank_decoder(n,h,q,endpoint,D,counts):
    # q acts on x then y. Fourier multiplier z for each endpoint row.
    m,z=len(h),len(endpoint)
    ell=m+z
    def P(x,u):
        y=u&((1<<m)-1)
        p=phase(q,x|(y<<n))
        for j,(row,rhs) in enumerate(endpoint):
            if (u>>(m+j))&1:
                p^=rhs^par(row&(x|(y<<n)))
        return p
    # Get polar entries independently from the abstract sign polynomial.
    M=[0]*ell
    for i,j in combinations(range(ell),2):
        if P(0,(1<<i)|(1<<j))^P(0,1<<i)^P(0,1<<j)^P(0,0):
            M[i]|=1<<j
            M[j]|=1<<i

    def rk(T):
        return matrix_rank(M[j]&T for j in bitlist(T))

    def split_dom(X,acts):
        return ((flags,T) for flags in product((0,1),repeat=len(acts))
                if (T:=restrict(X,[(a,c^f) for (a,c),f in zip(acts,flags)])) is not None)

    def node(X,left):
        x0,U=X
        fixed=(1<<ell)-(1<<m)
        pending=[]
        for j,(a,c) in enumerate(h):
            if any(par(a&b) for b in U):
                pending.append(j)
            elif par(a&x0)^c:
                fixed|=1<<j
        R=rk(fixed)
        assert R%2==0
        pot=F(1,1<<(n-len(U)+R//2))
        witness=next(((j,) for j in pending if rk(fixed|(1<<j))>R),None)
        if witness is None:
            witness=next(((j,k) for j,k in combinations(pending,2)
                          if rk(fixed|(1<<j)|(1<<k))>R
                          and restrict(X,[(h[l][0],1^h[l][1]) for l in (j,k)]) is not None),
                         None)
        if witness:
            counts[len(witness)-1]+=1
            if not left:
                return F(0),pot
            ps=[node(Y,left-1) for _flags,Y in
                split_dom(X,[h[j] for j in witness])]
            return tuple(sum(pair[i] for pair in ps) for i in range(2))

        A=tuple(bitlist(fixed))
        V=tuple(1<<j for j in A)
        transported={}
        constraints=[]
        for j in pending:
            S=solve(len(A),((sum(((M[i]>>k)&1)<<u for u,k in enumerate(A)),(M[i]>>j)&1)
                            for i in A))
            assert S is not None
            y=value(S[0],(0,V))
            transported[j]=y
            r=lambda xx:P(xx,y|(1<<j))^P(xx,0)
            c=r(0)
            a=sum((r(1<<i)^c)<<i for i in range(n))
            constraints.append((h[j],(a,c)))
        for j,k in combinations(pending,2):
            a=(M[j]>>k)&1
            a^=par(M[k]&transported[j])
            assert a==0 or restrict(X,[(h[l][0],1^h[l][1]) for l in (j,k)]) is None

        def implications(Y,left):
            mass=F(1,1<<(n-len(Y[1])))
            pot=mass/(1<<(R//2))
            for a,b in constraints:
                bad=restrict(Y,[(a[0],1^a[1]),(b[0],1^b[1])])
                if bad is None:
                    continue
                if len(bad[1])==len(Y[1]):
                    return F(0),F(0)
                counts[2]+=1
                if not left:
                    return F(0),pot
                ps=[implications(T,left-1) for flags,T in split_dom(Y,[a,b]) if flags!=(1,1)]
                return tuple(sum(z[i] for z in ps) for i in range(2))
            f=lambda k:P(value(k&((1<<len(Y[1]))-1),Y),
                         value(k>>len(Y[1]),(0,V)))
            dim=len(Y[1])+len(A)
            return mass*gauss_average(dim,phase_form(dim,f)),F(0)
        return implications(X,left)
    return node((0,tuple(1<<j for j in range(n))),D)


def test_decoder():
    rng=Random(72749192)
    count=0
    cases=[0,0,0]
    for _ in range(530):
        n,m,s=rng.randrange(1,5),rng.randrange(1,7),rng.randrange(4)
        h=[(rng.randrange(1<<n),rng.randrange(2)) for j in range(m)]
        ell=n+m
        q=(rng.randrange(2),rng.randrange(1<<ell),
           [(i,j) for i,j in combinations(range(ell),2) if rng.randrange(4)==0])
        endpoint=[(rng.randrange(1<<ell),rng.randrange(2)) for j in range(s)]
        exact=0
        for x,b in product(range(1<<n),range(1<<m)):
            y=sum(((b>>j)&1)*(par(x&a)^c)<<j for j,(a,c) in enumerate(h))
            X=x|(y<<n)
            if all(par(X&a)==c for a,c in endpoint):
                exact+=(-1)**phase(q,X)
        exact=F(exact,1<<(n+m))
        for D in range(n+1):
            approx,err=rank_decoder(n,h,q,endpoint,D,cases)
            assert abs(approx-exact)<=err<=F(7,8)**D
            if D==n:
                assert approx==exact
            count+=1
    assert all(cases)
    print("signed additive comparisons; singleton/pair/implication branches:",count,cases)


def anti(p,q):
    return par((p[0]&q[1])^(p[1]&q[0]))


def pauli_phase(p,s):
    return (p[0]&p[1]).bit_count()+2*s


def test_schedule():
    rng=Random(156742)
    ncases=0
    for _ in range(410):
        n=rng.randrange(1,5)
        m=rng.randrange(1,5)
        L=[j for j in range(m) for _k in range(1+rng.randrange(2))]
        # Choose one occurrence count per label, then independently shuffle.
        rng.shuffle(L)
        def P():
            return ((rng.randrange(1<<n),rng.randrange(1<<n)),rng.randrange(2))
        A=[P() for j in L]
        q,sgn=P()
        def finish(p,s):
            assert s%2==0 if p[0]==0 else True
            return (-1)**(s//2%2) if p[0]==0 else 0
        def move(p,s,a,g):
            return (p[0]^a[0],p[1]^a[1]),s+pauli_phase(a,g)-1+2*par(a[1]&p[0])
        exact=0
        for grid in product(range(4),repeat=m):
            p,s=q,pauli_phase(q,sgn)
            for lab,(a,g) in zip(L,A):
                k=grid[lab]
                if not anti(p,a):
                    continue
                if k&1:
                    p,s=move(p,s,a,g)
                if k&2:
                    s+=2
            exact+=finish(p,s)
        exact=F(exact,4**m)
        def full_phase(x):
            p,s=q,pauli_phase(q,sgn)
            for lab,(a,g) in zip(L,A):
                if x>>lab&1:
                    p,s=move(p,s,a,g)
            return s%4
        q0=full_phase(0)
        lin=[(full_phase(1<<i)-q0)%4 for i in range(m)]
        crossed={}
        for i,j in combinations(range(m),2):
            u=(full_phase((1<<i)|(1<<j))-q0-lin[i]-lin[j])%4
            assert u%2==0
            crossed[i,j]=u//2
        guessed=0
        for b in range(1<<m):
            p,s=q,pauli_phase(q,sgn)
            first={}
            z=0
            valid=True
            for lab,(a,g) in zip(L,A):
                h=anti(p,a)
                if L.count(lab)==1:
                    if h:
                        valid=False
                        break
                    continue
                if lab not in first:
                    first[lab]=h
                    z|=(((b>>lab)&1)*h)<<lab
                elif first[lab]!=h:
                    valid=False
                    break
                if z>>lab&1:
                    p,s=move(p,s,a,g)
            if valid and p[0]==0:
                parts=[q0]+[a for j,a in enumerate(lin) if z>>j&1]
                zcross=sum(v for (i,j),v in crossed.items() if (z>>i)&(z>>j)&1)
                lo=sum(a&1 for a in parts)
                hi=sum(a>>1 for a in parts)+lo*(lo-1)//2+zcross
                assert lo%2==0
                assert (-1)**hi==finish(p,s)
                guessed+=(-1)**hi
        assert exact==F(guessed,1<<m)
        ncases+=1
    print("interleaved path normal form:",ncases)


if __name__=="__main__":
    test_schedule()
    test_decoder()
    print("PASS")
