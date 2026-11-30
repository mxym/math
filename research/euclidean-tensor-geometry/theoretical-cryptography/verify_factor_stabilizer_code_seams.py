"""Two-sided signed stabilizer-code envelopes for physical Pauli-cube words."""
if not __debug__:
    raise RuntimeError("Use ordinary Python mode.")
from fractions import Fraction as F
from random import Random
from verify_factor_stabilizer_suffix_quotient import (
    affine,canon,constraint,direct_cycle,lab,out,par,pauli_exp,pprod,
    quotient_plan,reduced,svar,target,trellis,triple_prod)
from verify_factor_terminal_cubic_blocks import gauss
from verify_factor_observable_residual_stream import deep_family

def rows(S,n):
    B={}
    for p in S:
        while lab(p,n) and lab(p,n).bit_length() in B:p=pprod(p,B[lab(p,n).bit_length()])
        if lab(p,n):B[lab(p,n).bit_length()]=p
        elif p[2]:return None
    return list(B.values())

def rem(p,B,n):
    for q in sorted(B,key=lambda q:lab(q,n),reverse=True):
        if lab(p,n)>>(lab(q,n).bit_length()-1)&1:p=pprod(p,q)
    return p

def commuting(S,P,n):
    E=[sum(svar(lab(p,n),lab(s,n),n)<<i for i,s in enumerate(S)) for p in P]
    return [triple_prod(S,i) for i in affine([(e,0) for e in E],len(S))[1]]

def envelope(S,P,n):
    rel=[]
    for i in range(1,8):
        a,b,s=rem(triple_prod(P,i),S,n)
        if not(a|b):rel.append((i,s))
    if not rel:return rows(commuting(S,P,n),n)
    # Extend AND from a proper affine flat by a quadratic Boolean function.
    valid=[x for x in range(8) if all(par(x&i)==z for i,z in rel)]
    assert valid
    f=[int(x==7 and x in valid) for x in range(8)]
    if sum(f)&1:f[next(x for x in range(8) if x not in valid)]=1
    R=[]
    for s in S:
        d=sum(svar(lab(s,n),lab(p,n),n)<<j for j,p in enumerate(P))
        c=f[0]^f[d]
        L=sum((f[1<<j]^f[d^(1<<j)]^c)<<j for j in range(3))
        assert all(f[x]^f[x^d]==c^par(x&L) for x in range(8))
        a,b,z=triple_prod(P,L)
        R.append(pprod(s,(a,b,z^c)))
    return rows(R,n)

def plan(G,n,T):
    Fw=[[(0,1<<i,0) for i in range(n)]];Bw=[None]*len(G)+[rows(T,n)]
    for P in G:Fw.append(envelope(Fw[-1],P,n))
    for j in range(len(G)-1,-1,-1):Bw[j]=envelope(Bw[j+1],G[j],n)
    J=[];r=[]
    for s,t in zip(Fw,Bw):
        L=commuting(t,s,n);r.append(len(t)-len(L));J.append(rows(s+L,n))
    return Fw,Bw,J,r

def translated(S,o):
    v=[o]
    for a in S:v.extend(x^a for x in v[:])
    return v

def chart(J,n):
    # A coset of the X projection has a representative with pivot bits zero.
    X={};E=[]
    for p in J:
        while p[0] and p[0].bit_length() in X:p=pprod(p,X[p[0].bit_length()])
        if p[0]:X[p[0].bit_length()]=p
        else:E.append((p[1],p[2]))
    Y=[X[i] for i in sorted(X,reverse=True)]
    g=affine(E+[(1<<(i-1),0) for i in X],n)
    assert g is not None and len(g[1])==n-len(J)
    C=constraint([p[0] for p in Y],0,n)
    return Y,[a for a,_ in C],translated(g[1],g[0])

def overlap(U,x,V,y,p,n):
    # <unnormalized V_y | P | unnormalized U_x>.
    a,b,s=p
    E=[(u,par(u&x)) for u in U[1]]+[(u,par(u&(y^a))) for u in V[1]]
    sol=affine(E,n)
    if sol is None:return 0
    o,D=sol
    def val(z):
        u,i=canon(z,U[0]);v,j=canon(z^a,V[0])
        assert u==x and v==y
        return i^j^s^par(b&z)
    c=val(o);Q={0} if c else set();lin=[val(o^d)^c for d in D]
    Q.update(1<<i for i,b0 in enumerate(lin) if b0)
    for i in range(len(D)):
        for j in range(i):
            if val(o^D[i]^D[j])^lin[i]^lin[j]^c:Q.add((1<<i)|(1<<j))
    A=gauss(Q)*(1<<len(D))
    assert A.denominator==1
    return int(A)

def contract(G,n,K,sign,T,pl,trim=None):
    S,B,J,r=pl
    if None in J:return F(0)
    M=(1<<n)-1;U=chart(J[0],n);v={0:F(1)}
    assert U[2]==[0]
    for step,(P,j) in enumerate(zip(G,J[1:]),1):
        V=chart(j,n);A=pauli_exp(P,n);d={}
        for y in V[2]:
            w=sum(c*f*overlap(U,x,V,y,(a&M,a>>n,0),n) for x,c in v.items() for a,f in A.items())
            if w:d[y]=w/(4<<len(V[0]))
        if trim is not None:trim(step,d,len(V[0]),r[step])
        v,U=d,V
    V=chart(rows(T,n),n);y,=V[2];h=len(V[0])
    if not v:return F(0)
    assert h%2==0
    z=sign*(-1)**out(K[1],y)
    return F(z,1<<(h//2))*sum(c*overlap(U,x,V,y,(0,0,0),n) for x,c in v.items())

def sim(n,U,t,compute=True):
    W,O,Ds,Tab=reduced(n,U,t);K,s=target(n,O,Ds);G=list(reversed(W))
    D=trellis(W,n,K[0]);old=None if D is None else max(x-len(q) for x,q in zip(D[1],quotient_plan(W,n,Tab[n:])))
    pl=plan(G,n,Tab[n:])
    S,T,J,r=pl
    w=[None if z is None else n-len(z) for z in J]
    width=None if None in w else max(w)
    profile=(len(W),old,width,max(r),sum(1<<i for i in w if i is not None))
    return profile,contract(G,n,K,s,Tab[n:],pl) if compute else None

def deep():
    for n,d in [(6,6),(9,6),(12,6),(15,16),(18,10)]:
        t,U=deep_family(n,d)
        p,v=sim(n,U,t,False)
        print("deep n/layers word/prior/new/rank/total",n,d,p,flush=True)

def random_physical(j,g):
    n=3+j%4;t=j%n;U=[]
    for i in range(8+j%11):
        a,b=g.sample(range(n),2)
        u=g.choice((("H",a),("H",b),("C",a,b),("CZ",a,b),("X",a),("P",a)))
        U.extend((u,("T",*g.sample(range(n),3))))
    U.append(("H",t))
    return n,U,t

def physical_checks():
    g=Random(8952);strict=nontriv=0;witness=None;count=0;zeros=0
    for j in range(180):
        n,U,t=random_physical(j,g)
        P,a=sim(n,U,t)
        assert a==direct_cycle(n,U,t),(j,P,a,direct_cycle(n,U,t))
        assert a*a <= F(1,1<<P[3])
        count+=1;zeros+=int(P[2] is None)
        if P[1] is not None and P[2] is not None and P[2]<P[1]:
            strict+=1
            if 0<abs(a)<1:
                nontriv+=1
                if witness is None or (P[1]-P[2],-len(U))>(witness[1][1]-witness[1][2],-len(witness[2])):
                    witness=(j,P,U,a,t,n)
    print("whole circuits/zero cert/strict widths/nontrivial strict",count,zeros,strict,nontriv,"witness",witness,flush=True)
    return witness

def dense_act(p,v):
    a,b,s=p
    return [(-1)**(s^par(b&(x^a)))*v[x^a] for x in range(len(v))]

def mixcheck():
    from verify_factor_conditional_pauli_path_rank import conjugate
    from collections import Counter
    rng=Random(94171);stats=Counter();expect_checks=0
    for j in range(121):
        n=3+j%2
        def tab():
            C=[]
            for _ in range(18):
                i,k=rng.sample(range(n),2)
                C.append(rng.choice((("H",i),("P",i),("CZ",i,k),("C",i,k),("X",i))))
            return [conjugate(0,1<<i,rng.randrange(2),C) for i in range(n)]
        S=rows(tab()[:rng.randrange(n+1)],n);P=tuple(tab()[:3])
        if j==120:S=rows(P,n)
        A=envelope(S,P,n);img=[]
        for i in range(1<<n):
            v=[int(i==z) for z in range(1<<n)]
            for p in S:v=[a+b for a,b in zip(v,dense_act(p,v))]
            if not any(v):continue
            w=v[:]
            for p in P:w=[a-b for a,b in zip(w,dense_act(p,w))]
            img.append([4*a-b for a,b in zip(v,w)])
        assert img
        exact=set()
        for a in range(1<<n):
            for b in range(1<<n):
                if par(a&b):continue
                for s in range(2):
                    p=a,b,s
                    if all(dense_act(p,w)==w for w in img):exact.add(p)
                    expect_checks+=1
        assert exact==set(triple_prod(A,i) for i in range(1<<len(A)))
        rr=sum(not any(rem(triple_prod(P,i),S,n)[:2]) for i in range(8)).bit_length()-1
        stats[rr]+=1
    print("mixed image full stabilizer scans, intersection ranks",expect_checks,sorted(stats.items()),flush=True)

def product(m):
    # m copies of seed fixture 1054 followed by one copy of 36 on disjoint
    # registers. Interleave equal layers in the residual word to expose cuts.
    rng=Random(8952);seeds={}
    for j in range(1055):
        n,U,t=random_physical(j,rng)
        if j in (36,1054):
            W,O,Ds,Tab=reduced(n,U,t);K,sign=target(n,O,Ds)
            seeds[j]=(n,U,t,list(reversed(W)),K,sign,Tab[n:])
    n=5*m+3
    def shift(p,k):return p[0]<<k,p[1]<<k,p[2]
    def block(P,k):return tuple(shift(p,k) for p in P)
    _,U,t,G,K,z,T=seeds[1054]
    _,V,v,H,L,w,R=seeds[36]
    G0=[block(P,5*i) for P in G for i in range(m)]+[block(P,5*m) for P in H]
    T0=[shift(q,5*i) for i in range(m) for q in T]+[shift(q,5*m) for q in R]
    K0=([ (a<<(5*i),b) for i in range(m) for a,b in K[0]]+[(a<<(5*m),b) for a,b in L[0]],set())
    for i in range(m):
        for p in K[1]:K0[1].symmetric_difference_update({p<<(5*i)})
    for p in L[1]:K0[1].symmetric_difference_update({p<<(5*m)})
    D=trellis(G0[::-1],n,K0[0]);qq=quotient_plan(G0[::-1],n,T0)
    old=max(x-len(q) for x,q in zip(D[1],qq))
    pl=plan(G0,n,T0);new=max(n-len(z) for z in pl[2])
    assert old==2*m and new==0
    if m<=3:
        from verify_factor_stabilizer_suffix_quotient import integer_moment
        Gt=integer_moment(G0[::-1],n,K0,z**m*w,D,T0)
        assert Gt[-1][0]==4**m
    a=contract(G0,n,K0,z**m*w,T0,pl)
    assert a==-F(1,2)
    if m<=2:
        C=[(op,*[q+5*i for q in ag]) for i in range(m) for op,*ag in U]
        C.extend((op,*[q+5*m for q in ag]) for op,*ag in V)
        C.extend(("C",5*i+t,5*m+v) for i in range(m))
        assert direct_cycle(n,C,5*m+v)==a
    print("interleaved product: copies/wires/cubes/old/new/bias/prob",m,n,len(G0),old,new,a,(1-a)/2,flush=True)
    return a

def trim_checks():
    from math import isqrt
    g=Random(8952);passed=discount=nonzero=within=0
    for j in range(180):
        n,U,t=random_physical(j,g);W,O,Ds,Tab=reduced(n,U,t);K,s=target(n,O,Ds)
        G=W[::-1];pl=plan(G,n,Tab[n:])
        if None in pl[2] or not G:continue
        truth=direct_cycle(n,U,t)
        for residue in range(2):
            charge=[];discounted=[]
            def trim(i,d,h,r):
                if not d or i%2!=residue:return
                x=min(d,key=lambda z:(abs(d[z]),z))
                e=F(1<<h,1<<r)*d.pop(x)**2
                u=e.numerator<<80;v=e.denominator
                z=isqrt(u//v);charge.append(F(z+int(z*z*v<u),1<<40));discounted.append(r>0)
            v=contract(G,n,K,s,Tab[n:],pl,trim)
            assert abs(v-truth)<=sum(charge)
            passed+=1;discount+=sum(discounted);nonzero+=v!=truth;within+=bool(charge) and sum(charge)<=F(1,20)
    print("discounted end-to-end truncations, discounted drops, changed biases, inside .05",passed,discount,nonzero,within,flush=True)

def small_bias_product(m):
    g=Random(8952)
    for j in range(37):n,U,t=random_physical(j,g)
    W,O,Ds,Tab=reduced(n,U,t);K,s=target(n,O,Ds)
    def shift(p,i):return p[0]<<(3*i),p[1]<<(3*i),p[2]
    G=[tuple(shift(q,i) for q in P) for P in reversed(W) for i in range(m)]
    T=[shift(q,i) for i in range(m) for q in Tab[n:]]
    A=[(a<<(3*i),b) for i in range(m) for a,b in K[0]]
    Q=set()
    for i in range(m):
        for p in K[1]:Q.symmetric_difference_update({p<<(3*i)})
    pl=plan(G,n*m,T)
    assert None not in pl[2] and max(pl[3])==2*m
    a=contract(G,n*m,(A,Q),s**m,T,pl)
    assert a==F(-1,2)**m
    if m>=5:assert F(1,1<<m)<=F(1,20)
    print("rank-discount certificate copies, max rank, true bias and prob",m,max(pl[3]),a,(1-a)/2,flush=True)

if __name__=="__main__":
    import sys
    if len(sys.argv)>1 and sys.argv[1]=="deep":deep()
    elif len(sys.argv)>1 and sys.argv[1]=="product":product(int(sys.argv[2]))
    else:mixcheck();physical_checks();trim_checks();product(1);product(2);small_bias_product(5);small_bias_product(8);deep()
