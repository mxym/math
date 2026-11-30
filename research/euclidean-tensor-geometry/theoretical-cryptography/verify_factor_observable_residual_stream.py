"""Streaming real stabilizer packets with certified physical Gram projection."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from fractions import Fraction as F
from itertools import combinations
from math import lcm
from random import Random
from collections import Counter
from time import monotonic
from verify_factor_fixed_affine_guard_search import affine, affine_forms, ix, mul, gauss, subst, out
from verify_factor_vectorized_six_layer_scaling import family, reference_float

def packet(A,P,n):
    sol=affine(tuple(A),n)
    if sol is None:return None,0
    o,V=sol
    X=[(a&-a).bit_length()-1 for a in V]
    assert X==sorted(set(X))
    rr=tuple((sum(1<<j for j,v in zip(X,V) if v>>i&1)|(1<<i),o>>i&1)
             for i in range(n) if i not in set(X))
    P=subst(P,affine_forms(o,V,0,n))
    sign=-1 if 0 in P else 1
    P=frozenset(sum(1<<X[i] for i in ix(t)) for t in P if t)
    assert all(t.bit_count()<=2 for t in P)
    return (rr,P),sign

def insert(Q,P,v):
    if P is None or not v:return
    a=Q.get(P,0)+v
    if a:Q[P]=a
    elif P in Q:del Q[P]

def hadamard(K,i,n):
    R=1<<i;A,P=K
    r=next(((a,b) for a,b in A if a&R),None)
    if r is None:
        L={t^R for t in P if t&R}
        assert all(t.bit_count()<=1 for t in L)
        Q={t for t in P if not t&R}
        I=sum(t for t in L if t)
        k,s=packet(list(A)+[(I|R,int(0 in L))],Q,n)
        return k,2*s
    a,b=r
    L={1<<j for j in ix(a^R)}
    if b:L.add(0)
    S=[L if j==i else {1<<j} for j in range(n)]
    Q=subst(P,S)^mul({R},L)
    E=[(d^a,u^b) if d&R else (d,u) for d,u in A if (d,u)!=r]
    k,s=packet(E,Q,n)
    return k,s

def turn(R,g,n):
    Q={}
    if g[0]=="H":
        for a,v in R.items():
            p,s=hadamard(a,g[1],n)
            insert(Q,p,v*s)
    elif g[0]=="P":
        for (A,P),v in R.items():
            k,s=packet(A,P^{1<<g[1]},n);insert(Q,k,s*v)
    else:
        assert g[0] in ("T","C")
        for a,v in R.items():
            insert(Q,a,v)
            B,P=a
            k,s=packet(list(B)+[(1<<j,1) for j in g[1:]],P,n)
            insert(Q,k,-2*s*v)
    return Q

def gram(a,b,n):
    if a==b:return 1<<(n-len(a[0]))
    S=affine(a[0]+b[0],n)
    if S is None:return 0
    o,V=S
    g=gauss(subst(a[1]^b[1],affine_forms(o,V,0,n)))*(1<<len(V))
    assert g.denominator==1
    return int(g)

def system(A,B):
    n=len(B)
    C=[[F(x) for x in a]+[F(b)] for a,b in zip(A,B)]
    for i in range(n):
        j=next(k for k in range(i,n) if C[k][i])
        C[i],C[j]=C[j],C[i]
        p=C[i][i]
        C[i]=[x/p for x in C[i]]
        for j in range(n):
            if j!=i and C[j][i]:
                p=C[j][i]
                C[j]=[a-p*b for a,b in zip(C[j],C[i])]
    return [a[-1] for a in C]

def omp(K,w,n,h,cap,tol,return_best=False):
    C=len(K)
    L=lcm(*(q.denominator for q in w))
    W=[int(q*L) for q in w]
    G=[[0]*C for _ in range(C)]
    for i in range(C):
        for j in range(i+1):
            G[i][j]=G[j][i]=gram(K[i],K[j],n)
    Z=[sum(a*b for a,b in zip(g,W)) for g in G]
    A=[row.copy() for row in G];R=Z.copy()
    Q=sum(a*b for a,b in zip(R,W));D=1
    kept=[];pool=list(range(C));norm=Q
    while len(kept)<cap and qbad(Q,D,h,L,tol):
        v=None
        for j in pool:
            assert A[j][j]>=0
            if not A[j][j] or not R[j]:continue
            if v is None or R[j]**2*A[v][v]>R[v]**2*A[j][j]:v=j
        if v is None:break
        s=A[v][v];r=R[v]
        u=s*Q-r*r
        assert u>=0 and u%D==0
        Q=u//D;pool.remove(v)
        for i in pool:
            for j in pool:
                if j<i:continue
                t=A[i][j]*s-A[i][v]*A[j][v]
                assert t%D==0
                A[i][j]=A[j][i]=t//D
            t=R[i]*s-A[i][v]*r
            assert t%D==0
            R[i]=t//D
        D=s;kept.append(v)
    err=F(Q,(1<<h)*D*L*L)
    if err>tol*tol and not return_best:return None,err,C,len(kept)
    weights=system([[G[i][j] for j in kept] for i in kept],[F(Z[i],L) for i in kept])
    good={K[i]:a for i,a in zip(kept,weights) if a}
    expect=F(norm,L*L)-sum(a*F(Z[i],L) for i,a in zip(kept,weights))
    assert expect==err*(1<<h)
    return good,err,C,len(kept)

def qbad(q,d,h,l,t):
    return F(q,d*l*l*(1<<h))>t*t

def sqrt_high(q,b=40):
    a,d=q.numerator,q.denominator
    m=a<<(2*b)
    r=isqrt(m//d)
    if r*r*d<m:r+=1
    return F(r,1<<b)


from verify_factor_output_specific_soft_exit import expand
def deep_family(n,d):
    M,t,_=family(n)
    U=[('H',i) for i in range(n)]
    for j in range(d):
        U.extend(('T',*q) for q in M[j%3])
        if j+1<d:U.extend(('H',i) for i in range(n))
    U.append(('H',t))
    return t,U

def prefix_at(U,n,cap):
    K,s=packet([(1<<i,0) for i in range(n)],set(),n)
    R={K:F(1)};h=0
    for j,g in enumerate(U):
        R=turn(R,g,n);h+=g[0]=="H"
        if len(R)>cap:return j,R,h
    return len(U)-1,R,h

def pauli_effect(U,n,t,cap):
    P={1<<(n+t):1};e=0
    for g in reversed(U):
        if g[0]=="H":
            i=g[1];a=1<<i;b=a<<n
            Q={}
            for k,w in P.items():
                x=bool(k&a);z=bool(k&b)
                q=k^(a|b) if x!=z else k
                Q[q]=-w if x and z else w
            P=Q
        elif g[0]=="P":
            a=1<<g[1]
            P={k:(-w if k&a else w) for k,w in P.items()}
        else:
            assert g[0]=="T"
            L=expand(P,n,g[1:],cap)
            if L is False:return None,e
            if L is not None:e+=1;P=L
    return P,e

def apply_pauli(K,s,n):
    a=s&((1<<n)-1);b=s>>n
    A,Q=K
    h=(a&b).bit_count()
    assert h%2==0
    B=[(u,z^((u&a).bit_count()&1)) for u,z in A]
    P=subst(Q,[{1<<i}^({0} if a>>i&1 else set()) for i in range(n)])
    P^={1<<i for i in ix(b)}
    G,t=packet(B,P,n)
    return G,t*(1-2*((h//2)&1))

def dot(a,b,n):
    return sum(w*v*gram(p,q,n) for p,w in a.items() for q,v in b.items())

def direct_turn(X,g):
    typ,*ii=g
    a=sum(1<<i for i in ii)
    V=list(X)
    if typ=="H":
        for x in range(len(X)):
            if not x&a:
                V[x],V[x^a]=X[x]+X[x^a],X[x]-X[x^a]
    else:
        assert typ in ("T","C","P")
        V=[-v if x&a==a else v for x,v in enumerate(X)]
    return V

def exact_from_zero(n,U,t):
    X=[1]+[0]*((1<<n)-1)
    h=0
    for g in U:
        X=direct_turn(X,g);h+=g[0]=="H"
    assert sum(x*x for x in X)==1<<h
    return F(sum( (1-2*((j>>t)&1))*x*x for j,x in enumerate(X)),1<<h)

def packet_vector(K,n):
    A,P=K
    return [(1-2*out(P,x)) if all((u&x).bit_count()%2==v for u,v in A) else 0 for x in range(1<<n)]

def vector(R,n):
    V=[0]*(1<<n)
    for K,w in R.items():
        for i,z in enumerate(packet_vector(K,n)):
            V[i]+=w*z
    return V

def rz(R,n,t,h):
    V={}
    for K,v in R.items():
        A,P=K
        B,s=packet(A,P^{1<<t},n)
        insert(V,B,s*v)
    return F(dot(R,V,n),1<<h)

def local_exact_checks():
    rng=Random(421)
    checks=pair=pc=pr=0
    for trial in range(120):
        n=3+trial%4;t=trial%n;mask=(1<<n)-1
        m=10+trial%11
        U=[rng.choice([("H",rng.randrange(n)),("P",rng.randrange(n)),("T",*rng.sample(range(n),3))]) for j in range(m)]
        K,s=packet([(1<<i,0) for i in range(n)],set(),n)
        R={K:F(s)};V=[1]+[0]*((1<<n)-1);h=0
        for j,g in enumerate(U):
            R=turn(R,g,n);V=direct_turn(V,g);h+=g[0]=="H"
            assert vector(R,n)==V
            checks+=1
            i=rng.randrange(1<<(2*n));a=i&mask;b=i>>n
            if (a&b).bit_count()&1:continue
            K=rng.choice(list(R));J,u=apply_pauli(K,i,n)
            A=packet_vector(K,n);B=packet_vector(J,n)
            assert [u*w for w in B]==[(-1)**((a&b).bit_count()//2+(b&x).bit_count())*A[x^a] for x in range(1<<n)]
            pc+=1
            L=rng.choice(list(R));C=packet_vector(L,n)
            assert gram(K,L,n)==sum(x*y for x,y in zip(A,C))
            pair+=1
        assert rz(R,n,t,h)==exact_from_zero(n,U,t)
        K=list(R);w=list(R.values())
        for cap in (1,2,4):
            Q,r,_,_=omp(K,w,n,h,cap,F(2))
            assert Q is not None
            e=[x-y for x,y in zip(V,vector(Q,n))]
            assert F(sum(x*x for x in e),1<<h)==r
            for J in Q:assert sum(x*y for x,y in zip(e,packet_vector(J,n)))==0
            pr+=1
    return checks,pair,pc,pr

from functools import lru_cache
from verify_factor_fixed_affine_guard_search import lin

@lru_cache(maxsize=32768)
def pauli_form(K,n):
    A,Q=K
    d=[0]*n;q2=set();b=0
    for u in Q:
        if u.bit_count()==1:b^=u;continue
        x=u&-u;y=u^x
        assert y and y.bit_count()==1
        d[x.bit_length()-1]^=y;d[y.bit_length()-1]^=x
        q2.add(u)
    return tuple(d),b,frozenset(q2),tuple(1<<(a.bit_length()-1) for a,c in A)

def apply_pauli_fast(K,g,n):
    # Left pivot variables do not change under translation. Only rhs and
    # the linear part of the canonical sign can change.
    a=g&((1<<n)-1);b=g>>n
    A,Q=K;D,L,Q2,piv=pauli_form(K,n)
    U=tuple((u,z^((u&a).bit_count()&1)) for u,z in A)
    h=(a&b).bit_count()
    assert h%2==0
    c=(h//2)&1
    c^=out(Q,a)
    for i in ix(a):L^=D[i]
    for (u,z),p in zip(U,piv):
        if b&p:b^=u;c^=z
    return (U,Q2|frozenset(lin(L^b))),1-2*c

@lru_cache(maxsize=32768)
def gaussian_character_plan(A,B,quad,n):
    S=affine(A+B,n)
    if S is None:return None
    o,W=S;k=len(W)
    forms=affine_forms(o,W,0,n)
    img=[sum(f for f in P if f) for P in forms]
    T=subst(quad,forms)
    c=int(0 in T)
    l=sum(x for x in T if x.bit_count()==1)
    T={x for x in T if x.bit_count()==2}
    piv=[]
    while T:
        w=min(T);a=w&-w;b=w^a
        A0=sum(x^a for x in T if x&a and not x&b)
        B0=sum(x^b for x in T if x&b and not x&a)
        piv.append((a,b,A0,B0,A0&B0))
        T={x for x in T if not (x&w)}^{x for x in mul(lin(A0),lin(B0)) if x.bit_count()==2}
    return o,tuple(img),c,l,tuple(piv),1<<(k-len(piv))

def gram_fast(p,q,n):
    if p==q:return 1<<(n-len(p[0]))
    A,P=p;B,Q=q
    _,l,X,_=pauli_form(p,n)
    _,m,Y,_=pauli_form(q,n)
    R=gaussian_character_plan(A,B,X^Y,n)
    if R is None:return 0
    o,img,c,l0,piv,scale=R
    v=l^m
    c^=(o&v).bit_count()&1
    for i in ix(v):l0^=img[i]
    for a,b,M,N,K in piv:
        x=bool(a&l0);y=bool(b&l0)
        l0=(l0&~(a|b))^(N if x else 0)^(M if y else 0)^K
        c^=x and y
    return 0 if l0 else (1-2*c)*scale

def dot_fast(A,B,n):
    s=F(0)
    for p,w in A.items():
        for q,v in B.items():
            c=gram_fast(p,q,n)
            if c:s+=w*v*c
    return s

def exact_cross_fast(R,Q,U,n,t,h,cap,bound=None):
    P,e=pauli_effect(U,n,t,cap)
    if P is None:return None,(None,None,None)
    T={}
    for i,w in P.items():
        for x,c in Q.items():
            y,b=apply_pauli_fast(x,i,n);insert(T,y,b*w*c)
    G=dict(R)
    for A,x in Q.items():insert(G,A,-x)
    if bound is not None:assert dot_fast(G,G,n)==bound*(1<<h)
    c=F(2*dot_fast(G,T,n),1<<(h+e))
    return c,(len(P),len(T),len(G))

def random_fast_tests():
    G=Random(422);n=1;checked=0
    for k in range(600):
        n=1+k%9
        R=[];ft=[]
        for j in range(2):
            A=[(G.randrange(1<<n),G.randrange(2)) for i in range(k%3+j)]
            Q={1<<i for i in range(n) if G.randrange(3)==0}
            Q|={1<<i|1<<j for i,j in combinations(range(n),2) if G.randrange(5)==0}
            p,s=packet(A,Q,n)
            if p is None:break
            R.append(p)
        if len(R)<2:continue
        a=G.randrange(1<<n);b=G.randrange(1<<n)
        if (a&b).bit_count()%2:b^=a&-a
        z=a|(b<<n)
        for p in R:assert apply_pauli(p,z,n)==apply_pauli_fast(p,z,n)
        J,s=apply_pauli_fast(R[1],z,n)
        assert gram(R[0],R[1],n)==gram_fast(R[0],R[1],n)
        assert gram(R[0],J,n)==gram_fast(R[0],J,n)
        checked+=1
    return checked

def cut_profile(n,d,k,cap=50000):
    t,U=deep_family(n,d)
    T=monotonic();j,R,h=prefix_at(U,n,k);tp=monotonic()-T
    T=monotonic()
    Q,r,cc,vv=omp(list(R),list(R.values()),n,h,k,F(1,5))
    proj=monotonic()-T
    if Q is None:
        print("no projection",n,d,k,j,len(R),vv,float(r),round(tp+proj,5),flush=True);return
    T=monotonic();x,shape=exact_cross_fast(R,Q,U[j+1:],n,t,h,cap,r);cp=monotonic()-T
    if x is None:
        print("no operator",n,d,k,j,len(R),vv,float(r),round(tp+proj+cp,5),flush=True);return
    # Independently evolve both physical vectors through the exact suffix.
    # This reference is not used for the estimate or its certificate.
    Rv=vector(R,n);Qv=vector(Q,n);Hv=[u-v for u,v in zip(Rv,Qv)]
    hs=0
    for g in U[j+1:]:
        hv=g[0]=="H";hs+=hv
        Rv=direct_turn(Rv,g);Qv=direct_turn(Qv,g);Hv=direct_turn(Hv,g)
    z=[1-2*((i>>t)&1) for i in range(1<<n)]
    xs=F(2*sum(c*u*v for c,u,v in zip(z,Qv,Hv)),1<<(h+hs))
    exact=F(sum(c*u*u for c,u in zip(z,Rv)),1<<(h+hs))
    assert xs==x and exact==exact_from_zero(n,U,t)
    # The retained term is evaluated independently from the same operator
    # expansion; it is not obtained by subtracting from the exact answer.
    P,e=pauli_effect(U[j+1:],n,t,cap)
    T=monotonic()
    Op={}
    for g,w in P.items():
        for k0,u in Q.items():
            p,s=apply_pauli_fast(k0,g,n);insert(Op,p,s*w*u)
    a=F(dot_fast(Q,Op,n),1<<(h+e));retain=monotonic()-T
    assert a==F(sum(c*u*u for c,u in zip(z,Qv)),1<<(h+hs))
    assert abs(a+x-exact)<=r<=F(1,20)
    print("fast corrected cut",n,d,k,j,len(R),len(Q),shape,"loss,abs error",
       float(r),float(abs(a+x-exact)),"cross,cert exact",x,r,"seconds prefix gram cross retain",
       tuple(round(u,5) for u in (tp,proj,cp,retain)),flush=True)
    return (a+x,r)


def moment(A,B,pauli,n,h,e):
    O={}
    for b,c in pauli.items():
        for p,w in B.items():
            q,s=apply_pauli_fast(p,b,n)
            insert(O,q,s*w*c)
    return F(dot_fast(A,O,n),1<<(e+h)),len(O)

def corrected_stream(n,d,cap,eps=F(1,20),pauli_cap=5000,quadratic_cap=20):
    t,U=deep_family(n,d)
    K,s=packet([(1<<i,0) for i in range(n)],set(),n)
    R={K:F(s)};h=0;total=cross=F(0);rows=[];peak=1
    T=monotonic();bgt=0.0;obs=0.0
    for j,g in enumerate(U):
        R=turn(R,g,n);h+=g[0]=="H"
        peak=max(peak,len(R))
        if len(R)<=cap:continue
        B=monotonic()
        Q,p,src,k=omp(list(R),list(R.values()),n,h,cap,F(0),True)
        bgt+=monotonic()-B
        a=F(0);err=p;size=0;orb=0;mode="exact zero"
        if p:
            B=monotonic()
            L,e=pauli_effect(U[j+1:],n,t,pauli_cap)
            if L is None:
                rows.append((j,src,k,float(p),"observable cap",0,0))
                return None,total,peak,rows,(monotonic()-T,bgt,obs)
            size=len(L)
            G=dict(R)
            for A,x in Q.items():insert(G,A,-x)
            assert F(dot_fast(G,G,n),1<<h)==p
            if size<=quadratic_cap:
                H=dict(R)
                for A,x in Q.items():insert(H,A,x)
                a,orb=moment(G,H,L,n,h,e)
                err=F(0);mode="quadratic exact"
            else:
                if p+total>eps:
                    rows.append((j,src,k,float(p),"budget cap",size,0))
                    return None,total,peak,rows,(monotonic()-T,bgt,obs+monotonic()-B)
                a,orb=moment(G,Q,L,n,h,e)
                a*=2;mode="cross only"
            obs+=monotonic()-B
        rows.append((j,src,k,float(p),mode,size,orb))
        cross+=a;R=Q;total+=err
    return rz(R,n,t,h)+cross,total,peak,rows,(monotonic()-T,bgt,obs)

def report_stream(n,d,cap):
    y,err,peak,rows,t=corrected_stream(n,d,cap)
    u=g=None
    if y is not None:
        wire,U=deep_family(n,d)
        T=monotonic();u=exact_from_zero(n,U,wire);g=monotonic()-T
        assert abs(y-u)<=err<=F(1,20)
    print("mixed exact/residual streaming",n,d,cap,"peak",peak,"cert / difference / time",
        float(err) if y is not None else None, float(abs(y-u)) if y is not None else None,
        tuple(round(x,4) for x in t), "direct exact",round(g,5) if g is not None else None,
        "cuts",rows,flush=True)
    return y,err,peak,rows

if __name__=="__main__":
    from sys import argv
    assert all(x in ("--long","--quick") for x in argv[1:])
    assert local_exact_checks()==(1795,933,933,360)
    assert random_fast_tests()==511
    print("exact gate/Gram/Pauli/projection comparisons: PASS",flush=True)
    D=((9,4,24),(9,5,24),(9,6,24),(9,7,24),(12,3,24),(12,4,24),(12,5,24))
    for n,d,k in (D[:1] if "--quick" in argv else D):
        assert cut_profile(n,d,k) is not None
    rows=((9,4,48,True),(9,4,64,True),(9,6,96,False))
    if "--long" in argv:rows+=((9,5,96,True),(9,6,128,True))
    for n,d,k,passes in (() if "--quick" in argv else rows):
        value,cert,peak,cuts=report_stream(n,d,k)
        assert (value is not None)==passes
        if n==9 and d==6 and k==128:
            assert len(cuts)==9 and peak==206
            assert F(19,1000)<cert<F(20,1000)
    print("observable correction: PASS",flush=True)
