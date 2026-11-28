#!/usr/bin/env python3
"""Exact finite replay of quadratic graph-code Clifford readout."""
from fractions import Fraction as Q
from random import Random

from verify_factor_cubic_global_parity import (
    basis, span, dot, lin, circ, mat, trans, phase_conj, degree, rand_circ, rand_phase)
from verify_factor_cubic_deterministic_output import pol

if not __debug__:
    raise RuntimeError("run without -O")

def table_q(k,e,rng):
    q=[]
    for t in range(e):
        terms=[x for x in range(1<<k) if x.bit_count()<=2 and rng.randrange(3)==0]
        q.append([sum(x&t==t for t in terms)&1 for x in range(1<<k)])
    return [sum(row[x]<<t for t,row in enumerate(q)) for x in range(1<<k)]

def support(B):
    I=1<<((len(B)-1).bit_length())
    s=[{i for i in range(I) if B[i][j]} for j in range(I)]
    nonempty=all(s)
    assert nonempty
    x0=min(s[0])
    M=basis({y^x0 for y in s[0]})
    b=len(M)
    assert M is not None and all(len(row)==1<<b for row in s)
    F=[min(s[1<<i])^x0 for i in range(I.bit_length()-1)]
    f=lambda x:x0^lin(F,x)
    r=span(M)
    assert all({f(x)^m for m in r}==z for x,z in enumerate(s))
    dual=basis([v for v in range(I) if all(not dot(v,m) for m in M)])
    return s,b,f,M,dual

def booleq(x):
    d=degree(x)
    assert d<=4
    return d

def check_graph(k,e,q,B,bd,Lg,g):
    n=k+e
    A=1<<k
    N=1<<n
    mask=A-1
    graph=lambda z:(q[z]<<k)|z
    L,ld=circ(k,Lg)
    s,b,f,M,dual=support(B)
    U=[lin(M,r) for r in range(1<<b)]
    allpar=[(i,t) for t in U for i in range(A)]
    ytable=[f(graph(i))^t for i,t in allpar]
    leak=[y!=graph(y&mask) for y in ytable]
    lc=sum(leak)
    for j in range(e):
        val=[(y^graph(y&mask))>>(k+j)&1 for y in ytable]
        booleq(val)
        assert not any(val) or 16*sum(val)>=len(val)
    P=[graph(x) for x in range(A)]
    C=[[B[x][y] for y in P] for x in P]
    W=phase_conj(C,g)
    G=mat(mat(trans(L),W),L)
    g2=[Q(G[i][i]**2,ld**2*bd) for i in range(A)]
    mean=sum(g2)/A
    exact=all(a==1 for a in g2)
    if lc:
        assert 16*lc>=len(allpar)
        assert not exact and mean<=Q(15,16)
        return 0,0,0,0,mean

    # Translations of all physical row fibers preserve graph points.
    row=[i for i in range(N) if B[P[0]][i]]
    a0=row[0]
    S={x^a0 for x in row}
    D={x&mask for x in S}
    assert len(D)==len(S)
    for m in S:
        assert all((x^m) in P for x in P)
        a,x=m>>k,m&mask
        assert all(q[z^x]^q[z]==a for z in range(A))
    res=True; dense=0; phase_checks=0; support_checks=0
    for bit in range(k):
        pt=[[(-1)**(z>>bit&1)*a for z,a in enumerate(row)] for row in L]
        MP=mat(pt,trans(L))
        u=next(x for x in range(A) if MP[x][0])
        sg=MP[u][0]
        v=sum(int(MP[u^(1<<j)][1<<j]==-sg)<<j for j in range(k))
        assert all(MP[z^u][z]==sg*((-1)**dot(v,z)) for z in range(A))
        translated=[(graph(y&mask ^u),graph(z^u)) for (z,t),y in zip(allpar,ytable)]
        miss=[False]*len(translated)
        for a in dual:
            val=[dot(a,p^f(w)) for p,w in translated]
            booleq(val)
            assert not any(val) or 16*sum(val)>=len(val)
            miss=[u or bool(v) for u,v in zip(miss,val)]
            support_checks+=1
        assert miss==[not B[p][w] for p,w in translated]
        csg=False
        if any(miss):
            csg=True
        else:
            err=[]
            for (z,t),y in zip(allpar,ytable):
                z0=y&mask
                lhs=W[z0^u][z^u]
                rhs=W[z0][z]*((-1)**dot(v,z0^z))
                assert abs(lhs)==abs(rhs)
                err.append(int(lhs!=rhs))
            booleq(err)
            assert not any(err) or 16*sum(err)>=len(err)
            csg=bool(sum(err))
            phase_checks+=len(err)
        WP=mat(W,MP)
        assert csg==(WP!=trans(WP))
        if csg:
            res=False
            num=sum((WP[i][j]-WP[j][i])**2
                    for i in range(A) for j in range(A))
            assert Q(num,A*bd*ld**2)>=Q(1,32)
    assert exact==res
    if not exact:
        assert mean<=1-Q(1,128)
    else:
        for x in range(A):
            a=next(y for y in range(A) if L[y][x])
            row=[y for y in range(A) if C[a][y]]
            w=row[0]
            assert {y^w for y in row}==D
            dense+=int(len(row)>1)
            assert all(L[y][x]!=0 for y in row)
            BD=basis(D)
            tt=[g[w^lin(BD,t)] for t in range(1<<len(BD))]
            assert degree(tt)<=2
            ans=sum(W[a][z]*L[z][x] for z in row)
            assert ans**2==bd*L[a][x]**2
            assert (ans*L[a][x]>0)==(G[x][x]>0)
    return 1,int(exact),dense,support_checks+phase_checks,mean

def gate(n,t,j):
    if t=="cz":
        d=1<<n
        return [[(1-2*int(x&j==j)) if x==y else 0 for y in range(d)] for x in range(d)],1
    return circ(n,[(t,j)])

def sample_B(n,rng):
    q,d=circ(n,rand_circ(n,rng))
    op=rng.choice(("x","z","h","cz"))
    if op=="cz":
        kk=rng.sample(range(n),2)
        b,l=gate(n,op,(1<<kk[0])|(1<<kk[1]))
    else: b,l=gate(n,op,rng.randrange(n))
    return mat(mat(trans(q),b),q),l*d*d

def extra():
    m=[]
    # A genuinely nonlinear graph q=z0 z1. A conditional CNOT with
    # q as control produces the deterministic logical cubic product.
    k,e=3,1; A=1<<k
    q=[int(z&3==3) for z in range(A)]
    B,d=circ(k+e,[("c",3,2)])
    z=check_graph(k,e,q,B,d,[("h",2)],[0]*A)
    assert z[1]==1
    L,ld=circ(k,[("h",2)])
    W=[[B[(q[a]<<k)|a][(q[b]<<k)|b] for b in range(A)] for a in range(A)]
    N=mat(mat(trans(L),W),L)
    assert [int(N[a][a]<0) for a in range(A)]==[int(x==7) for x in range(A)]
    m.append(z)
    # Non-monomial Clifford rows on the radical of the graph constraint.
    for k in (4,5):
        e=1; n=k+e; A=1<<k
        c,cd=circ(n,[("h",k-1),("h",k-2)])
        z,zd=gate(n,"cz",(1<<(k-1))|(1<<(k-2)))
        B=mat(mat(trans(c),z),c); d=zd*cd*cd
        q=[int(x&3==3) for x in range(A)]
        g=[int(x&7==7) if k==5 else int(x&3==3) for x in range(A)]
        out=check_graph(k,e,q,B,d,[("h",k-1),("h",k-2)],g)
        assert out[1]==1 and out[2]>0
        m.append(out)
    return m

def degree4_replay():
    rng=Random(605)
    total=0
    for n in (5,6,7):
        for j in range(20):
            inds=[[x for x in range(1<<n) if x.bit_count()<=2 and rng.randrange(5)==0]
                  for i in range(n)]
            coords=[sum((sum(x&m==m for m in seq)&1)<<i
                        for i,seq in enumerate(inds)) for x in range(1<<n)]
            q=[x%4 for x in pol(n,2,rng)]
            g=pol(n,3,rng)
            s=rng.randrange(1<<n)
            base=(g[s]-g[0])%8
            tab=[(g[t^s]-g[t]-base+2*q[t])%8 for t in coords]
            a=tab[:]
            for i in range(n):
                for x in range(1<<n):
                    if x>>i&1: a[x]=(a[x]-a[x^(1<<i)])%8
            assert not any(w for x,w in enumerate(a) if x.bit_count()>4)
            cs=sum(w!=0 for w in tab)
            if cs: assert 16*cs>=len(tab)
            total+=len(tab)
    return total

if __name__=="__main__":
    rng=Random(5895)
    R=[]
    for k,e in ((2,1),(3,1),(3,2),(4,1)):
        for i in range(25):
            B,d=sample_B(k+e,rng)
            R.append(check_graph(k,e,table_q(k,e,rng),B,d,rand_circ(k,rng),
                                 rand_phase(k,rng)))
    R+=extra()
    assert Q(255,256)**2>1-Q(1,128)
    print("PASS quadratic graph readout; cases/preserved/exact/dense/identities:",
          (len(R),*[sum(z[i] for z in R) for i in range(4)]),
          "mod8 composition points:",degree4_replay())
