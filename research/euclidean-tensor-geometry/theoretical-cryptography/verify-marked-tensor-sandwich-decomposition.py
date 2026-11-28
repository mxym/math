"""Exact small tests of the additive sandwich and marked diagram theorem."""
from itertools import product
from math import gcd, lcm, prod
from random import Random


def add(A,B,ns):
    return tuple(tuple((A[i][j]+B[i][j])%n for j in range(len(ns))) for i,n in enumerate(ns))


def neg(A,ns):
    return tuple(tuple(-a%n for a in row) for row,n in zip(A,ns))


def mul(A,B,ns):
    d=len(ns)
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(d))%ns[i] for j in range(d))
                 for i in range(d))


def act(A,x,ns):
    return tuple(sum(t*a for t,a in zip(x,row))%n for row,n in zip(A,ns))


def all_maps(ns):
    d=len(ns)
    for a in product(*(range(ns[i]) for i in range(d) for j in range(d))):
        if all(a[i*d+j]*ns[j]%ns[i]==0 for i in range(d) for j in range(d)):
            yield tuple(tuple(a[i*d+j] for j in range(d)) for i in range(d))


def ident(ns):
    return tuple(tuple(int(i==j) for j in range(len(ns))) for i in range(len(ns)))


def zero(ns):
    return tuple((0,)*len(ns) for _ in ns)


def pair_ok(E,F,B,N):
    # E^T B = B F as ordinary integer maps reduced in the target.
    r=len(E); s=len(F)
    return all((sum(E[k][i]*B[k][j] for k in range(r))
                -sum(B[i][k]*F[k][j] for k in range(s)))%N==0
               for i,j in product(range(r),range(s)))


def hnf_components(res,s,q):
    # Exact triangular HNF of the lattice with these residues mod q.
    cols=[]
    for j in range(s):
        options=[a for a in res if a[j] and not any(a[j+1:])]
        h=list(min(options,key=lambda a:a[j])) if options else [q*int(i==j) for i in range(s)]
        for i in range(j-1,-1,-1):
            z=h[i]//cols[i][i]
            h=[x-z*y for x,y in zip(h,cols[i])]
        assert tuple(x%q for x in h) in res
        cols.append(h)
    assert prod(col[j] for j,col in enumerate(cols))*len(res)==q**s
    cc=[{j} for j in range(s)]
    for j,h in enumerate(cols):
        for i in range(j):
            if h[i]:
                a=next(B for B in cc if i in B)
                b=next(B for B in cc if j in B)
                if a is not b:
                    cc.remove(a); cc.remove(b)
                    cc.append(a|b)
    return cc


def group_diagram(grps,S,marks):
    q=lcm(*(n for ns in grps for n in ns))
    I=tuple(ident(ns) for ns in grps)
    Z=tuple(zero(ns) for ns in grps)
    n=len(marks)
    def add_t(E,F):
        return tuple(add(a,b,ns) for a,b,ns in zip(E,F,grps))
    def neg_t(E):
        return tuple(neg(a,ns) for a,ns in zip(E,grps))
    def mul_t(E,F):
        return tuple(mul(a,b,ns) for a,b,ns in zip(E,F,grps))
    res={}
    for E in S:
        opts=[]
        for k,v in marks:
            y=act(E[k],v,grps[k])
            opts.append([a for a in range(q) if y==tuple(a*x%m for x,m in zip(v,grps[k]))])
        for v in product(*opts):
            res.setdefault(v,E)
    cc=hnf_components(res,n,q)
    ids={m for E in S if mul_t(E,E)==E
         for m in product((0,1),repeat=n)
         if all(act(E[k],v,grps[k]) == tuple(b*x for x in v)
                for b,(k,v) in zip(m,marks))}
    for mask in product((0,1),repeat=n):
        assert (mask in res) == (mask in ids) == all(len({mask[i] for i in B})==1 for B in cc)
    Q=I
    allP=[]
    for B in cc[:-1]:
        E=res[tuple(int(j in B) for j in range(n))]
        F=mul_t(Q,mul_t(E,Q))
        assert F in S
        P=F
        for _ in range(len(S)+1):
            if mul_t(P,P)==P:
                break
            P=mul_t(P,F)
            assert P in S
        else:
            raise AssertionError("no power idempotent")
        allP.append(P)
        Q=add_t(Q,neg_t(P))
    allP.append(Q)
    for i,P in enumerate(allP):
        assert P in S and mul_t(P,P)==P
        for j,F in enumerate(allP):
            if i!=j:
                assert mul_t(P,F)==Z
        assert all(act(P[k],x,grps[k])== (x if j in cc[i] else (0,)*len(x))
                   for j,(k,x) in enumerate(marks))
    R=Z
    for P in allP:
        R=add_t(R,P)
    assert R==I
    return len(S),len(ids),len(cc)


def pair_fixtures():
    rng=Random(9671)
    rows=cases=splits=0
    for ns in ((2,2),(3,3),(4,4),(2,4),(2,2,2)):
        maps=tuple(all_maps(ns))
        d=len(ns); q=lcm(*ns)
        pts=[x for x in product(*(range(n) for n in ns)) if any(x)]
        for it in range(25):
            ff=[]
            for _ in range(rng.randrange(3)):
                ff.append(tuple(tuple((q//gcd(a,b))*rng.randrange(q)%q
                                      for b in ns) for a in ns))
            op=rng.choice(maps) if it%7==0 else ident(ns)
            S={(E,) for E in maps if mul(E,op,ns)==mul(op,E,ns)
                              and all(pair_ok(E,E,B,q) for B in ff)}
            marks=tuple((0,x) for x in rng.sample(pts,min(len(pts),2+it%3)))
            a,_,c=group_diagram((ns,),S,marks)
            rows+=a; cases+=1; splits+=(c>1)
    # No product closure, even with one ordinary pairing.
    ns=(4,4)
    E=((1,0),(0,0)); F=((0,1),(1,0)); T=ident(ns)
    assert pair_ok(E,E,T,4) and pair_ok(F,F,T,4)
    P=mul(E,F,ns)
    assert not pair_ok(P,P,T,4) and mul(P,E,ns)==zero(ns)
    return cases,rows,splits


def two_node_and_tensor():
    ns=(2,2)
    gs=(ns,ns)
    maps=tuple(all_maps(ns))
    e=((1,0),(0,1))
    rows=checks=0
    for B in maps:
        for nonzero in ((1,0),(0,1),(1,1)):
            def t(x,y,z):
                return tuple(a*b*c*d for a,b,c,d in zip(x,y,z,nonzero))
            S=set()
            for E,F in product(maps,repeat=2):
                if not pair_ok(E,F,B,2):
                    continue
                if all(t(act(E,x,ns),y,z)==t(x,act(E,y,ns),z)==t(x,y,act(F,z,ns))
                       ==act(F,t(x,y,z),ns) for x,y,z in product(e,repeat=3)):
                    S.add((E,F))
            a,_,_=group_diagram(gs,S,((0,e[0]),(0,e[1]),(1,e[0]),(1,e[1])))
            checks+=1
            rows+=a
    ns=(2,2,2)
    a=((0,0,1),(0,0,0),(1,0,0))
    b=((0,0,0),(0,0,1),(0,1,0))
    S={(E,) for E in all_maps(ns) if pair_ok(E,E,a,2) and pair_ok(E,E,b,2)}
    vals=group_diagram((ns,),S,((0,(1,0,0)),(0,(0,1,0))))
    assert vals[2]==1
    return checks,rows,vals


def split_phase():
    # Formal coefficients of eighth roots of unity; direct convolution.
    wx=(1,2,4,2); wy=(2,4,1,3)
    a=[0]*8; b=[0]*8; c=[0]*8
    for x in range(4):
        a[x*x%8]+=wx[x]
        b[3*x*x%8]+=wy[x]
        for y in range(4):
            c[(x*x+3*y*y)%8]+=wx[x]*wy[y]
    assert c==[sum(a[i]*b[(j-i)%8] for i in range(8)) for j in range(8)]
    return sum(c)


if __name__=="__main__":
    print("PASS marked pairing fixtures / admissible tuples / nontrivial splits:",*pair_fixtures())
    print("PASS two-node typed multilinear checks and spectator obstruction:",*two_node_and_tensor())
    print("PASS exact factorized quadratic phase total:",split_phase())
