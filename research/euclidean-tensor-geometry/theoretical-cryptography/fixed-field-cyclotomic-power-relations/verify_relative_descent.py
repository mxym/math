"""Exact quadratic descent and finite cyclotomic defect comparisons."""
from fractions import Fraction as F
from itertools import permutations, product
from math import gcd, isqrt, lcm
from random import Random


def E(a,b=0):return F(a),F(b)

def mul(x,y):
    a,b=x;c,d=y
    return a*c+2*b*d,a*d+b*c

def cj(x):return x[0],-x[1]

def nm(x):return x[0]**2-2*x[1]**2

def scale(x,s):return x[0]*s,x[1]*s

def inv(x):return scale(cj(x),1/nm(x))

def sqQ(x):
    if x<0:return None
    a,b=isqrt(x.numerator),isqrt(x.denominator)
    return F(a,b) if F(a,b)**2==x else None


def root(x):
    a,b=x
    if not b:
        c=sqQ(a)
        if c is not None:return E(c)
        c=sqQ(a/2)
        return None if c is None else E(0,c)
    z=sqQ(nm(x))
    if z is None:return None
    for c in (z,-z):
        u=sqQ((a+c)/2)
        if u:
            v=b/(2*u)
            r=E(u,v)
            if mul(r,r)==x:return r
    return None


def rational_descent(a):
    b=root(mul(cj(a),inv(a)))
    if b is None:return False,None
    sign=mul(b,cj(b))
    assert sign in (E(1),E(-1))
    if sign==E(-1):return False,None
    # Solve sigma(y)=b*y directly via y=x+sigma(x)/b.
    y=None
    for x in (E(1),E(0,1)):
        z=mul(cj(x),inv(b))
        y=E(x[0]+z[0],x[1]+z[1])
        if y!=E(0):break
    assert y!=E(0)
    q=mul(a,inv(mul(y,y)))
    assert q[1]==0 and scale(mul(y,y),q[0])==a
    return True,(q[0],y)


def check_quadratic():
    theta=E(2,1)
    assert root(mul(cj(theta),inv(theta))) in (E(-1,1),E(1,-1))
    assert rational_descent(theta)==(False,None)
    good=ex=0
    rng=Random(0xC1C)
    for _ in range(2500):
        a=E(F(rng.randrange(-100,101),rng.randrange(1,16)),
            F(rng.randrange(-100,101),rng.randrange(1,16)))
        if a==E(0):continue
        rat,_=rational_descent(a)
        assert rat==(sqQ(nm(a)) is not None)
        extra=rat or rational_descent(mul(a,theta))[0]
        assert extra==(rat or sqQ(nm(a)/2) is not None)
        good+=1
        ex+=extra
    vectors=0
    for _ in range(100):
        L=[E(rng.choice((-1,1,2,3,5,7))) for _ in range(4)]+[theta,cj(theta)]
        scalars={}
        for bits in product((0,1),repeat=len(L)):
            a=E(1)
            for b,z in zip(bits,L):
                if b:a=mul(a,z)
            scalars[bits]=rational_descent(a)[0]
            assert rational_descent(a)[0] or rational_descent(mul(a,theta))[0]
        assert sum(scalars.values())==32
        vectors+=len(scalars)
    print("quadratic sign cocycle, relative cyclotomic matches, joint squareclass fibres:",good,ex,vectors)


def units(n):
    return [u for u in range(n) if gcd(u,n)==1]


def subgroups(U,n):
    ans={frozenset({1%n})}
    todo=list(ans)
    while todo:
        H=todo.pop()
        for u in U:
            if u in H:continue
            A=set(H)
            k=u
            while k not in H:
                A.update(k*h%n for h in H)
                k=k*u%n
            A=frozenset(A)
            if A not in ans:
                ans.add(A)
                todo.append(A)
    return ans


def ppowers(n):
    r=[]
    p=2
    while p*p<=n:
        q=1
        while n%p==0:
            n//=p
            q*=p
        if q>1:r.append(q)
        p+=1
    if n>1:r.append(n)
    return r


def dim(m):
    assert m>0 and m&(m-1)==0
    return m.bit_length()-1


def check_defect():
    count=pos=0
    for n in (1,2,3,4,5,7,8,12,15,16,20,24,28,32,40,56,60,72,80,105):
        U=units(n)
        qq=ppowers(n)
        proj_torsion={u for u in U if all(u%q in (1,q-1) for q in qq)}
        e=(n&-n).bit_length()-1
        M=lcm(n,1<<max(3,e+1))
        V=units(M)
        sq={v*v%M for v in V}
        for H in subgroups(U,n):
            Q2=sum(u*u%n in H for u in U)//len(H)
            tors=len(proj_torsion)//len(proj_torsion&set(H))
            pred=dim(Q2)-dim(tors)
            L={v for v in V if v%n in H}
            lhs=len(L&sq)//len({v*v%M for v in L})
            assert pred==dim(lhs),(n,H)
            count+=1
            pos+=pred>0
    H={1,7}
    L={v for v in units(16) if v%8 in H}
    assert L=={1,7,9,15} and all(v*v%16==1 for v in L)
    print("unit-group conductor subspaces and nonzero finite defects:",count,pos)


def check_nonnormal():
    def val(x):return x**4-4*x**3-4*x*x+3*x+1
    assert [val(a)*val(b)<0 for a,b in [(-2,-1),(-1,0),(0,1),(4,5)]]==[True]*4
    assert val(0)%2==val(1)%2==1
    # Evaluate x^4+x+1 in F_2[x]/(x^2+x+1); this is the only quadratic to test.
    def mod2mul(a,b):
        p=0
        while b:
            if b&1:p^=a
            b>>=1
            a<<=1
            if a&4:a^=7
        return p
    assert mod2mul(mod2mul(2,2),mod2mul(2,2)) ^ 2 ^ 1 == 1
    assert val(1)%3==0 and val(0)%3 and val(2)%3 and (1**3+1)%3
    Id=(0,1,2,3);h=(1,0,3,2)
    G=list(permutations(Id));ix={g:i for i,g in enumerate(G)}
    def compose(g,k):return tuple(g[x] for x in k)
    vv={g:int(g==h) for g in G}
    # A coboundary d(v) makes the unconstrained obstruction 0;
    # changing v to vanish on h is impossible by evaluating a commutator.
    def inverse(g):return tuple(g.index(i) for i in Id)
    assert compose(h,h)==Id and h!=Id
    assert any(compose(compose(compose(g,k),inverse(g)),inverse(k))==h
               for g,k in product(G,repeat=2))
    assert {g for g in (Id,h) if all(compose(compose(k,g),inverse(k)) in (Id,h) for k in G)}=={Id}
    equations=[]
    for g,k in product(G,repeat=2):
        gk=compose(g,k)
        equations.append(((1<<ix[g])^(1<<ix[k])^(1<<ix[gk]),vv[g]^vv[k]^vv[gk]))
    def possible(rows):
        D={}
        for a,b in rows:
            while a and a.bit_length() in D:
                x,y=D[a.bit_length()]
                a^=x;b^=y
            if not a:
                if b:return False
            else:D[a.bit_length()]=(a,b)
        return True
    assert possible(equations) and not possible(equations+[(1<<ix[h],0)])
    print("S4 nonnormal split-over-closure relative cochain equations:",len(equations),"PASS")


if __name__=="__main__":
    check_quadratic()
    check_defect()
    check_nonnormal()
