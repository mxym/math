"""Exact small-space replay for maximum-deficiency symmetric compression."""
from fractions import Fraction as F
from itertools import combinations, permutations
from random import Random
from verify_factor_joint_quadratic_fibres import (
    action, allspaces, basis, isotropic, pull, span,
)
if not __debug__:
    raise RuntimeError("Run without -O.")
rng=Random(808411)


def ker(rows,n):
    a=list(rows)
    piv=[]
    for j in range(n):
        z=len(piv)
        k=next((i for i in range(z,len(a)) if a[i]>>j&1),None)
        if k is None:
            continue
        a[z],a[k]=a[k],a[z]
        for i in range(len(a)):
            if i!=z and a[i]>>j&1:
                a[i]^=a[z]
        piv.append(j)
    return [(1<<j)|sum((a[i]>>j&1)<<p for i,p in enumerate(piv))
            for j in range(n) if j not in piv]


def rays(M,U):
    return basis(action(m,u) for m in M for u in U)


def deficiency(M,U):
    return len(U)-len(rays(M,U))


def iso(M,U):
    return all(isotropic(a,U) for a in M)


def intersect(A,B):
    X,Y=span(A),span(B)
    return basis(X&Y)


def cases():
    checked=moves=0
    for n in range(1,6):
        S=list(allspaces(n))
        for _ in range(15):
            M=[]
            for j in range(rng.randrange(1,4)):
                a=[0]*n
                for i in range(n):
                    for k in range(i,n):
                        c=rng.randrange(2)
                        a[i]|=c<<k
                        if i!=k:
                            a[k]|=c<<i
                M.append(a)
            ff=[deficiency(M,U) for U in S]
            top=max(ff)
            IS=[X for X in S if iso(M,X)]
            alpha=max(map(len,IS))
            # Different maximum-deficiency anchors must all work.
            tops=[a for a,v in zip(S,ff) if v==top]
            for U in rng.sample(tops,min(4,len(tops))):
                T=ker(rays(M,U),n)
                A=intersect(U,T)
                B=ker(rays(M,A),n)
                Y=basis(A+B)[len(A):]
                assert iso(M,A) and deficiency(M,A)==top
                assert span(B)==span(basis(U+T))
                assert len(Y)==n-2*len(A)+top
                Q=[pull(m,Y) for m in M]
                QQ=list(allspaces(len(Y)))
                assert max(deficiency(Q,W) for W in QQ)==0
                assert max(len(W) for W in QQ if iso(Q,W))+len(A)==alpha
                for X in IS:
                    X1=basis(intersect(X,B)+A)
                    assert len(X1)>=len(X) and iso(M,X1)
                    moves+=1
                checked+=1
    return checked,moves


def contraction(s,variant):
    E=list(combinations(range(s),2))
    t=len(E)
    n=t+s
    M=[[0]*n for _ in range(n)]
    def add(triple):
        for i,j,k in set(permutations(triple)):
            M[i][j]^=1<<k
    for j,(u,v) in enumerate(E):
        add((j,t+u,t+v))
    if variant:
        for j in range(s):
            add((t+j,t+j,t+j))
            if j:
                add((t+j-1,t+j-1,t+j))
                add((t+j-1,t+j,t+j))
        add((t,t+1,t+2))
    return M,t


def m_lin(M,u,n):
    row=[0]*n
    for j,T in enumerate(M):
        if u>>j&1:
            row=[v^w for v,w in zip(row,T)]
    return row


def examples():
    count=0
    mu=[]
    for s in (4,5):
        for v in (0,1):
            M,t=contraction(s,v)
            n=t+s
            X=[1<<i for i in range(t)]
            assert deficiency(M,X)==t-s and iso(M,X)
            assert ker(rays(M,X),n)==X
            assert not ker([u for m in M for u in m],n)  # no common radical
            if s==4:
                num=sum(1<<(n-len(basis(m_lin(M,u,n))))
                        for u in range(1<<n))
                D=2**(s-int(bool(v)))-1
                expr=F(1+F(2*(2**s-1)+D,2**(s-1)),2**(2*s))
                assert F(num,2**(2*n))==expr
                mu.append(expr)
            change=[1<<i for i in range(n)]
            for _ in range(2*n):
                i,j=rng.sample(range(n),2)
                change[i]^=change[j]
            hidden=[pull(m,change) for m in M]
            axes=[sum((w>>(t+i)&1)<<j for j,w in enumerate(change))
                  for i in range(s)]
            XX=ker(axes,n)
            assert deficiency(hidden,XX)==t-s and iso(hidden,XX)
            for _ in range(140):
                U=basis(rng.randrange(1<<n) for i in range(rng.randrange(n+1)))
                V=intersect(U,XX)
                dimy=len(U)-len(V)
                l=len(rays(hidden,V))
                f=deficiency(hidden,U)
                bound=F(l*(l-3),2)+dimy*(F(dimy+3,2)-s)
                assert f<=bound<=t-s
                if f==t-s:
                    assert span(U)==span(XX)
                count+=1
            # Check rank r of the joint quadratic t independent 2x2 blocks.
            J=[]
            for i in range(t):
                J.append((1<<i)|(1<<(i+t)))
                J.append((1<<i)|((1<<(i+t)) if i>=s else 0))
            assert len(basis(J))==t+s==n
    return count,[str(x) for x in mu]


if __name__=="__main__":
    print("exact compressed spaces and isotropic moves:",cases())
    print("hidden evaluations and exact density samples:",examples())
    print("PASS isotropic maximum-deficiency compression")
