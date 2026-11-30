#!/usr/bin/env python3
"""Exact finite checks of mixed-output Clifford projector marginals."""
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

def p_times(a,b):
    x,z,p=a; y,w,q=b
    return x^y,z^w,(p+q+2*parity(z&y))%4
def p_adj(a):
    x,z,p=a
    return x,z,(-p-2*parity(x&z))%4
Iph=((F(1),F(0)),(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1)))
def p_eval(p,x):
    y,z,h=p
    return y^x,Iph[(h+2*parity(z&x))%4]
def vector_under(p,v):
    out=[P0]*len(v)
    for i,x in enumerate(v):
        j,u=p_eval(p,i)
        out[j]=cm(u,x)
    return out

def reduce_cross(x,y,s,normal):
    N=(len(x)-1).bit_length()
    b=((1<<N)-1)^s
    out={}
    for j,v in enumerate(x):
        for k,u in enumerate(y):
            if (j^k)&b: continue
            z=(j&s,k&s)
            p=cm(v,cj(u))
            out[z]=cp(out.get(z,P0),(p[0]/normal,p[1]/normal))
    return out

def signed_subgroup(v):
    N=(len(v)-1).bit_length()
    norm=sum(nm(x) for x in v)
    out=[]
    for x,z in product(range(1<<N),repeat=2):
        p=(x,z,parity(x&z))
        q=P0
        for i,b in enumerate(v):
            j,a=p_eval(p,i)
            q=cp(q,cm(cj(v[j]),cm(a,b)))
        assert not q[1]
        if abs(q[0])==norm:
            out.append((p[0],p[1],(p[2]+2*(q[0]<0))%4))
    assert len(out)==1<<N
    return out

def kernel(g,a,b,input_bits,nb):
    output=((1<<nb)-1)^input_bits
    entries={}
    count=0
    for t in g:
        p=p_times(p_times(a,t),p_adj(b))
        if (p[0]|p[1])&output: continue
        count+=1
        for v in range(1<<nb):
            if v&output: continue
            w,s=p_eval(p,v)
            z=(w,v)
            entries[z]=cp(entries.get(z,P0),(s[0]/2**input_bits.bit_count(),
                                             s[1]/2**input_bits.bit_count()))
    return entries,count

rng=Random(20261130)
p0=((F(4,5),F(0)),(F(3,5),F(0)))
p1=((F(5,13),F(0)),(F(0),F(12,13)))
cuts=kernels=dickes=0
for t in range(60):
    N=2+t%2; m=(t//2)%(N+1)
    anc=N-m
    dom=((1<<(2*m))-1)|sum(2<<(2*i) for i in range(m,N))
    gs=[]
    for j in range(t%18+1):
        i,k=rng.sample(range(N),2)
        gs.append((rng.choice(("H","CX","CZ","S")),i,k))
    F0=mkrows(lambda v:symp(gs,v),2*N)
    J=[P0]*(1<<(m+N))
    for x in range(1<<m):
        v=[P0]*(1<<N); v[x]=ONE
        w,H=state(gs,v)
        for y,z in enumerate(w): J[x|(y<<m)]=z
    S=0
    for j in rng.sample(range(N),t%(N+1)): S|=1<<j
    q,card,A=min((entropy_iso(F0,m,N,i,S,dom),i.bit_count(),i) for i in range(1<<m))
    L=A|(S<<m); R=((1<<(m+N))-1)^L
    assert rd(J,L,H+m)==F(1,2**q)
    # A conditional computational projection is not a full Schmidt basis,
    # but any resulting normalized stabilizer state lies in the flat support.
    s=next(x&L for x,a in enumerate(J) if a!=P0)
    Ridx=[i for i in range(m+N) if bit(R,i)]
    b0=[J[s|sp([1<<p for p in Ridx],k)] for k in range(1<<len(Ridx))]
    RG=signed_subgroup(b0)
    msk=bits([i for i,k in enumerate(Ridx) if k<m])
    o=((1<<len(Ridx))-1)^msk
    local=sum(not (x|z)&o for x,z,h0 in RG)
    assert local<=2**q
    norm=sum(nm(x) for x in b0)
    for k in range(7):
        a=(rng.randrange(len(b0)),rng.randrange(len(b0)),rng.randrange(4))
        b=(rng.randrange(len(b0)),rng.randrange(len(b0)),rng.randrange(4))
        x=vector_under(a,b0); y=vector_under(b,b0)
        direct=reduce_cross(x,y,msk,norm)
        guess,num=kernel(RG,a,b,msk,len(Ridx))
        assert num in (0,local)
        assert all(direct.get(z,P0)==guess.get(z,P0) for z in direct.keys()|guess.keys())
        kernels+=1
    src=[ONE]
    for j in range(m):
        a,b=rng.choice((p0,p1))
        src=[cm(x,s) for s in (a,b) for x in src]
    src += [P0]*(2**N-len(src))
    out,H=state(gs,src)
    for weight in range(S.bit_count()+1):
        cum={}
        for y,z in enumerate(out):
            if (y&S).bit_count()==weight:
                cum[y&~S]=cp(cum.get(y&~S,P0),z)
        prob=sum(nm(u) for u in cum.values())/(2**H*comb(S.bit_count(),weight))
        D=min(weight,S.bit_count()-weight)+1
        pref=0
        for j in range(N):
            if bit(S,j):
                pref|=1<<j
                assert prob**2<=D*rd(out,pref,H)
                dickes+=1
    cuts+=1
print("PASS",cuts,"terminal Choi cuts,",kernels,"exact traced cross kernels and",
      dickes,"subset-Dicke screens")
