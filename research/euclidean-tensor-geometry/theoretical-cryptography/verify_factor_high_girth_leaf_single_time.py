#!/usr/bin/env python3
"""Exact finite replay for the two-port and full-spectrum moment expansions."""
from fractions import Fraction as F
from math import prod
from verify_factor_constant_gap_vertex_return import (
    graph as old_graph, regularize, fourier_profiles, q_expected)
from verify_factor_high_girth_leaf_return import edge as gadget

if not __debug__:
    raise RuntimeError("exact replay requires assertions")

PAIRS=((0,0),(0,1),(1,1))

def advance(adj,x):
    return [sum(v*x[w] for w,v in row) for row in adj]

def observed(adj,src,targets,M):
    x=[0]*len(adj)
    x[src]=1
    ys=[[] for w in targets]
    for k in range(M+1):
        for w,a in zip(targets,ys): a.append(x[w])
        if k<M: x=advance(adj,x)
    return ys

def scalar(sq,ports,M,mirror=False):
    # A directed rational representative under diagonal similarity:
    # both near diagonal factors are one, both far are prod(left sq).
    if mirror:
        diag=prod(sq)
        sq=sq+sq[::-1]; ports=ports+ports[-2::-1]
    n=len(sq)+1
    A=[[] for _ in range(n)]
    assert sq[0]==1
    for i,w in enumerate(sq):
        A[i].append((i+1,1)); A[i+1].append((i,w))
    for i,d in enumerate(ports):
        for j in range(d):
            A[i].append((len(A),1)); A.append([(i,3)])
    ans=[]; ret=[]
    for i,j in PAIRS:
        tr=[i]+([n-1-i] if mirror else [])
        vals=observed(A,j,tr,M)
        ans.append(vals[0])
        if mirror: ret.append([F(t,diag) for t in vals[1]])
    return ans,ret

def scalar_coeffs(half,jh,gates,profiles,M):
    α=[[F(0)]*(M+1) for i in PAIRS]
    β=[[F(0)]*(M+1) for i in PAIRS]
    for ports in profiles:
        A,B=scalar(half,ports,M,True)
        unsigned=half[:]
        for j in jh: unsigned[j]=4
        C=[[F(0)]*(M+1) for i in PAIRS]
        seen=set()
        for j,i in zip(jh,gates):
            if i in seen: continue
            seen.add(i)
            pref,_=scalar(unsigned[:j],ports[:j+1],M)
            for a,row in enumerate(pref):
                for k,x in enumerate(row): C[a][k]+=F(x,2**len(seen))
        G,H=scalar(unsigned,ports,M,True)
        for a in range(len(PAIRS)):
            for k in range(M+1):
                C[a][k]+=(G[a][k]+H[a][k])/2**len(seen)
                α[a][k]+=(C[a][k]+A[a][k])/18
                β[a][k]+=B[a][k]/18
    return α,β

def mul(a,b,M):
    out=[0]*(M+1)
    js=[(j,x) for j,x in enumerate(b) if x]
    for i,x in enumerate(a):
        if not x: continue
        for j,y in js:
            if i+j>M: break
            out[i+j]+=x*y
    return out

def full_coeffs(α,β,L,h,M):
    fs,_,marks=gadget(L,h,True)
    adj=[list(row.items()) for row in fs]
    rr,ro=observed(adj,0,(0,L-1),M)
    l,r,d=observed(adj,marks[0],(0,L-1,marks[0]),M)
    # Test the reflected endpoint diagonal, not just the left endpoint.
    assert rr==observed(adj,L-1,(L-1,),M)[0]
    γ=[1,0]+[-3*x for x in rr[:M-1]]
    δ=[0,0]+ro[:M-1]
    gi=[1]+[0]*M
    nz=[(j,x) for j,x in enumerate(γ) if j and x]
    for k in range(1,M+1):
        gi[k]=-sum(gi[k-j]*x for j,x in nz if j<=k)
    one=[1]+[0]*M
    assert mul(γ,gi,M)==one
    g=mul(δ,gi,M)
    assert next(i for i,t in enumerate(g) if t)==L+1
    products=(mul(l,l,M),[2*x for x in mul(l,r,M)],mul(r,r,M))
    out=[d[:],[0]*(M+1)]
    qpow=one[:]
    for j in range(M//(L+1)+1):
        for k in range(len(PAIRS)):
            t=mul(mul(products[k],gi,M),qpow,M)
            for a,table in enumerate((α,β)):
                if table[k][j]:
                    for i,x in enumerate(t[:M-1]): out[a][i+2]+=table[k][j]*x
        qpow=mul(g,qpow,M)
    return out

def expand(A,v,w,L,h):
    fs,_,marks=gadget(L,h,True)
    Anew=[[] for _ in A]
    b=None
    for i,row in enumerate(A):
        for j,s in row:
            assert s==1
            if i>=j: continue
            off=len(Anew)
            Anew.extend([[(off+u,c) for u,c in r.items()] for r in fs])
            for end,z in ((i,off),(j,off+L-1)):
                Anew[end].append((z,1)); Anew[z].append((end,1))
            if (i,j)==(v,w): b=off+marks[0]
    assert b is not None and len(Anew[b])==1
    return Anew,b

def test(L,h,n,m,gates,end_signs):
    assert gates[-1]==n-1 and gates.count(n-1)==1
    signs=tuple(tuple(-1 if (i+1)%3==0 and x%2 else 1
                      for x in range(2**n)) for i in range(len(gates)))
    assert all(all(r[x]==r[x^(1<<(n-1))] for x in range(2**n)) for r in signs)
    R=1<<(n-1)
    _,cov0,half,jh,layer=old_graph(n,m,gates,signs,end_signs[0],1)
    profiles=fourier_profiles(cov0,layer,len(half))
    M0=2*len(half)+8
    α,β=scalar_coeffs(half,jh,gates,profiles,M0)
    M=(L+1)*M0
    aa,bb=full_coeffs(α,β,L,h,M)
    assert any(bb) and not any(bb[1::2]) and not any(aa[1::2])
    assert aa[0]==1 and bb[0]==0
    first=next(i for i,x in enumerate(bb) if x)
    assert first>=2*len(half)*(L+1)
    cc=0
    response=[]
    for end,sgn in zip(end_signs,(1,1,1,-1)[:len(end_signs)]):
        q0=q_expected(n,gates,signs,end)
        q=sgn*q0
        _,A0,H,J,lev=old_graph(n,m,gates,signs,end,sgn)
        assert (H,J,list(lev))==(half,jh,list(layer)) and len(A0[0])==1
        A=regularize(A0,lev)
        u,w=0,9*A0[0][0][0]
        assert (w,1) in A[u] and lev[A0[0][0][0]]==1
        vs=[u,w]
        for k,(i,j) in enumerate(PAIRS):
            vals=observed(A,vs[j],[vs[i]],M0)[0]
            assert vals==[a+q*b for a,b in zip(α[k],β[k])]
            cc+=len(vals)
        B,y=expand(A,u,w,L,h)
        vals=observed(B,y,[y],M)[0]
        assert vals==[a+q*b for a,b in zip(aa,bb)]
        assert all(abs(x)<=3**i for i,x in enumerate(vals))
        cc+=len(vals); response.append((q,len(B)))
    assert response[0][0]==1 and response[1][0]==-1
    assert any(abs(q)<1 for q,D in response)
    assert len({D for q,D in response})==1
    return cc,first,response

if __name__=="__main__":
    p=test(4,0,2,1,(0,1),[(1,1),(-1,-1),(1,-1),(-1,1)])
    q=test(4,1,3,1,(0,1,2),[(1,)*4,(-1,)*4,(1,1,1,-1),(1,1,-1,1)])
    print("two physical cubic-clock families:",p,q)
    assert p[0]+q[0]>2500
    assert F(1,80)-F(2,1000)>F(1,100)
    assert F(1,1200)-F(3,10**5)-F(1,10**4)>F(1,2000)
    assert F(1,576000000)-F(2,10**10)>F(1,10**9)
    print("PASS two-port propagation and single-time constants")
