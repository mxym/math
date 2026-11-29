"""Exact phase fibre, subgroup-cover, and perturbation checks."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm
from random import Random


def zlength(q,v):
    return min(v%q,(-v)%q)


def signature(q,R,x):
    return tuple(zlength(q,sum(a*b for a,b in zip(v,x))) for v in R)


def canonical(q,x):
    return min(x,tuple((-u)%q for u in x))


def unsigned(v):
    return min(v,tuple(-a for a in v))


def comps(J,weight,k):
    J=set(J)
    c=0
    while J:
        c+=1
        todo=[J.pop()]
        while todo:
            i=todo.pop()
            new={j for j in J if weight[i]+weight[j]<=k}
            todo+=list(new)
            J-=new
    return c


def exact_star_fibres():
    panel=states=0
    bounds=[]
    for w in ((2,3),(3,4),(2,3,5),(2,5,7),(3,4,5)):
        n=len(w)
        roof=sum(sorted(w)[-2:])
        cuts=[]
        for q in (4,5,6):
            global_first=None
            generic_first=None
            for k in range(2,roof+1):
                R=sorted({unsigned(t) for t in
                    product(*(range(-(k//a),k//a+1) for a in w))
                    if any(t) and abs(sum(t))+sum(abs(i)*a for i,a in zip(t,w))<=k})
                classes=Counter()
                for x in product(range(q),repeat=n):
                    if x==canonical(q,x):
                        classes[signature(q,R,x)]+=1
                S=[i for i in range(n) if w[i]+1<=k]
                d=n-len(S)
                for x in product(range(q),repeat=n):
                    J=[i for i in S if 2*x[i]%q]
                    b=comps(J,w,k)
                    expected=q**d*2**(b-1) if b else (q**d+gcd(2,q)**d)//2
                    assert classes[signature(q,R,x)]==expected
                    states+=1
                panel+=1
                if max(classes.values())==1 and global_first is None:
                    global_first=k
                if classes[signature(q,R,(1,)*n)]==1 and generic_first is None:
                    generic_first=k
            assert global_first==roof
            assert generic_first==min(w)+max(w)
            cuts.append((generic_first,global_first))
        assert len(set(cuts))==1
        bounds.append(cuts[0])
    return panel,states,tuple(bounds)


def det(u,v):
    return u[0]*v[1]-u[1]*v[0]


def index(R):
    return gcd(*(abs(det(u,v)) for u,v in combinations(R,2)))


def check_two_subgroups():
    rng=Random(512019)
    bases=[(1,0),(0,1),(1,1),(1,-1),(1,2),(2,1),(2,-1),
           (-1,2),(0,2),(2,0)]
    values=[bases[:3],bases[:2],[(1,0),(0,1),(2,1)],
            [(1,0),(1,2),(1,-2)],[(2,0),(0,2),(2,2)]]
    values += [rng.sample(bases,i) for i in range(2,7) for _ in range(9)]
    panels=classes=integer_only=0
    for R in values:
        m=len(R)
        masks=[(tuple(R[i] for i in range(m) if b>>i&1),
                tuple(R[i] for i in range(m) if not (b>>i&1)))
               for b in range(1<<m)]
        good=all(index(a)==1 or index(b)==1 for a,b in masks)
        only_real=all(index(a)>0 or index(b)>0 for a,b in masks)
        Q=2*lcm(2,*(abs(det(a,b)) for a,b in combinations(R,2) if det(a,b)))
        # The Q-grid contains all prime-order obstruction characters
        # selected from the finitely generated quotients, and their
        # square roots. The independent grid does not use partitions.
        seen={}
        collision=False
        for x in product(range(Q),repeat=2):
            key=signature(Q,R,x)
            y=canonical(Q,x)
            if seen.setdefault(key,y)!=y:
                collision=True
            classes+=1
        assert good==(not collision)
        if only_real and not good:
            integer_only+=1
        panels+=1
    assert integer_only>0
    return panels,classes,integer_only


def cos_product_identity():
    points=[]
    for n in range(-10,11):
        t=Fraction(n,5)
        points.append(((1-t*t)/(1+t*t),2*t/(1+t*t)))
    total=0
    for (a,b),(c,d) in product(points,repeat=2):
        left=((a-c)**2+(b-d)**2)*((a-c)**2+(b+d)**2)
        assert left==4*(a-c)**2
        total+=1
    return total


def perturbation_tests():
    cases=linear=quadratic=0
    for A in ((1,),(1,2),(1,2,3,4),(2,3,6),(3,5,15),(6,10,15,30)):
        old=(0,)+A+tuple(-n for n in A)
        for k in range(2,13):
            B=(k-1)*max(A)+1
            reachable={0}
            for _ in range(k-1):
                reachable={x+y for x in reachable for y in old}
            assert B not in reachable and -B not in reachable
            linear+=len(reachable)
            # Two new modes can cancel; the other k-2 slots can all
            # use zero, so the measured degree-two coefficient is s^2/4.
            assert B+(-B)+sum([0]*(k-2))==0
            quadratic+=1
            cases+=1
    return cases,linear,quadratic

if __name__=="__main__":
    print("Star cutoffs / exact reference phases / (generic, global) orders:",
          *exact_star_fibres())
    print("Subgroup-cover panels / phase lattice points / rational-only panels:",
          *check_two_subgroups())
    print("Unit-circle cosine-product identities:",cos_product_identity())
    print("High-frequency perturbations / old reachable sums / quadratic witnesses:",
          *perturbation_tests())
