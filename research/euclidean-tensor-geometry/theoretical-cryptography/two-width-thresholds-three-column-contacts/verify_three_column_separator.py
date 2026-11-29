#!/usr/bin/env python3
"""Literal three-column separator checks, including a hidden-orbit phase."""

from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from random import Random

rng = Random(563101)
INF = 10**6
P = ((0,1),(0,2),(1,2))
E = ((1,0,0),(0,1,0),(0,0,1))
slots = tuple(combinations_with_replacement(range(7),3))


def cross(a,b):
    return tuple(a[j]*b[k]-a[k]*b[j] for j,k in ((1,2),(2,0),(0,1)))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def wedge(A):
    if len(A)==1:
        return A[0]
    j=len(A)
    values=[]
    for rows in combinations(range(len(A[0])),j):
        V=[tuple(x[i] for i in rows) for x in A]
        values.append(V[0][0]*V[1][1]-V[0][1]*V[1][0] if j==2
                      else dot(cross(V[0],V[1]),V[2]))
    return tuple(values)


def val(x,p):
    if not x:
        return INF
    ans=0
    while x%p==0:
        ans+=1
        x//=p
    return ans


def v(A,p):
    return min(val(x,p) for x in wedge(A))


def H(x,p):
    pivot=next(i for i,a in enumerate(x) if a%p)
    return tuple(tuple(x[pivot]*(k==j)-x[j]*(k==pivot)
                       for k in range(3)) for j in range(3) if j!=pivot)


def mixed(T,d,D):
    if any(T.count(i)>1 for i in range(4,7)):
        return INF
    zero=T.count(0)
    planes=tuple(i-1 for i in T if 1<=i<=3)
    lines=tuple(P[i-4] for i in T if i>=4)
    if zero:
        if not lines:
            return 0
        if len(lines)==1:
            return d[lines[0]]
        return D
    if len(lines)==3:
        return 2*D
    if len(lines)==2:
        i,=set(lines[0])&set(lines[1])
        return D+d[tuple(sorted((i,planes[0])))] if i!=planes[0] else INF
    if len(lines)==1:
        a,b=planes
        j,k=lines[0]
        if a==b:
            return D if a not in (j,k) else INF
        return d[j,k]+d[a,b]
    if len(set(planes))==1:
        return INF
    if len(set(planes))==3:
        return min(d.values())
    return d[tuple(sorted(set(planes)))]


def check_table(X,p):
    d={ij:v(tuple(X[i] for i in ij),p) for ij in P}
    D=v(X,p)
    assert D<INF
    rows=(E,)+tuple(H(x,p) for x in X)+tuple((cross(X[i],X[j]),) for i,j in P)
    table={}
    for T in slots:
        actual=min(v(t,p) for t in product(*(rows[i] for i in T)))
        theory=mixed(T,d,D)
        assert actual==theory,(X,p,T,actual,theory)
        table[T]=theory
    return d,D,table


def check_tails(X,p,h,r,tests):
    d,D,table=check_table(X,p)
    # Preserve the first 3 rows only initially, then shear an actual lower row.
    def shear(x):
        x=list(x)
        while len(x)<r:
            x.append(0)
        if r>3:
            x[3]+=2*x[0]+x[2]
        if r>4:
            x[4]+=x[1]-x[3]
        return tuple(x)
    Y=tuple(map(shear,X))
    b=p**h
    actual=Counter()
    for w in product(range(b),repeat=r):
        depths=(v((w,),p),)+tuple(v((x,w),p) for x in Y)
        depths+=tuple(v((Y[i],Y[j],w),p) for i,j in P)
        actual[tuple(min(h,z) for z in depths)]+=1
    for a,S,T in tests:
        g=(a,)+S+T
        cost=max(sum(g[i] for i in G)-delta for G,delta in table.items() if delta<INF)
        comp=max((a,)+S+tuple(t-d[ij] for t,ij in zip(T,P)))
        v_tot=cost+(r-3)*comp
        theory=p**(h*r-v_tot)
        count=sum(N for sig,N in actual.items() if all(x>=y for x,y in zip(sig,g)))
        assert v_tot<=h*r and count==theory,(X,p,h,r,g,count,theory)
    return len(tests),len(actual)


def random_panels(p,h,r,count):
    z=0
    out=[]
    for _ in range(count):
        while True:
            X=tuple(tuple(rng.randrange(p**3) for _ in range(3)) for _ in range(3))
            if all(v((x,),p)==0 for x in X) and v(X,p)<INF:
                break
        # Every threshold equal is included, all others are independently sampled.
        tests=[(a,(s,)*3,(s,)*3) for a in (0,1) for s in range(h+1)]
        tests += [(a,tuple(rng.choices(range(h+1),k=3)),
                      tuple(rng.choices(range(h+1),k=3))) for a in (0,1) for _ in range(23)]
        a,b=check_tails(X,p,h,r,tests)
        z+=a
        out.append(b)
    return count,len(slots)*count,z,sum(out)


def hidden_phase():
    X=tuple((E[0],(1,5,0),(1,5*t,25)) for t in (2,3))
    a,b=map(lambda x:check_table(x,5),X)
    assert a==b
    assert tuple(a[0].values())==(1,1,1) and a[1]==3
    observations=[]
    for rowset in X:
        score=Counter()
        for w in product(range(25),repeat=3):
            if v((w,),5)>0:
                continue
            x=tuple(min(2,v((u,w),5)) for u in rowset)
            x+=tuple(min(2,v((rowset[i],rowset[j],w),5)) for i,j in P)
            score[x]+=1
        observations.append(score)
    assert observations[0]==observations[1]
    phase_count=0
    for u,v_ in product(range(25),repeat=2):
        if u%5==0 or v_%5!=u%5:
            continue
        for t in (2,3):
            assert (5*t*v_*pow(u+t*(v_-u),-1,25))%25==5*t
            phase_count+=1
    return len(observations[0]),sum(observations[0].values()),phase_count


def fourth_parent_boundary():
    all_rows=[]
    for b in (1,2):
        X=((1,0,0),(1,5,0),(1,0,5),(1,5,b*5))
        profile=tuple(v(Y,5) for t in (2,3) for Y in combinations(X,t))
        assert profile==(1,)*6+(2,)*4
        count=0
        for w in product(range(5),repeat=3):
            if not any(w):
                continue
            if v((X[0],X[1],w),5)>=2 and v((X[2],X[3],w),5)>=2:
                count+=1
        all_rows.append(count)
    assert all_rows==[24,4]
    return (*all_rows,5**3-1)


def parallelogram_cylinder(p,r):
    d=r-1
    P=(tuple(product(range(p),repeat=d)))
    anchor=P[0]
    A=lambda z:(1,)+tuple(p*u for u in z)
    X={z:A(z) for z in P}
    tester=[w for w in product(range(p),repeat=r) if v((X[anchor],w),p)==0]
    allowed={}
    for x,y in combinations(P,2):
        mask=0
        for w,W in enumerate(tester):
            if v((X[x],X[y],W),p)>=2:
                mask|=1<<w
        assert mask.bit_count()==p*(p-1)
        allowed[x,y]=allowed[y,x]=mask
    base=independent=total=0
    for x,y in product(P,repeat=2):
        if v((X[anchor],X[x],X[y]),p)!=2:
            continue
        independent+=1
        for z in P:
            if len({anchor,x,y,z})!=4:
                continue
            a,b,c=(anchor,x,y)
            assert all(v((X[s],X[t]),p)==1 for s,t in combinations((a,b,c,z),2))
            mult=1
            for s,t,u,w in ((a,b,c,z),(a,c,b,z),(a,z,b,c)):
                mult*=(allowed[s,t]&allowed[u,w]).bit_count()
            base+=bool(mult)
            total+=mult
    assert independent==(p**d-1)*(p**d-p)
    assert base==(independent if p==2 else 0)
    assert total==base*(p*(p-1))**3
    return independent,base,total,len(tester)


def pentagon_panel(m):
    p=3
    q=p**m
    low={1:(0,),2:(1,0),3:(1,2,0),4:(2,1,0,0)}[m]
    digits=[tuple(x//p**j%p for j in range(m)) for x in range(q)]
    powers=[p**j for j in range(m)]
    diff=[[sum((a-b)%p*z for a,b,z in zip(x,y,powers))
           for y in digits] for x in digits]
    mul=[[0]*q for _ in range(q)]
    for i,x in enumerate(digits):
        for j,y in enumerate(digits):
            z=[0]*(2*m-1)
            for k,a in enumerate(x):
                for l,b in enumerate(y):
                    z[k+l]=(z[k+l]+a*b)%p
            for k in range(2*m-2,m-1,-1):
                for l,a in enumerate(low):
                    z[k-m+l]=(z[k-m+l]-z[k]*a)%p
            mul[i][j]=sum(a*b for a,b in zip(z,powers))
    assert all(1 in row for row in mul[1:])
    O,X,Y=(0,0),(1,0),(0,1)
    def parallel(a,b,c,d):
        u=[diff[t][s] for s,t in zip(a,b)]
        v=[diff[t][s] for s,t in zip(c,d)]
        return mul[u[0]][v[1]]==mul[u[1]][v[0]]
    points=set(product(range(q),repeat=2))-{O,X,Y}
    cand_A=[A for A in points if parallel(O,X,Y,A)]
    cand_B=[B for B in points if parallel(O,Y,X,B)]
    count=0
    for A,B in product(cand_A,cand_B):
        if A==B:
            continue
        if parallel(O,B,X,A) and parallel(O,A,Y,B) and parallel(X,Y,A,B):
            count+=1
    assert len(cand_A)==len(cand_B)==q-1
    assert count==2*(m%2==0)
    assert sum(diff[diff[mul[t][t]][t]][1]==0 for t in range(q))==count
    return q,len(cand_A)*len(cand_B),count


if __name__=='__main__':
    for p,h,r,count in ((2,2,3,50),(3,2,3,35),(2,2,4,26),(2,2,5,12)):
        print('mixed table and tails',p,h,r,*random_panels(p,h,r,count))
    print('nonequivalent same-tail Z5 triples',*hidden_phase())
    print('four old labels, unequal tail from same state',*fourth_parent_boundary())
    for p,r in ((2,3),(3,3),(5,3),(2,4),(3,4)):
        print('deep width-four cylinder',p,r,*parallelogram_cylinder(p,r))
    for m in range(1,5):
        print('affine pentagon within residue prime 3',*pentagon_panel(m))
