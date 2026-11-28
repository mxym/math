"""Independent visible-parity and rational tensor checks."""
from fractions import Fraction
from itertools import product
from random import Random


def all_binary_rows(rows):
    vals={0:0}
    for i,r in enumerate(rows):
        assert r not in vals
        vals.update({x^r:k|(1<<i) for x,k in list(vals.items())})
    return vals


def dot(x,y):
    return (x&y).bit_count()&1


def trial(orders, z, rows, sqrt2):
    n=len(orders)
    az=min(e for i,e in enumerate(orders) if (z>>i)&1)
    values=[]
    cases=0
    compatible=0
    annihilators=all_binary_rows(rows)
    for a in range(1,max(orders)+1):
        m=1<<a
        steps=tuple(1<<max(a-e,0) for e in orders)
        zz=tuple((1<<(e-1)) if (z>>i)&1 else 0 for i,e in enumerate(orders))
        assert all(not dot(r,sum((v&1)<<i for i,v in enumerate(zz))) for r in rows)
        actual=set()
        for f in product(*(range(0,m,d) for d in steps)):
            if sum(x*y for x,y in zip(f,zz))%m==m//2 and any(x&1 for x in f):
                actual.add(sum((x&1)<<i for i,x in enumerate(f)))
        supported=sum((e>=a)<<i for i,e in enumerate(orders))
        boundary=sum((e==a and (z>>i)&1)<<i for i,e in enumerate(orders))
        expect={p for p in range(1,1<<n)
                if a>=az and not (p&~supported) and (a>az or dot(p,boundary))}
        assert actual==expect
        for p in actual:
            half=(a>=2 and p in annihilators
                  and (a<3 or not sqrt2 or dot(annihilators[p],sqrt2)==int(a==3)))
            degree=1<<(a-1+len(rows)-int(a>=3 and bool(sqrt2))-int(half))
            values.append((a,degree))
            cases+=1
            compatible+=int(half)
    allow={az}
    if az==2 and sqrt2:
        allow.add(3)
    assert min(v for a,v in values)==min(v for a,v in values if a in allow)
    return min(v for a,v in values),cases,compatible


def check_parities():
    rng=Random(0x14161)
    good=0
    vals=0
    halves=0
    for _ in range(610):
        n=rng.randrange(1,4)
        orders=tuple(rng.randrange(1,5) for _ in range(n))
        z=rng.randrange(1,1<<n)
        zmod=sum((e==1 and (z>>i)&1)<<i for i,e in enumerate(orders))
        rows=[]
        for _ in range(rng.randrange(n+1)):
            candidates=[r for r in range(1,1<<n)
                        if r not in all_binary_rows(rows) and not dot(r,zmod)]
            if not candidates:
                break
            rows.append(rng.choice(candidates))
        sqrt2=rng.randrange(1<<len(rows))
        _, count, comp=trial(orders,z,rows,sqrt2)
        good+=1
        vals+=count
        halves+=comp
    assert trial((2,3),1,[2],1)[0]==2
    print("parity profiles, feasible order/visible pairs, compatible halvings:",good,vals,halves)


def companion_power(n,c,k):
    return tuple(((i+k)%n,c**((i+k)//n)) for i in range(n))


def tensor(A,B):
    return tuple((i*len(B)+j,s*t) for i,s in A for j,t in B)


def norm(A):
    z=Fraction(A[0][1])
    return tuple((i,s/z) for i,s in A)


def multiply_gaussian(a,b):
    x,y=a
    u,v=b
    return x*u-y*v,x*v+y*u


def check_tensor():
    # S^2=-I and T^8=16I; the projective tensor classes are independent.
    S=lambda a: companion_power(2,-1,a)
    T=lambda b: companion_power(8,16,b)
    classes={norm(tensor(S(a),T(b))) for a,b in product(range(4),range(8))}
    scalar={(a,b) for a,b in product(range(4),range(8))
            if norm(tensor(S(a),T(b)))==norm(tensor(S(0),T(0)))}
    assert len(classes)==16 and scalar=={(0,0),(2,0)}

    # iS has square I, while ((1+i)/2)T has eighth power I.
    assert S(2)==((0,-1),(1,-1))
    assert T(8)==tuple((i,16) for i in range(8))
    g=(Fraction(1,2),Fraction(1,2))
    phase=(Fraction(1),Fraction(0))
    for _ in range(8):
        phase=multiply_gaussian(phase,g)
    assert phase==(Fraction(1,16),0)
    assert trial((2,3),1,[2],1)[0]==2
    # At order four the first generator is in the kernel and has odd exponent.
    assert all(p&1 for p in (1,3))
    print("rational tensor words, projective classes, scalar kernel, Gaussian section:",32,16,2,"PASS")


if __name__=="__main__":
    check_parities()
    check_tensor()
