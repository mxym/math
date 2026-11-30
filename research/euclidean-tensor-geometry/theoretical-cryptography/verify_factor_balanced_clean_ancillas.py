#!/usr/bin/env python3
"""Direct finite checks for clean ancillas and uniform Clifford records."""
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")

P0=(F(0),F(0))
ONE=(F(1),F(0))
def bit(x,i): return (x>>i)&1
def parity(x): return x.bit_count()&1
def cp(a,b): return a[0]+b[0],a[1]+b[1]
def cm(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def cj(a): return a[0],-a[1]
def ng(a): return -a[0],-a[1]
def nm(a): return a[0]*a[0]+a[1]*a[1]
def prod(xs):
    a=F(1)
    for x in xs: a*=x
    return a
def apply(R,x): return sum(parity(r&x)<<i for i,r in enumerate(R))
def mkrows(f,m): return [sum(bit(f(1<<j),i)<<j for j in range(m)) for i in range(m)]
def rank(rows):
    D={}
    for a in rows:
        while a:
            i=a.bit_length()-1
            if i not in D:
                D[i]=a; break
            a^=D[i]
    return len(D)
def bits(inx): return sum(1<<i for i in inx)
def both(mask,n): return sum(3<<(2*i) for i in range(n) if bit(mask,i))

def symp(actions,v):
    for kind,i,j in actions:
        x=bit(v,2*i); z=bit(v,2*i+1)
        if kind=="H":
            if x!=z: v^=3<<(2*i)
        elif kind=="S":
            v^=x<<(2*i+1)
        elif kind=="CX":
            v^=(x<<(2*j))^(bit(v,2*j+1)<<(2*i+1))
        elif kind=="CZ":
            v^=(x<<(2*j+1))^(bit(v,2*j)<<(2*i+1))
        else: raise ValueError(kind)
    return v

def state(actions,a):
    n=(len(a)-1).bit_length()
    H=0
    for kind,i,j in actions:
        B=[P0]*(1<<n)
        for x,z in enumerate(a):
            if kind=="H":
                q=1<<i; l=x&~q
                B[l]=cp(B[l],z)
                B[l|q]=cp(B[l|q],ng(z) if bit(x,i) else z)
            elif kind=="S":
                B[x]=(-z[1],z[0]) if bit(x,i) else z
            elif kind=="CX":
                B[x^(bit(x,i)<<j)]=z
            elif kind=="CZ":
                B[x]=ng(z) if bit(x,i) and bit(x,j) else z
        H+=kind=="H"; a=B
    return a,H

def rd(a,l,H):
    n=(len(a)-1).bit_length()
    R=((1<<n)-1)^l
    B={}
    for x,u in enumerate(a):
        for y,v in enumerate(a):
            if (x^y)&R: continue
            p,q=x&l,y&l
            B[p,q]=cp(B.get((p,q),P0),cm(u,cj(v)))
    return sum(nm(v) for v in B.values())/2**(2*H)

def projection(M,cut):
    n=len(M)//2
    mask=both(cut,n)
    inv={apply(M,x):x for x in range(1<<(2*n))}
    assert len(inv)==1<<(2*n)
    return mkrows(lambda v: inv[apply(M,v)&mask],2*n)
def adj(M):
    n=len(M)
    return [sum(bit(M[j^1],i^1)<<j for j in range(n)) for i in range(n)]
def gfcols(x):
    return [i for i in range(x.bit_length()) if bit(x,i)]
def sp(S,j):
    p=0
    for i,s in enumerate(S):
        if bit(j,i): p^=s
    return p

def disjoint(P):
    n=len(P)//2
    I=[];J=[];W=list(range(n))
    while True:
        m=len(I)
        pair=None
        for i,j in product(W,repeat=2):
            if i==j: continue
            for a,b in product(range(2),repeat=2):
                ix,jx=2*i+a,2*j+b
                q=bits(J+[jx])
                if rank([P[k]&q for k in I+[ix]])==m+1:
                    pair=(i,j,ix,jx); break
            if pair: break
        if pair is None: break
        i,j,ix,jx=pair
        W.remove(i); W.remove(j); I.append(ix); J.append(jx)
    mask=bits(J)
    pivot=[P[i]&mask for i in I]
    k=len(I)
    D=[0]*(2*n)
    for i in W:
        for z in (2*i,2*i+1):
            j=next(k for k in range(1<<len(I)) if sp(pivot,k)==P[z]&mask)
            D[z]=(P[z]^sp([P[i] for i in I],j))&(3<<(2*i))
    E=[x^y for x,y in zip(P,D)]
    e=rank(E)
    assert e<=9*k
    DD=mkrows(lambda x: apply(D,apply(D,x))^apply(D,x),2*n)
    assert rank(DD)<=3*e
    DS=[a^b for a,b in zip(D,adj(D))]
    assert rank(DS)<=2*e
    D0=[0]*(2*n)
    mask0=0
    for i in range(n):
        if (D[2*i],D[2*i+1])==(1<<(2*i),1<<(2*i+1)):
            D0[2*i:2*i+2]=D[2*i:2*i+2]
            mask0|=1<<i
        elif (D[2*i],D[2*i+1])!=(0,0):
            assert DD[2*i] or DD[2*i+1] or DS[2*i] or DS[2*i+1]
    K=rank([x^y for x,y in zip(P,D0)])
    assert K<=11*e
    return k,mask0,K

def weights(ab):
    a,b=ab
    X=2*(a[0]*b[0]+a[1]*b[1])
    Y=2*(a[0]*b[1]-a[1]*b[0])
    Z=nm(a)-nm(b)
    assert X*X+Y*Y+Z*Z==1
    return (F(1),X*X,Z*Z,Y*Y)
def pprod(t,x):
    return prod(r[(x>>(2*i))&3] for i,r in enumerate(t))

def expected(t,P,eta):
    n=len(t); x=F(0); y=F(0)
    for w in range(1<<(2*n)):
        u=apply(P,w); v=w^u
        b=sum(bool((u>>(2*i))&3) and bool((v>>(2*i))&3) for i in range(n))
        x+=pprod(t,u)*pprod(t,v)
        y+=pprod(t,w)*eta**b
    return x/2**n,y/2**n

def entropy(M,a,b):
    n=len(M)//2
    rr=[1<<i for i in range(2*n) if not bit(a,i//2)]
    rr += [v for i,v in enumerate(M) if not bit(b,i//2)]
    return a.bit_count()+b.bit_count()-(2*n-rank(rr))

def diagonal_magic(M,magic,N,dom):
    R=list(range(magic)); C=list(range(N))
    outside=[i for i in range(N)]
    I=[]; J=[]
    while True:
        m=len(I)
        pos=None
        for i in outside:
            if i>=magic: continue
            for j in outside:
                if i==j: continue
                for a,b in product(range(2),repeat=2):
                    u,v=2*i+a,2*j+b
                    if not bit(dom,v): continue
                    if rank([M[p]&bits(J+[v]) for p in I+[u]])==m+1:
                        pos=i,j,u,v
                        break
                if pos: break
            if pos: break
        if not pos: break
        i,j,u,v=pos
        outside.remove(i); outside.remove(j)
        I.append(u);J.append(v)
    D=[0]*(2*magic)
    for i in outside:
        if i>=magic: continue
        for u in (2*i,2*i+1):
            row=next(sp([M[v] for v in I],g) for g in range(1<<len(I))
                     if (sp([M[v] for v in I],g)^M[u])&bits(J)==0)
            D[u]=(M[u]^row)&(3<<(2*i))
    E=[a^b for a,b in zip(M,D)]
    k0=rank(E)
    assert k0<=9*len(I)
    return D,k0,len(I)

def entropy_iso(F,magic,N,I,S,dom):
    a=[1<<i for i in range(2*magic) if not bit(I,i//2)]
    a+=[v&dom for i,v in enumerate(F) if not bit(S,i//2)]
    d=(2*magic+N-magic)-rank(a)
    return I.bit_count()+S.bit_count()-d

rng=Random(20261130)
a0=((F(17,19),F(0)),(F(6,19),F(6,19)))
a1=((F(17,19),F(0)),(F(-6,19),F(6,19)))
stab=(ONE,P0)
ncuts=choi=0
measure=[0,0]
residual=gram=dicke=0
for t in range(101):
    N=2+t%4
    magic=(t//4)%(N+1)
    anc=N-magic
    dom=((1<<(2*magic))-1)|(sum(2<<(2*i) for i in range(magic,N)))
    xanc=sum(1<<(2*i) for i in range(magic,N))
    randg=[]
    for _ in range(t%25+1):
        i,j=rng.sample(range(N),2)
        randg.append((rng.choice(("H","S","CX","CZ")),i,j))
    if t%11==0: randg=[("H",j,j) for j in range(magic,N)]
    F0=mkrows(lambda v:symp(randg,v),2*N)
    inv={apply(F0,x):x for x in range(1<<(2*N))}
    A=[rng.choice((a0,a1)) for i in range(magic)]+[stab]*anc
    state0=[ONE]
    for a,b in A:
        state0=[cm(x,s) for s in (a,b) for x in state0]
    vec,H=state(randg,state0)
    W=[weights(ab) for ab in A]
    Wm=W[:magic]
    eta=max((p[i]*p[j]/p[i^j] for p in Wm for i,j in product(range(1,4),repeat=2)),default=F(1,2))
    alpha=min((2*s for p in Wm for s in p),default=F(1))
    c0=1-alpha*(1-eta)/4
    allowed=[w for w in range(1<<(2*N)) if not w&xanc]
    ww={w:pprod(W,w)/2**N for w in allowed}
    assert sum(ww.values())==1
    R=[w for w in allowed if not (w&((1<<(2*magic))-1))]
    last=0
    for j in range(N+1):
        S=(1<<j)-1
        P=projection(F0,S)
        assert P==adj(P)
        r0=rank([p&dom for i,p in enumerate(P) if bit(xanc,i)])
        sA=sum(apply(P,w)==w for w in R).bit_length()-1
        sB=sum(apply(P,w)==0 for w in R).bit_length()-1
        assert r0==anc-sA-sB
        A0=[w for w in allowed if apply(P,w)==w]
        assert len(A0)==1<<(2*j-sA-r0)
        purity=rd(vec,S,H)
        if t%5==0:
            for q in range(N+1):
                a=P0
                for y,v in enumerate(vec):
                    if y.bit_count()==q: a=cp(a,v)
                sq=nm(a)/(2**H*comb(N,q))
                Db=min(q,N-q)+1
                assert sq**4<=Db**2*purity**2
                dicke+=1
        assert purity==sum(pprod(W,x) for x in A0)/2**j
        damp=exact=preserved=0
        for w,p in ww.items():
            u=apply(P,w);v=w^u
            assert not (u^v)&xanc
            if u&xanc: continue
            exact+=pprod(W,u)*pprod(W,v)/2**N
            b=sum(bool((u>>(2*i))&3) and bool((v>>(2*i))&3)
                  for i in range(magic))
            damp+=p*eta**b
            preserved+=p
        assert purity*purity==exact<=damp<=preserved<=(1-alpha/2)**((r0+1)//2)
        M=[x&dom for x in P[:2*magic]]
        D,k,r=diagonal_magic(M,magic,N,dom)
        assert damp<=c0**r
        C=[r&((1<<(2*magic))-1) for r in P[:2*magic]]
        assert C==adj(C)
        CD=mkrows(lambda x:apply(C,apply(C,x))^apply(C,x),2*magic)
        assert rank(CD)<=r0+k
        DE=mkrows(lambda x:apply(D,apply(D,x))^apply(D,x),2*magic)
        assert rank(DE)<=r0+4*k
        adjD=adj(D)
        assert rank([x^y for x,y in zip(D,adjD)])<=2*k
        I=sum(1<<i for i in range(magic) if D[2*i:2*i+2]==[1<<(2*i),1<<(2*i+1)])
        D0=[(1<<i) if bit(I,i//2) else 0 for i in range(2*magic)]
        K=rank([x^y for x,y in zip(M,D0)])
        assert K<=2*r0+13*k
        assert 2*entropy_iso(F0,magic,N,I,S,dom)<=3*K+2*r0
        s,_,B=min((entropy_iso(F0,magic,N,a,S,dom),a.bit_count(),a)
                  for a in range(1<<magic))
        assert B&last==last and abs(B.bit_count()-(j-sA))<=s
        last=B
        if magic<=2 and N<=4:
            J=[P0]*(1<<(N+magic))
            for x in range(1<<magic):
                st0=[P0]*(1<<N); st0[x]=ONE
                st,h=state(randg,st0)
                for y,v in enumerate(st): J[x|(y<<magic)]=v
            assert rd(J,B|(S<<magic),h+magic)==F(1,2**s)
            choi+=1
        ncuts+=1
    for d in range(1,N+1):
        G=[inv[2<<(2*i)]&xanc for i in range(d)]
        uniform=rank(G)==d
        weights0=[F(0)]*(1<<d)
        for y,v in enumerate(vec):
            weights0[y&((1<<d)-1)]+=nm(v)/2**H
        assert uniform==all(p==F(1,1<<d) for p in weights0)
        pure_words=[inv[2<<(2*i)] for i in range(d)]
        H0=[sp(pure_words,k) for k in range(1<<d)
            if not sp(pure_words,k)&xanc]
        dd=len(H0).bit_length()-1
        dr=rank([w&((1<<(2*magic))-1) for w in H0])
        # Exact squared local Bloch maxima admit the coarse upper bound 2/3.
        assert all(max(p[1:])<=F(4,9) for p in Wm)
        bound=F(5,6)**((dr+1)//2)
        for probability in weights0:
            assert probability*2**(d-dd)<=bound
            residual+=1
        if uniform:
            cols=[]
            for x in range(1<<magic):
                inp=[P0]*(1<<N); inp[x]=ONE
                cv,L=state(randg,inp)
                cols.append(cv)
            for z in range(1<<d):
                for i,c in enumerate(cols):
                    for j,k in enumerate(cols):
                        a=P0
                        for y,v in enumerate(c):
                            if y&((1<<d)-1)==z:
                                a=cp(a,cm(cj(v),k[y]))
                        assert a==(F(2**L,2**d) if i==j else F(0),F(0))
                        gram+=1
        measure[0]+=uniform
        measure[1]+=not uniform
print("PASS",ncuts,"extended cut ranks and purities,",choi,"explicit isometry Choi cuts,",
      measure,"record laws,",residual,"residual probabilities and",gram,"isometry Gram entries and",dicke,"Dicke-cut bounds")
