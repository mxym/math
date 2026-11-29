#!/usr/bin/env python3
"""Pointed centralizer and arithmetic affine-lift fixtures in exact grids."""
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm,prod
from random import Random

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def tor(a): return a%1
def plus(x,y): return tuple(tor(a+b) for a,b in zip(x,y))
def minus(x,y): return tuple(tor(a-b) for a,b in zip(x,y))
def axes(d): return [tuple(int(i==j) for i in range(d)) for j in range(d)]
def pointed(blocks,orders,twists,q):
    d=len(orders); c=len(blocks); unit=axes(d)
    who={i:h for h,S in enumerate(blocks) for i in S}
    units=[(who[i],u) for i,u in enumerate(unit)]
    directions=units+[(h,tuple(int(i in S) for i in range(d))) for h,S in enumerate(blocks) if len(S)>1]
    K=list(product(*(range(v) for v in orders)))
    eta=[F(t,m) for t,m in zip(twists,orders)]
    Ds=[]
    for h,u in directions:
        K_u={tor(dot(u,[F(t,m) for t,m in zip(a,orders)])) for a in K}
        D={ (F(j,q[h]),tor(F(j,q[h])*dot(u,eta)+k))
            for j in range(q[h]) for k in K_u}
        for x,y in product(D,D): assert plus(x,y) in D
        Ds.append(D)
    # Compute phase stabilizers by differences and actual set equality,
    # without using that the constructed roster is a subgroup.
    G=[]
    for D in Ds:
        x=min(D)
        candidates={minus(y,x) for y in D}
        G.append({z for z in candidates if {plus(y,z) for y in D}==D})
    m=lcm(*(len(g) for g in G))
    Gm=[]
    for g in G:
        assert all((m*x).denominator==(m*y).denominator==1 for x,y in g)
        Gm.append({(int(m*x),int(m*y)) for x,y in g})
    got=set()
    for k in product(range(m),repeat=c):
        second=[[a for b,a in Gm[i] if b==k[who[i]]] for i in range(d)]
        for a in product(*second):
            if all((k[h],dot(u,a)%m) in g for (h,u),g in zip(directions,Gm)):
                got.add((k,a))
    want=set()
    for ks in product(*(range(v) for v in q)):
        k=tuple(F(m*z,v) for z,v in zip(ks,q))
        for Kp in K:
            a=tuple(tor(F(ks[who[i]],q[who[i]])*eta[i]+F(z,orders[i]))*m for i,z in enumerate(Kp))
            assert all(x.denominator==1 for x in k+a)
            want.add((k,a))
    assert got==want and len(got)==prod(q)*len(K)
    assert sum(not any(k) for k,a in got)==len(K)
    roots=0
    for e in range(2,10):
        actual=(m%e==0 and any(all(x==m//e for x in k) and not any(e*y%m for y in a) for k,a in got))
        expected=(all(v%e==0 for v in q) and all(z%gcd(v,e)==0 for z,v in zip(twists,orders)))
        assert actual==expected
        roots+=actual
    return len(Ds),m,len(got),len(K),roots

def compatible(e):
    # The real torus graph for primitive rows e_1,e_2,e_1+e_2.
    a,b,c=[x-y-z for x,y,z in zip(e[2],e[0],e[1])]
    y=(a.denominator==b.denominator==c.denominator==1)
    y2=False
    for j in range(-4,5):
        for k in range(-4,5):
            for s in range(-4,5):
                if a+s-j==0 and b+s-k==0 and c.denominator==1:
                    y2=True
    assert y==y2
    if y:
        for shift in range(-3,4):
            j,k,s=a+shift,b+shift,shift
            assert a+s-j==b+s-k==0
    return y
def cross_dimension():
    # B^T(1)=m*(1,-1,1): the source may contain whole or partial
    # inverse residue fibres in the sheared observed direction.
    theta=(1,-1,1)
    assert gcd(*theta)==1
    count=0
    for m in range(1,13):
        for h in range(1,10):
            y=(F(h,11),F(h,13))
            source={(y[0],tor((y[1]+j)/m)) for j in range(m)}
            if h%3==0: source.remove(min(source))
            images={ (a,tor(m*b)) for a,b in source }
            full={w for w in images if sum((a,tor(m*b))==w for a,b in source)==m}
            assert (y in full)==(h%3!=0)
            count+=1
    return count

def main():
    rows=index=torsion=roots=0
    fixtures=[
        ([(0,)],[2],[1],[2]),
        ([(0,)],[2],[0],[2]),
        ([(0,1)],[2,3],[1,0],[3]),
        ([(0,1)],[2,2],[1,1],[4]),
        ([(0,),(1,2)],[2,3,1],[0,0,0],[2,3]),
        ([(0,1),(2,3)],[1,2,1,2],[0,0,0,1],[4,2]),
        ([(0,1,2)],[1,1,1],[0,0,0],[1]),
        ([(0,),(1,),(2,)],[1,1,1],[0,0,0],[1,1,1]),
    ]
    rng=Random(377)
    for _ in range(36):
        d=rng.randrange(1,5); c=rng.randrange(1,min(d,2)+1)
        blocks=[tuple(i for i in range(d) if i%c==k) for k in range(c)]
        order=[rng.choice([1,2,3]) for _ in range(d)]
        eta=[rng.randrange(q) for q in order]
        q=[rng.choice([1,2,3,4]) for _ in range(c)]
        fixtures.append((blocks,order,eta,q))
    for data in fixtures:
        r,m,i,t,root=pointed(*data)
        rows+=r; index+=i; torsion+=t; roots+=root
    assert pointed(*fixtures[0])[-1]==0 and pointed(*fixtures[1])[-1]==1
    print(f"pointed panels/directions/shift-subgroup indices/torsion points/roots={len(fixtures)}/{rows}/{index}/{torsion}/{roots}")
    tests=good=0
    for _ in range(512):
        ab=[[F(rng.randrange(-3,4),2) for _ in range(3)] for _ in range(2)]
        h=[F(rng.randrange(-4,5),rng.choice([1,2])) for _ in range(3)]
        c=[a+b+k for a,b,k in zip(*ab,h)]
        good+=compatible(ab+[c])
        tests+=1
    print(f"affine phase assignments/compatible/sheared quotient tests={tests}/{good}/{cross_dimension()}")
if __name__=="__main__": main()
