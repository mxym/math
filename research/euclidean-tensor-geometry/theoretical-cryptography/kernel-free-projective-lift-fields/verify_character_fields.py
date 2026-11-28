"""Exact phase stabilizers in finite cyclotomic-radical Galois groups."""
from itertools import product
from math import gcd, lcm, prod


def jacobi(a,b):
    s=1
    a%=b
    while a:
        while a%2==0:
            a//=2
            if b%8 in (3,5):
                s=-s
        if a%4==b%4==3:
            s=-s
        a,b=b%a,a
    return s if b==1 else 0


def panel(mods,z,rad,delta):
    ns=tuple(n for n,a in rad)
    n=lcm(*ns)
    q=lcm(2,*mods,*ns,*(a if a%4==1 else 4*a for k,a in rad if k%2==0))
    U=tuple(u for u in range(1,q) if gcd(u,q)==1)
    tw=tuple(j for j,k in enumerate(ns) if k%2==0)
    bits={u:tuple(jacobi(rad[j][1],u)==-1 for j in tw) for u in U}
    G=tuple((x,u) for x in product(*(range(m) for m in ns))
            for u in U if tuple(bool(x[j]&1) for j in tw)==bits[u])
    center={(x,u) for x,u in G if (u-1)%n==0 and all(2*t%m==0 for t,m in zip(x,ns))}
    h=prod(m//gcd(m,2) for m in ns)
    assert len(G)==len(U)*h
    A=list(product(*(range(m) for m in mods)))

    def image(a):
        return tuple(sum(x*d[j] for x,d in zip(a,delta))%m for j,m in enumerate(ns))
    assert len({image(a) for a in A})==prod(ns)
    assert not any(image(z))
    assert all(2*t%m==0 for t,m in zip(z,mods))
    B=[a for a in A if all(2*t%m==0 for t,m in zip(image(a),ns))]
    K=[a for a in B if not any(image(a))]
    lift=[]
    for j in tw:
        c=tuple(m//2 if i==j else 0 for i,m in enumerate(ns))
        lift.append(next(a for a in B if image(a)==c))
    degree_cache={}
    def N(l):
        if l not in degree_cache:
            degree_cache[l]=len(U)//sum((u-1)%l==0 and not any(bits[u]) for u in U)
        return degree_cache[l]

    outcomes={}
    for k in A:
        phase=tuple(t*q//m for t,m in zip(k,mods))
        if sum(x*t for x,t in zip(z,phase))%q != q//2:
            continue
        H={(x,u) for x,u in G
           if all(((u-1)*p+sum(d*t*(q//m) for d,t,m in zip(v,x,ns)))%q==0
                  for p,v in zip(phase,delta))}
        assert H
        outcomes[phase]=len(G)//len(H),len(G)//len(H&center)

    pairs=set()
    checked=0
    q2=q&-q
    for phase, exact in outcomes.items():
        proj=tuple(x*(q//q2)*pow(q//q2,-1,q2)%q for x in phase)
        assert all(a<=b for a,b in zip(outcomes[proj],exact))
        if proj!=phase:
            continue
        def val(a):
            return sum(x*t for x,t in zip(a,phase))%q
        b=q//gcd(q,*(val(a) for a in B))
        k=q//gcd(q,*(val(a) for a in K))
        assert b>=2 and k in (b,b//2)
        out=[]
        for s0,m in ((1,b),(n,q//gcd(q,*phase))):
            low=lcm(s0,m//2)
            high=lcm(s0,m)
            if b<m or s0%m==0:
                d=N(low)
            elif k==m:
                d=N(high)
            else:
                eps=tuple(bool((val(a)//(q//m))&1) for a in lift)
                compatible=any((u-1)%low==0 and (u-1)%m==m//2 and bits[u]==eps
                               for u in U)
                d=N(high)//(2 if compatible else 1)
            out.append(h*d)
        assert tuple(out)==exact,(mods,z,rad,delta,phase,exact,out)
        checked+=1
        pairs.add(tuple(out))
    if not outcomes:
        return None,None,len(outcomes),checked,len(pairs)
    return min(v[0] for v in outcomes.values()),min(v[1] for v in outcomes.values()),len(outcomes),checked,len(pairs)


def main():
    examples=[
       ((2,2),(0,0),(),((),()),(None,None)),
       ((2,3),(1,0),((3,2),),((0,),(1,)),(3,6)),
       ((4,),(2,),(),((),),(2,2)),
       ((4,),(2,),((2,2),),((1,),),(2,2)),
       ((8,),(4,),((2,2),),((1,),),(2,2)),
       ((16,),(8,),((2,2),),((1,),),(8,8)),
       ((4,8),(2,0),((2,2),),((0,),(1,)),(2,2)),
       ((4,9),(2,0),((6,3),),((3,),(2,)),(6,6)),
       ((4,9),(2,0),((6,21),),((3,),(2,)),(6,12)),
       ((4,8,3),(2,0,0),((2,2),(4,5),(3,7)),((0,0,0),(1,1,0),(0,0,1)),None),
       ((4,8,2),(2,0,0),((4,5),(2,2)),((0,0),(1,0),(0,1)),(16,16)),
    ]
    # The mixed image really has independent C2 and C4 coordinates.
    a=list(examples[9]);a[3]=((1,2,0),(1,1,0),(0,0,1));examples[9]=tuple(a)
    for mods,z,rad,delta,ans in examples:
        r=panel(mods,z,rad,delta)
        if ans is not None:
            assert r[:2]==ans,(mods,z,rad,r,ans)
        print(mods,z,rad,*r)

    total=[0,0,0]
    for m0,m1 in product((2,4,8),repeat=2):
        for n in (1,2,4,8):
            for x,y in product(range(n),repeat=2):
                if m0//2*x%n or m1*y%n or gcd(n,x,y)>1:
                    continue
                for a in ((2,5) if n>1 else (2,)):
                    row=panel((m0,m1),(m0//2,0),((n,a),) if n>1 else (),
                              ((x,),(y,)) if n>1 else ((),()))
                    total[0]+=1
                    total[1]+=row[2]
                    total[2]+=row[3]
    print("finite parameter panels, all detecting characters, dyadic exact comparisons:",*total)


if __name__=="__main__":
    main()
