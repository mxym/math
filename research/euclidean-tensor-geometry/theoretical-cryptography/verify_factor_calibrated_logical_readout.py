#!/usr/bin/env python3
"""Exact word compression and selected-mass calibration replay."""
from itertools import product
from verify_factor_one_logical_magic import E,Z,MU,sums,mult,times,cj,par
from verify_factor_redundant_magic_checks import mul as pmul,comm,single
from verify_factor_product_magic_width import rr

I=(0,0,0)


def addv(A,B):
    return [sums((a,b)) for a,b in zip(A,B)]


def scalev(A,a):
    return [mult(a,v) for v in A]


def phasebit(q,y):
    return (4*q[2]+8*par(q[1]&y))%16


def apply(A,q):
    B=[Z]*len(A)
    for y,a in enumerate(A):
        B[y^q[0]]=mult(a,E[phasebit(q,y)])
    return B


def prep(n,word,A=None):
    if A is None: A=[E[0]]+[Z]*((1<<n)-1)
    for P,s in reversed(word):
        A=addv(scalev(A,MU[0]),scalev(apply(A,P),times(MU[1],s)))
    return A


def cnot(n,x):
    return x^(((x&1)!=0)<<n)


def copy(n,A):
    N=[Z]*len(A)
    for i,a in enumerate(A): N[cnot(n,i)]=a
    return N


def cconj(n,P):
    x,z,k=P
    return cnot(n,x),z^((z>>n)&1),k


def fold(n,W):
    P=[p[0] for p,s in W]
    idx=[]
    for i in range(len(P)):
        if rr([P[u] for u in idx]+[P[i]])>len(idx): idx.append(i)
    J=[i for i in range(len(P)) if i not in idx]
    e=0
    for b in range(1<<len(J)):
        shift=sum((b>>r&1)<<i for r,i in enumerate(J))
        A=[Z]*(1<<(n+1))
        for u in range(1<<len(W)):
            p=I
            coeff=E[8*par(u&shift)]
            for j,(g,s) in enumerate(W):
                if u>>j&1:
                    p=pmul(p,g)
                    coeff=mult(coeff,times(MU[1],s))
                else:
                    coeff=mult(coeff,MU[0])
            A[p[0]]=sums((A[p[0]],mult(coeff,E[4*p[2]])))
        S=[(q,(-s if (shift>>j)&1 else s)) for j,(q,s) in enumerate(W)]
        assert len(idx)==rr(P)
        assert A==prep(n+1,S)
        assert sums(mult(cj(v),v) for v in A)==times(E[0],4**len(W))
        e+=1
    return len(idx),e


def exact_group(n,W,r,probs):
    t=len(W)
    piv=[]
    X=[p[0] for p,s in W]
    for j,x in enumerate(X):
        if rr([X[i] for i in piv]+[x])>len(piv): piv.append(j)
    assert len(piv)==r
    piv_map={0:0}
    for i in piv:
        piv_map.update({x^X[i]:a^(1<<i) for x,a in tuple(piv_map.items())})
    def word_phase(x):
        p=I
        for j,(g,s) in enumerate(W):
            if x>>j&1:p=pmul(p,g)
        return p[2]
    H=[]
    for j,x in enumerate(X):
        if j in piv: continue
        a=(1<<j)^piv_map[x]
        k=-word_phase(a)%4
        v=0
        for i in range(t):
            b=(word_phase(1<<i)-word_phase(a^(1<<i))-k)%4
            assert not b%2
            v|=(b//2)<<i
        H.append((a,v,k))
    samp=[cnot(n,x) for x in X]
    js=[]
    for i in range(n):
        u=sum((x>>i&1)<<j for j,x in enumerate(samp))
        if rr(js+[u])>len(js): js.append(u)
    assert len(js)==r-1
    H += [(0,u,0) for u in js]
    v=sum((x>>n&1)<<j for j,x in enumerate(samp))
    O=(0,v,0)
    assert len(H)==t-1 and rr([x|(z<<t) for x,z,k in H])==t-1
    G=[I]
    for h in H:
        assert all(not comm(h,g) for g in G) and not comm(h,O)
        G += [pmul(h,g) for g in G]
    S=sum((s<0)<<j for j,(p,s) in enumerate(W))
    def get(O):
        P=[single(t,pmul(O,h),S,0) for h in G]
        a,b=[sum(p[i] for p in P) for i in (0,1)]
        return sums((times(E[0],a),times(E[2],b),times(E[6],-b)))
    cl2=[mult(cj(a),a) for a in probs]
    cl=sums(cl2)
    nu=sums((cl2[0],times(cl2[1],-1)))
    den=t-1+(t+1)//2
    assert times(get(I),1<<(3*t-r))==times(cl,1<<den)
    assert times(get(O),1<<(3*t-r))==times(nu,1<<den)
    # Compute the calibrated selected mass from the actually projected Pauli
    # word event and independently computed single-site norm factors.
    num_pair=mult(mult(cj(MU[0]),MU[0]),mult(cj(MU[1]),MU[1]))
    assert num_pair==times(E[0],2)
    num_cal=get(I)
    for j in range(r-1): num_cal=mult(num_cal,num_pair)
    den_cal=den+4*(r-1)
    rank_cal=t+2*(r-1)-1
    assert times(num_cal,1<<(2*t+rank_cal))==times(cl,1<<den_cal)

def test(n,W):
    nwords=len(W)
    state=prep(n,W)
    probs=[sums(mult(cj(a),a) for i,a in enumerate(state) if i&1==j) for j in (0,1)]
    assert sums(probs)==times(E[0],4**nwords)
    extended=state+[Z]*(1<<n)
    reverse=[(x,-s) for x,s in reversed(W)]
    Wtot=[(cconj(n,x),s) for x,s in reverse]+W
    A=prep(n+1,reverse,copy(n,extended))
    assert A==copy(n,prep(n+1,Wtot))
    assert A[0]==probs[0] and A[1<<n]==probs[1]
    r,synd=fold(n,Wtot)
    assert r
    exact_group(n,Wtot,r,probs)
    return r,synd


def anti_case():
    # Three physical sites: Z on last two is the initial code; two commuting
    # checks anticommute independently, giving two exactly coherent turns.
    G=[(0,2,0),(0,4,0)]
    F=[(2,1,0),(4,0,0)]
    assert not comm(F[0],F[1])
    assert [[comm(a,b) for a in G] for b in F]==[[1,0],[0,1]]
    A=[MU[0],MU[1]]+[Z]*6
    B=A
    for f,g in zip(F,G):
        B=addv(B,apply(B,pmul(f,g)))
    C=A
    for f in F:
        C=addv(C,apply(C,f))
    assert B==C
    # With unnormalized (I+F) factors, squared norm multiplies by 4; projection
    # divides by 2 for each amplitude factor, hence success 1/4.
    assert sums(mult(cj(x),x) for x in B)==times(sums(mult(cj(x),x) for x in A),4)


def main():
    A=[((1,0,0),1)]
    cases=[(1,A),(1,A*4),(2,[((1,0,0),1),((2,1,0),-1)]),
           (2,[((1,0,0),1),((2,0,0),1),((1,2,0),1)])]
    ranks=[]; tests=0
    for n,P in cases:
        q,t=test(n,P); ranks.append(q); tests+=t
    anti_case()
    print(f"PASS four word/cleanup samples (ranks {ranks}), {tests} exact word syndromes, "
          "dyadic calibration and anticommuting projection check")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("run in normal Python mode without -O")
    main()
