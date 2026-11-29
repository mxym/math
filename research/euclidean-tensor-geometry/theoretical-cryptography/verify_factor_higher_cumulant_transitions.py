#!/usr/bin/env python3
"""Exact exterior cumulant, normal-sector and long-cat response checks."""
from fractions import Fraction as Q
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")

ONE, ZERO = (Q(1), Q(0)), (Q(0), Q(0))


def cadd(z, w):
    return (z[0]+w[0], z[1]+w[1])


def cscale(z, f):
    return (z[0]*f, z[1]*f)


def cphase(z, i):
    x, y = z
    return ((x,y),(-y,x),(-x,-y),(y,-x))[i % 4]


def abs2(z):
    return z[0]**2 + z[1]**2


def add_at(v, y, z):
    v[y] = cadd(v.get(y, ZERO), z)


def majorana(a, x):
    j, r = divmod(a, 2)
    bit = (x >> j) & 1
    jw = (x & ((1 << j)-1)).bit_count() % 2
    return x ^ (1 << j), 2*jw + r*(1+2*bit)


def pair(a, c, x):
    y, p = majorana(c, x)
    z, q = majorana(a, y)
    return z, p+q


def spin(v, a, c, t, s):
    out = {}
    for x, z in v.items():
        y, phase = pair(a, c, x)
        add_at(out, x, cscale(z, t))
        add_at(out, y, cscale(cphase(z, phase), s))
    return {x:z for x,z in out.items() if z != ZERO}



from itertools import combinations, permutations
from collections import Counter, defaultdict
from math import comb

def mask(xs):
    return sum(1<<j for j in xs)


def act(I,x):
    p=0
    for a in reversed(I):
        x,q=majorana(a,x)
        p+=q
    return x,p%4


def stab(v,I):
    ans={}
    for x,z in v.items():
        y,p=act(I,x)
        add_at(ans,y,cphase(z,p))
    return ans


def inner(v,w):
    ans=ZERO
    for x,(a,b) in v.items():
        c,d=w.get(x,ZERO)
        ans=cadd(ans,(a*c+b*d,a*d-b*c))
    return ans


def ex(v,I):
    t=inner(v,stab(v,I))
    return cscale(t,1/inner(v,v)[0])


def cat(k):
    return {mask(j for l in range(k) if (x>>l)&1 for j in range(4*l,4*l+4)):ONE
            for x in range(1<<k)}



def B(v,I):
    return {x:cphase(z,len(I)//2) for x,z in stab(v,I).items()}


def expectation(v,I):
    z=inner(v,B(v,I))
    assert z[1]==0
    return z[0]/inner(v,v)[0]


def xi(I):
    a,b,c,d=I
    return (((a,b),(c,d),1),((a,c),(b,d),-1),((a,d),(b,c),1))


def pf(W,I):
    return sum(e*W[J]*W[L] for J,L,e in xi(I))


def linear(terms,v):
    out={}
    for I,w in terms:
        if not w:
            continue
        for x,z in (B(v,I) if I else v).items():
            add_at(out,x,cscale(z,w))
    return {x:z for x,z in out.items() if z!=ZERO}


def normal(W,I):
    yield I,Q(1)
    for J,L,e in xi(I):
        yield J,-e*W[L]
        yield L,-e*W[J]
    yield (),pf(W,I)


def plus(z,w):
    a,b=z
    c,d=w
    return (a*c-b*d,a*d+b*c)


def catloc(b,t,s,phase):
    return {0:(t,Q(0)),(1<<b)-1:cphase((s,Q(0)),phase)}


def locals_product(b,vs):
    out={0:ONE}
    for j,v in enumerate(vs):
        out={x+(y<<(b*j)):plus(a,z) for x,a in out.items() for y,z in v.items()}
    return out


def gram(m,n):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*n)] for row in m]


def components(mat):
    unseen=set(range(len(mat)))
    while unseen:
        H={min(unseen)}
        fresh=set(H)
        while fresh:
            fresh={j for i in fresh for j,a in enumerate(mat[i]) if a} - H
            H |= fresh
        yield sorted(H)
        unseen-=H




from itertools import combinations,product
from math import factorial
from collections import defaultdict

def inv_sign(A,B):
    return (-1)**sum(i>j for i in A for j in B)


def mulform(A,B,d):
    C=defaultdict(Q)
    for I,x in A.items():
        if not x:
            continue
        for J,y in B.items():
            if len(I)+len(J)<=d and y and not set(I).intersection(J):
                C[tuple(sorted(I+J))]+=inv_sign(I,J)*x*y
    return {I:x for I,x in C.items() if x}


def addform(A,B,t=1):
    C=defaultdict(Q,A)
    for J,x in B.items():
        C[J]+=t*x
    return {I:x for I,x in C.items() if x}


def scale(A,t):
    return {I:t*x for I,x in A.items() if t*x}


def invform(F,d):
    assert F[()]==1
    X=addform(F,{():Q(-1)})
    S={():Q(1)}
    p={():Q(1)}
    for m in range(1,d//2+1):
        p=mulform(p,X,d)
        S=addform(S,p,(-1)**m)
    return S


def logform(F,d):
    assert F[()]==1
    X=addform(F,{():Q(-1)})
    S={}
    p={():Q(1)}
    for m in range(1,d//2+1):
        p=mulform(p,X,d)
        S=addform(S,p,Q((-1)**(m+1),m))
    return S


def expform(X,d):
    assert () not in X
    S={():Q(1)}
    p={():Q(1)}
    for m in range(1,d//2+1):
        p=mulform(p,X,d)
        S=addform(S,p,Q(1,factorial(m)))
    return S


def raw(v,n,d):
    F={():Q(1)}
    for m in range(2,d+1,2):
        for I in combinations(range(2*n),m):
            z=expectation(v,I)
            if z: F[I]=z
    return F


def apply_normal(v,Inv,I):
    ans={}
    for C,x in Inv.items():
        if not set(C)<=set(I):
            continue
        J=tuple(i for i in I if i not in C)
        for k,z in B(v,J).items():
            add_at(ans,k,cscale(z,x*inv_sign(C,J)))
    return {x:z for x,z in ans.items() if z!=ZERO}


def contract(v,b,j,w):
    ans={}
    L=(1<<(b*j))-1
    U=(1<<b)-1
    for x,(a,h) in w.items():
        y=(x&L)|((x>>(b*(j+1)))<<(b*j))
        c,d=v.get((x>>(b*j))&U,ZERO)
        add_at(ans,y,(a*c+h*d,h*c-a*d))
    return {x:z for x,z in ans.items() if z!=ZERO}


def reshape(F,j,shift):
    return {tuple(a+shift*j for a in I):x for I,x in F.items()}


def exterior_spin(F,a,c,t,s):
    out=defaultdict(Q)
    t2=t*t-s*s
    s2=2*t*s
    for I,z in F.items():
        if (a in I)==(c in I):
            out[I]+=z
            continue
        if a in I:
            old,new,k=a,c,-s2
        else:
            old,new,k=c,a,s2
        J=tuple(new if x==old else x for x in I)
        out[I]+=t2*z
        phase=(-1)**sum(x>y for i,x in enumerate(J) for y in J[i+1:])
        out[tuple(sorted(J))]+=phase*k*z
    return {I:z for I,z in out.items() if z}


rng=Random(3607)
rrchecks=0
scount=0
b,k,cut=2,3,8
for test in range(4):
    vs=[]
    us=[]
    for j in range(k):
        x=(j+test)%2
        a,beta=(Q(4,5),Q(3,5)) if (j+test)%3 else (Q(12,13),Q(5,13))
        vs.append({x:(a,Q(0)),x^3:cphase((beta,Q(0)),j+test)})
        us.append({x:(a,Q(0)),x^3:cphase((beta,Q(0)),j+test+1)})
    v=locals_product(b,vs)
    u=locals_product(b,us)
    F=raw(v,b*k,cut)
    G=raw(u,b*k,cut)
    H={():Q(1)}
    for j in range(k):
        H=mulform(H,reshape(raw(vs[j],b,2*b),j,2*b),cut)
    assert H==F
    V=invform(F,cut)
    K=logform(F,cut)
    assert mulform(F,V,cut)=={():1}
    assert expform(K,cut)==F
    for e in (2,4,6,8):
        for I in rng.sample(list(combinations(range(2*b*k),e)),10):
            w=apply_normal(v,V,I)
            assert inner(v,w)==ZERO
            for j in {q//(2*b) for q in I}:
                assert not contract(vs[j],b,j,w)
            scount+=1
    L=logform(G,cut)
    for _ in range(2):
        i,j=rng.sample(range(2*b*k),2)
        t,s=Q(3,5),Q(4,5)
        u=spin(u,i,j,t,s)
        # Expected-value tensors transform as Gamma -> R Gamma R^T.
        L=exterior_spin(L,i,j,t,s)
    assert L==logform(raw(u,b*k,cut),cut)
    diff=addform(L,K,-1)
    Ratio=expform(diff,cut)
    assert Ratio==mulform(raw(u,b*k,cut),V,cut)
    for e in (2,4,6,8):
        for I in rng.sample(list(combinations(range(2*b*k),e)),5):
            assert inner(u,apply_normal(u,V,I))==(Ratio.get(I,0),Q(0))
            rrchecks+=1


def pure_form(M,sig):
    A={}
    for flags in product((0,1),repeat=len(M)):
        I=tuple(2*m+a for m,a in zip(M,flags))
        A[I]=cphase(ONE,sig*sum(flags))
    return A


def flat_apply(T,V,r):
    C={}
    for I,x in T.items():
        for J in combinations(I,r):
            if J not in V:
                continue
            S=tuple(a for a in I if a not in J)
            add_at(C,S,cscale(V[J],inv_sign(S,J)*x))
    return {I:z for I,z in C.items() if z!=ZERO}


def divide(x,y):
    return cscale(plus(x,(y[0],-y[1])),1/abs2(y))


strengths=[(Q(1),Q(0)),(Q(84,85),Q(13,85)),(Q(120,121),Q(0))]
strengths[2]=(Q(60,61),Q(11,61))
volume=0
for b in (6,8):
    r=b//2
    J={(2*i,2*i+1):Q(-1) for i in range(b)}
    plusdiag=expform(J,b)
    negdiag=expform(scale(J,-1),b)
    for a,s in strengths:
        p=s*s
        v=catloc(b,a,s,1)
        approx=addform(scale(plusdiag,1-p),scale(negdiag,p))
        exact=raw(v,b,b)
        off=addform(exact,approx,-1)
        assert all(len(I)==b for I in off)
        diag_log=logform(approx,b)
        allexp=logform(exact,b)
        assert addform(allexp,diag_log,-1)==off
        diagonal={I:z for I,z in diag_log.items() if len(I)==b}
        allsets=list(combinations(range(b),r))
        for M in rng.sample(allsets,6):
            C=tuple(i for i in range(b) if i not in M)
            for sign in [-1,1]:
                P=pure_form(M,sign)
                R=pure_form(C,-sign)
                img=flat_apply(off,P,r)
                first=next(iter(R))
                z=divide(img.get(first,ZERO),R[first])
                assert abs2(z)==(2**(r-1)*2*a*s)**2
                assert img=={I:w for I,x in R.items() if (w:=plus(x,z))!=ZERO}
                diag=flat_apply(diagonal,P,r)
                one=next(iter(P))
                z=divide(diag.get(one,ZERO),P[one])
                assert diag=={I:w for I,x in P.items() if (w:=plus(x,z))!=ZERO}
                volume+=1


def det(A):
    A=[r[:] for r in A]
    p=ONE
    for i in range(len(A)):
        j=next((j for j in range(i,len(A)) if A[j][i]!=ZERO),None)
        if j is None:
            return ZERO
        if i!=j:
            A[i],A[j]=A[j],A[i]
            p=cscale(p,-1)
        z=A[i][i]
        p=plus(p,z)
        for j in range(i+1,len(A)):
            t=divide(A[j][i],z)
            for l in range(i+1,len(A)):
                A[j][l]=cadd(A[j][l],cscale(plus(t,A[i][l]),-1))
    return p


projection=0
for b in (4,6,8):
    r=b//2
    n=4*b
    for trial in range(4):
        R=[[Q(a==j) for j in range(2*b)] for a in range(n)]
        for _ in range(20):
            i,j=rng.sample(range(n),2)
            e,f=R[i],R[j]
            t,s=Q(3,5),Q(4,5)
            R[i]=[t*x+s*y for x,y in zip(e,f)]
            R[j]=[t*y-s*x for x,y in zip(e,f)]
        M=[list(combinations(range(b),r))][0]
        total=Q(0)
        ww=[]
        for k in (0,1):
            A=R[k*2*b:k*2*b+2*b]
            B=gram([list(z) for z in zip(*A)],A)
            w=sum(B[i][i] for i in range(2*b))/(2*b)
            ww.append(w)
            # (e_{2a}+i e_{2a+1})/sqrt(2) holomorphic compression.
            H=[[( (B[2*i][2*j]+B[2*i+1][2*j+1])/2,
                    (B[2*i][2*j+1]-B[2*i+1][2*j])/2)
                 for j in range(b)] for i in range(b)]
            z=ZERO
            for I in M:
                z=cadd(z,det([[H[i][j] for j in I] for i in I]))
            assert z[1]==0 and 0<=z[0]<=comb(b,r)*w**r
            total+=2*z[0]
            projection+=1
        assert sum(ww)==1 and 2*comb(b,r)-total>=2*comb(b,r)*(1-max(ww))
print("PASS Grassmann ratios and high-degree touched sectors",rrchecks,scount)
print("PASS higher-degree volume response and exterior projections",volume,projection)
