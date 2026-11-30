#!/usr/bin/env python3
"""Two-ended affine Pauli-label trellis checks."""
if not __debug__:
    raise RuntimeError("Run in ordinary Python mode.")
from fractions import Fraction as F
from time import monotonic
from random import Random
from verify_factor_fixed_affine_guard_search import affine,lin,ix,subst,out
from verify_factor_conditional_pauli_path_rank import conjugate,add_rank
from verify_factor_pauli_cube_control_compiler import axes,flatten,gauge,svar,direct_cycle,triple_prod
from verify_factor_heisenberg_cube_fusion import lab,simplify,pauli_exp,applytab,par,pprod
from verify_factor_observable_residual_stream import packet,hadamard

def reduced(n,U,t):
    G,O=flatten(U,n,t);W=[];ops=[]
    B=[(1<<i,0,0) for i in range(n)]+[(0,1<<i,0) for i in range(n)]
    T=[(a,b,svar(lab(q,n),lab(O,n),n)) for q in B for a,b,_ in (q,)]
    for P in reversed(G):
        Q=tuple(applytab(T,q) for q in P)
        W,T,D,c=simplify([Q]+W+[P],T,n);ops.extend(D)
    return W,O,ops,T

def pstep(K,s,n,q):
    a,b,z=q;A,Q=K
    c=[(v,d^par(v&a)) for v,d in A]
    D=subst(Q,[{1<<i}^({0} if a>>i&1 else set()) for i in range(n)])
    D^=lin(b)
    if z^par(a&b):D^={0}
    G,r=packet(c,D,n)
    assert G is not None
    return G,r*s
def cliff_packet(K,g,n,s):
    A,Q=K;op,*i=g
    if op=="H":K,z=hadamard(K,i[0],n)
    elif op=="CZ":K,z=packet(A,Q^{sum(1<<a for a in i)},n)
    else:
        assert op=="C";u,v=i
        B=[(a^(1<<u if a>>v&1 else 0),b) for a,b in A]
        T=[{1<<j} for j in range(n)];T[v]^={1<<u}
        K,z=packet(B,subst(Q,T),n)
    assert K is not None and z
    return K,s*(1 if z>0 else -1)

def quadratic_anf(f):
    f=list(f)
    for i in range(3):
        for v in range(8):
            if v>>i&1:f[v]^=f[v^(1<<i)]
    assert not f[7]
    return {v for v in range(7) if f[v]}

def target(n,O,ops):
    K,s=packet([(1<<i,0) for i in range(n)],set(),n)
    K,s=pstep(K,s,n,O)
    for P,f in ops:
        V=gauge(list(axes(P,n)),n)
        Qs=[conjugate(*q,V[::-1]) for q in P]
        assert all(a==0 for a,b,z in Qs)
        P0=subst(quadratic_anf(f),[lin(b)^({0} if z else set()) for _,b,z in Qs])
        for g in V:K,s=cliff_packet(K,g,n,s)
        A,Q=K;K,z=packet(A,Q^P0,n);s*=z
        for g in V[::-1]:K,s=cliff_packet(K,g,n,s)
    return K,s

def basis(U):
    D={}
    for q in U:add_rank(D,q)
    return tuple(D.values())
def constraint(U,o,n):
    a=affine([(p,0) for p in U],n)[1]
    return tuple((p,par(p&o)) for p in a)

def trellis(W,n,A):
    init=affine(A,n)
    if init is None:return None
    o,B=init
    # W is a left-to-right matrix product, so the rightmost gate acts first.
    S=[tuple(a for a,b,z in P if a) for P in reversed(W)]
    Fw=[()];Rv=[None]*len(S)+[basis(B)]
    for M in S:Fw.append(basis(Fw[-1]+M))
    for j in range(len(S)-1,-1,-1):Rv[j]=basis(Rv[j+1]+S[j])
    A0=[];K=[]
    for M,N in zip(Fw,Rv):
        if len(M)==n and len(N)==n:
            E=();d=n
        else:
            E=constraint(M,0,n)+constraint(N,o,n)
            r=affine(E,n)
            if r is None:return None
            d=len(r[1])
        A0.append(E);K.append(d)
    return A0,K

def integer_moment(W,n,K,sgn,T=None,stab=None):
    A,Q=K
    R=trellis(W,n,A) if T is None else T
    h=len(affine(A,n)[1])
    if R is None:return 0,0,h,(0,0,0)
    EQ,D=R;v={0:1};ops=0;peak=1;pruned=0
    Qt=[() for _ in D] if stab is None else quotient_plan(W,n,stab)
    assert all(len(q)<=r for q,r in zip(Qt,D))
    for j,P in enumerate(reversed(W)):
        p=pauli_exp(P,n)
        pp=[(a&((1<<n)-1),a>>n,c) for a,c in p.items()]
        M={}
        for x,c in v.items():
            for a,b,d in pp:
                ops+=1;y=x^a
                if any(par(y&v)!=z for v,z in EQ[j+1]):
                    pruned+=1;continue
                y,s=canon(y,Qt[j+1])
                t=c*d*(-1)**(s^par(x&b))
                M[y]=M.get(y,0)+t
        v={y:a for y,a in M.items() if a}
        peak=max(peak,len(v))
        assert len(v)<=1<<(D[j+1]-len(Qt[j+1]))
    u=sgn*sum(z*(-1)**out(Q,x) for x,z in v.items())
    return u,len(W),h,(peak,ops,pruned)

def dyadic(M):
    u,l,h,_=M
    if not u:return F(0)
    assert h%2==0
    return F(u,1<<(2*l+h//2))

def quotient_plan(W,n,stab):
    # Input stabilizer basis is standard Z. Stab consists of signed
    # generators K^dagger Z_i K for the tester.
    G=list(reversed(W));Z=[lab(P,n) for P in stab]
    Fw=[()]
    for g in G:Fw.append(basis(Fw[-1]+tuple(a for a,b,s in g if a)))
    V=[]
    for D in Fw:
        E=constraint(D,0,n)
        V.append(tuple(sum(par(a&u)<<i for i,(a,b,s) in enumerate(stab)) for u,_ in E))
    Gpair=[tuple(sum(svar(lab(q,n),r,n)<<i for i,r in enumerate(Z)) for q in P) for P in G]
    Cf=();result=[None]*len(G)+[None]
    for j in range(len(G),-1,-1):
        if j<len(G):Cf=basis(Cf+Gpair[j])
        dom=affine([(v,0) for v in Cf+V[j]],n)[1]
        S={}
        for d in dom:
            P=(0,0,0)
            for k in ix(d):P=pprod(P,stab[k])
            while P[0] and P[0].bit_length() in S:P=pprod(P,S[P[0].bit_length()])
            if P[0]:S[P[0].bit_length()]=P
        result[j]=tuple(S[i] for i in sorted(S,reverse=True))
    return result

def canon(x,Q):
    z=0
    for a,b,s in Q:
        if x>>(a.bit_length()-1)&1:z^=s^par(b&x);x^=a
    return x,z

def flagged(m):
    n=1+4*m;U=[("H",0)]
    for i in range(m):
        a,b,c=(1+4*i+j for j in range(3))
        U += [("H",a),("H",b),("H",c)]
    for i in range(m):
        a,b,c,d=(1+4*i+j for j in range(4))
        T=[("H",d),("T",0,a,d),("H",d)]
        U+=T+[("T",b,c,d)]+T
    U += [("H",1+4*i) for i in range(m)]
    U += [("C",1+4*i,1) for i in range(1,m)]
    return n,U,1

def main():
    rng=Random(441323);m=0;good=0;kd=0;peak=0;useful=0
    for j in range(128):
        n=3+j%4;U=[]
        for _ in range(1+j%9):
            a,b,c=rng.sample(range(n),3)
            U.append(("T",a,b,c))
            for _ in range(j%4):
                a,b=rng.sample(range(n),2)
                U.append(rng.choice((("H",a),("C",a,b),("CZ",a,b),("P",a),("X",a))))
        U += [("H",j%n)]
        W,O,Ds,Tab=reduced(n,U,j%n);K,s=target(n,O,Ds)
        D=trellis(W,n,K[0]);R=integer_moment(W,n,K,s,D);r=dyadic(R)
        assert r==direct_cycle(n,U,j%n)
        if D is not None:
            Rq=integer_moment(W,n,K,s,D,Tab[n:]);assert dyadic(Rq)==r
            q=quotient_plan(W,n,Tab[n:]);useful+=any(q)
            if any(q):print("quotient useful physical",n,j,len(W),max(D[1]),max(d-len(t) for d,t in zip(D[1],q)),r,flush=True)
        m+=1;good+=int(D is not None);kd+=len(W);peak=max(peak,R[-1][0])
    print("physical integer trellis controls",m,good,kd,peak,useful,flush=True)
    for z in (1,2,8,16,32):
        n,U,t=flagged(z)
        T=monotonic();W,O,Ds,Tab=reduced(n,U,t);K,s=target(n,O,Ds)
        D=trellis(W,n,K[0])
        if D is None:print("flagged no path!",z,flush=True);continue
        width=max(D[1]);end=D[1][-1]
        print("flagged",z,n,len(W),len(Ds),width,end,"tester",n-len(K[0]),"s",round(monotonic()-T,5),flush=True)
        if width<=12:
            R=integer_moment(W,n,K,s,D);r=dyadic(R)
            assert r==F(1,2)+F(1,1<<(z+1))
            if z<=2:assert r==direct_cycle(n,U,t)
            print("flagged exact",r,R[-1],flush=True)

def deep_checks():
    from verify_factor_observable_residual_stream import deep_family
    for n,d in ((6,6),(9,6),(12,6),(15,16),(18,10)):
        T=monotonic();t,U=deep_family(n,d)
        W,O,Ds,Tab=reduced(n,U,t);K,s=target(n,O,Ds)
        D=trellis(W,n,K[0]);assert D is not None
        qt=quotient_plan(W,n,Tab[n:]);qp=[a-len(b) for a,b in zip(D[1],qt)]
        if n>=15:print("independent prefix and .05 one-step minimum",n,contiguous_independent_prefix(W,n,D[1],qt),flush=True)
        print("deep physical support",n,d,len(W),(max(D[1]),sum(1<<x for x in D[1])),
              (max(qp),sum(1<<x for x in qp)),max(map(len,qt)), n-len(K[0]),
              "time",round(monotonic()-T,4),flush=True)
        if n<=9:
            R=integer_moment(W,n,K,s,D,Tab[n:])
            assert dyadic(R)==direct_cycle(n,U,t)
            print("deep exact",dyadic(R),R[-1],flush=True)


def direct_local51():
    rng=Random(441323)
    for j in range(52):
        n=3+j%4;U=[]
        for _ in range(1+j%9):
            a,b,c=rng.sample(range(n),3)
            U.append(("T",a,b,c))
            for _ in range(j%4):
                a,b=rng.sample(range(n),2)
                U.append(rng.choice((("H",a),("C",a,b),("CZ",a,b),("P",a),("X",a))))
        U += [("H",j%n)]
    return n,U,51%n

def repeat_quotient():
    d,U,t=direct_local51()
    W,O,Ds,Tab=reduced(d,U,t);(A,P),s=target(d,O,Ds)
    assert direct_cycle(d,U,t)==F(1,2)
    for m in (3,12,32):
        n=d*m
        w=[tuple((a<<(d*j),b<<(d*j),s0) for a,b,s0 in L) for j in range(m) for L in W]
        pk=tuple((a<<(d*j),x) for j in range(m) for a,x in A)
        pp=frozenset(q<<(d*j) for j in range(m) for q in P)
        st=[(a<<(d*j),b<<(d*j),x) for j in range(m) for a,b,x in Tab[d:]]
        E=trellis(w,n,pk);assert E is not None
        qt=quotient_plan(w,n,st);h=max(x-len(q) for x,q in zip(E[1],qt))
        assert h==0 and max(E[1])==2*m
        ans=integer_moment(w,n,(pk,pp),s**m,E,st)
        assert dyadic(ans)==F(1,1<<m)
        if m<=3:
            V=[(opt,*[q+j*d for q in v]) for j in range(m) for opt,*v in U]
            V.extend(("C",t+j*d,t) for j in range(1,m))
            assert direct_cycle(n,V,t)==dyadic(ans)
        print("disjoint physical repeated qualifier",m,n,len(w),"raw width",max(E[1]),"quotient width",h,
              "tester affine dimension",n-len(pk),"exact",dyadic(ans),ans[-1],flush=True)
    return True

def certified(W,n,K,sgn,T,stab,cap,eps,eligible=None):
    from math import isqrt
    def sqrt_high(q,b):
        num=q.numerator<<(2*b);den=q.denominator
        t=isqrt(num//den)
        return F(t+int(t*t*den<num),1<<b)
    A,Q=K;h=len(affine(A,n)[1]);EQ,D=T;Qt=quotient_plan(W,n,stab)
    v={0:1};used=F(0);peak=1;visits=0;omitted=0;outpeak=1
    for t,P in enumerate(reversed(W),1):
        p=pauli_exp(P,n);M={}
        pp=[(a&((1<<n)-1),a>>n,c) for a,c in p.items()]
        for x,c in v.items():
            for a,b,d in pp:
                visits+=1;y=x^a
                if any(par(y&u)!=z for u,z in EQ[t]):continue
                y,g=canon(y,Qt[t])
                M[y]=M.get(y,0)+c*d*(-1)**(g^par(x&b))
        v={a:c for a,c in M.items() if c};peak=max(peak,len(v))
        if len(v)>cap and (eligible is None or t in eligible):
            L=sorted(v,key=lambda x:(-abs(v[x]),x))
            E=F(sum(v[y]**2 for y in L[cap:]),1<<(4*t+len(Qt[t])))
            B=sqrt_high(E,55)
            if used+B>eps:return None,used,(t,peak,outpeak,visits,omitted,float(B))
            used+=B;omitted+=len(v)-cap;v={y:v[y] for y in L[:cap]}
        outpeak=max(outpeak,len(v))
    u=sgn*sum(z*(-1)**out(Q,x) for x,z in v.items())
    return dyadic((u,len(W),h,None)),used,(len(W),peak,outpeak,visits,omitted,0)


def certified_deep():
    from verify_factor_observable_residual_stream import deep_family
    for n,d in ((9,6),(15,16),(18,10)):
        t,U=deep_family(n,d);W,O,Ds,Tab=reduced(n,U,t);K,s=target(n,O,Ds)
        D=trellis(W,n,K[0]);assert D is not None
        A=(32,64,128,256,512) if n<10 else (256,1024,4096,16384)
        for cap in A:
            T=monotonic();a,err,stats=certified(W,n,K,s,D,Tab[n:],cap,F(1,20))
            print("running cap",n,d,cap,"estimate",a,"cert used",float(err),"stats",stats,
                  "seconds",round(monotonic()-T,4),flush=True)
            if n==9 and a is not None:assert abs(a-direct_cycle(n,U,t))<=err


def phase_norm_check(E,Q,n,g):
    f=affine(E,n)
    assert f is not None
    o,A=f
    V={}
    for j in range(12):
        x=o
        for a in A:
            if g.randrange(2):x^=a
        V[x]=g.randrange(-9,10)
    d={};G=[(0,0,0)]
    for p in Q:G.extend(pprod(p,x) for x in G[:])
    A0={}
    for x,c in V.items():
        y,z=canon(x,Q);d[y]=d.get(y,0)+c*(-1)**z
        for a,b,s in G:
            y=x^a;A0[y]=A0.get(y,0)+c*(-1)**(s^par(x&b))
    lhs=F(sum(x*x for x in A0.values()),len(G)**2)
    rhs=F(sum(x*x for x in d.values()),len(G))
    assert lhs==rhs

def certificate_fixtures():
    g=Random(441278);checked=0;okfail=[0,0];drops=0;maxerr=F(0)
    for j in range(130):
        n=4+j%3;U=[]
        for k in range(12+j%17):
            U.append(("T",*g.sample(range(n),3)))
            for d in range(3+j%3):
                a,b=g.sample(range(n),2)
                U.append(g.choice((("H",a),("H",a),("H",b),("C",a,b),("CZ",a,b),("P",a),("X",a))))
        U.append(("H",j%n))
        W,O,Ds,Tab=reduced(n,U,j%n);K,s=target(n,O,Ds)
        D=trellis(W,n,K[0])
        if D is None:continue
        Qt=quotient_plan(W,n,Tab[n:]);outer=dyadic(integer_moment(W,n,K,s,D,Tab[n:]))
        assert outer==direct_cycle(n,U,j%n)
        for t in set((0,len(W),*g.choices(range(len(W)+1),k=5))):
            phase_norm_check(D[0][t],Qt[t],n,g);checked+=1
        if len(W)<2:continue
        for t in g.choices(range(1,len(W)+1),k=3):
            c=(1<<(D[1][t]-len(Qt[t])))-1
            if c<1:continue
            a,err,stats=certified(W,n,K,s,D,Tab[n:],c,F(1,20),eligible={t})
            okfail[int(a is None)]+=1
            if a is not None:
                assert abs(a-outer)<=err<=F(1,20)
                drops+=stats[-2];maxerr=max(maxerr,err)
    print("explicit signed physical-norm comparisons",checked,"cert accepted/refused",okfail,
          "genuine omitted directions",drops,"max accepted allowance",float(maxerr),flush=True)
    assert checked>=500
    return drops


def contiguous_independent_prefix(W,n,D,Qt):
    A={};l=0
    for j,P in enumerate(reversed(W),1):
        if len(Qt[j]) or D[j]!=3*j:break
        for a,b,z in P:assert add_rank(A,a)
        assert len(A)==3*j;l=j
    C=[]
    if not l:return l,C
    # Exactly 7^j minimum-magnitude coefficients, each with norm squared 16^-j.
    for t in range(1,l+1):
        num=(16**t)//400
        if num<=7**t:C.append((t,8**t-num))
        else:
            from math import comb
            keep=8**t;left=F(1,400)
            for w in range(t,-1,-1):
                cnt=comb(t,w)*7**w;u=F(9**(t-w),16**t)
                cut=min(cnt,int(left/u));keep-=cut;left-=cut*u
                if cut<cnt:break
            C.append((t,keep))
    return l,C

if __name__=="__main__":
    import sys
    if len(sys.argv)==1:main()
    elif sys.argv[1]=="repeat":repeat_quotient()
    elif sys.argv[1]=="approx":certified_deep()
    elif sys.argv[1]=="norms":certificate_fixtures()
    else:deep_checks()
