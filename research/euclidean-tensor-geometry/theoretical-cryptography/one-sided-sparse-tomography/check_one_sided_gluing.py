#!/usr/bin/env python3
"""Finite rational checks for decorated optimal plans and the noisy grid."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random


def dot(a, b):
    return sum(x*y for x,y in zip(a,b))


def linf(v):
    return max(v, default=0)


def lp_dist(x,y):
    return sum(abs(a-b) for a,b in zip(x,y))


def plans(x, a, y, b):
    # Monotone transport in one dimension for every p>=1, by direct matching.
    A = list(a)
    B = list(b)
    I = sorted(range(len(x)), key=x.__getitem__)
    J = sorted(range(len(y)), key=y.__getitem__)
    f = [[Q(0)]*len(y) for _ in x]
    i = j = 0
    while i < len(I) and j < len(J):
        u,v=I[i],J[j]
        am=min(A[u],B[v])
        f[u][v]+=am
        A[u]-=am
        B[v]-=am
        i += A[u]==0
        j += B[v]==0
    assert not any(A+B)
    assert [sum(row) for row in f] == list(a)
    assert [sum(row[j] for row in f) for j in range(len(y))] == list(b)
    return f


def kernel_column_vector(columns):
    H = list(map(list,zip(*columns)))
    H = [list(map(Q,row)) for row in H]
    r = 0
    pivots=[]
    for c in range(len(columns)):
        cand=next((j for j in range(r,len(H)) if H[j][c]),None)
        if cand is None:
            continue
        H[r],H[cand]=H[cand],H[r]
        piv = H[r][c]
        H[r]=[v/piv for v in H[r]]
        for j in range(len(H)):
            if j != r:
                factor=H[j][c]
                H[j]=[x-factor*y for x,y in zip(H[j],H[r])]
        pivots.append(c)
        r += 1
    free=next((c for c in range(len(columns)) if c not in pivots),None)
    if free is None:
        return None
    v=[Q(0)]*len(columns)
    v[free]=1
    for row,c in enumerate(pivots):
        v[c]=-H[row][free]
    assert all(not dot(row,v) for row in zip(*columns))
    return v


def extremes(w, cols):
    active=[u for u,z in w.items() if z]
    h=kernel_column_vector([cols[u] for u in active])
    if h is None:
        return [(Q(1),{u:w[u] for u in active})]
    assert min(h)<0<max(h)
    a=min(w[u]/(-x) for u,x in zip(active,h) if x<0)
    b=min(w[u]/x for u,x in zip(active,h) if x>0)
    plus={u:w[u]+a*x for u,x in zip(active,h)}
    minus={u:w[u]-b*x for u,x in zip(active,h)}
    assert min(plus.values())>=0 and min(minus.values())>=0
    return ([(r*b/(a+b),v) for r,v in extremes(plus,cols)]
            +[(r*a/(a+b),v) for r,v in extremes(minus,cols)])


def to_prob(weights):
    return [Q(w,sum(weights)) for w in weights]


def projected(points, weights, direction):
    counts=Counter()
    for x,a in zip(points,weights):
        counts[dot(x,direction)]+=a
    ys=sorted(counts)
    return ys,[counts[y] for y in ys]


def main():
    rng=Random(741940)
    dirs=[(1,0),(0,1),(1,1)]
    cases=vertices=checks=marks=0
    for n in range(3,7):
        for _ in range(48):
            truth = [(0,0),(rng.randrange(-3,4),rng.randrange(-3,4))]
            tw = to_prob([rng.randrange(1,8),rng.randrange(1,8)])
            rival = [(rng.randrange(-4,5),rng.randrange(-4,5)) for _ in range(n)]
            rw = to_prob([rng.randrange(1,10) for _ in range(n)])
            target = [projected(truth,tw,d) for d in dirs]
            cards = [len(pts) for pts,_ in target]
            couplings = [plans([dot(d,x) for x in rival],rw,pts,masses)
                         for d,(pts,masses) in zip(dirs,target)]
            joint=[]
            w=Counter()
            cols={}
            for u in product(*(range(c) for c in cards)):
                cols[u]=(1,)+tuple(int(t==v) for t,c in zip(u,cards) for v in range(c-1))
                val=tuple(pts[t] for t,(pts,_) in zip(u,target))
                x=val[:2] # J is projection on the first two slots.
                decorated=tuple(abs(dot(d,x)-t) for d,t in zip(dirs,val))
                for i,y in enumerate(rival):
                    f=prod(c[i][v] for c,v in zip(couplings,u))/rw[i]**2
                    if f:
                        joint.append((u,f,lp_dist(x,y),tuple(abs(dot(d,y)-t)
                                                            for d,t in zip(dirs,val)),
                                                            decorated))
                        w[u]+=f
                        for j in range(len(dirs)):
                            marks += 1
            assert sum(w.values())==1
            V=extremes(w,cols)
            r=len(next(iter(cols.values())))
            assert sum(a for a,_ in V)==1
            assert all(sum(a*u.get(t,0) for a,u in V)==w[t] for t in cols)
            rhs=[sum(w[t]*cols[t][j] for t in cols) for j in range(r)]
            costs={u:ds for u,_,_,_,ds in joint}
            for _,v in V:
                assert len(v)<=r
                assert [sum(v.get(t,0)*cols[t][j] for t in cols) for j in range(r)]==rhs
                for j,(_,ms) in enumerate(target):
                    assert [sum(v[t] for t in v if t[j]==h) for h in range(cards[j])]==ms
                vertices+=1

            for p in (1,2,3):
                expected=sum(f*sum(e**p for e in es) for _,f,_,es,_ in joint)
                base=sum(c[i][h]*abs(dot(d,rival[i])-z)**p for d,c,(pts,_) in
                         zip(dirs,couplings,target) for i in range(n) for h,z in enumerate(pts))
                assert expected==base
                assert sum(f*dist**p for _,f,dist,_,_ in joint)<=2**p*base
                decorated=sum(a*sum(v[t]*sum(e**p for e in costs[t]) for t in v)
                              for a,v in V)
                assert decorated==sum(f*sum(e**p for e in ds) for _,f,_,_,ds in joint)
                assert decorated<=7**p*base
                checks+=1
            D=max(linf(es) for _,_,_,es,_ in joint)
            assert max(dist for _,_,dist,_,_ in joint) <= 2*D
            assert all(linf(costs[t])<=7*D for _,v in V for t in v)
            checks+=1
            cases+=1

    # Exact positive noise with a simple independent LP certificate:
    # the sum view of every grid point lies in {0,a,b,a+b};
    # for 0<eps<1 its distance to each noisy site is at least eps,
    # and the original two-atom law attains this lower bound.
    lp_panels=0
    for a,b in product(range(2,8), repeat=2):
        grid=list(product((0,a),(0,b)))
        sums={x+y for x,y in grid}
        for t in range(2,9):
            eps=Q(1,t)
            noisy=(eps,a+b+eps)
            for p in (1,2,3):
                assert all(min(abs(z-u)**p for z in sums)==eps**p for u in noisy)
                original=[(0,0),(a,b)]
                mass=[Q(t-1,t),Q(1,t)]
                plan=plans([x+y for x,y in original],mass,noisy,mass)
                assert sum(plan[i][j]*abs(sum(original[i])-noisy[j])**p
                           for i,j in product(range(2), repeat=2))==eps**p
                lp_panels+=1

    print(f"Decorated couplings / bounded-support extremes / power and max checks: {cases} / {vertices} / {checks}")
    print(f"Recorded marginal labels / exactly certified inconsistent-grid optima: {marks} / {lp_panels}")


if __name__ == "__main__":
    main()
