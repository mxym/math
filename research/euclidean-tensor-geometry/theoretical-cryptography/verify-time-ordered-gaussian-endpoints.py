#!/usr/bin/env python3
"""Finite, synthetic clock and quadratic endpoint checks."""
from fractions import Fraction as Q
from itertools import product, permutations
from math import cos, sin, pi, exp


def b(q):
    return 1/(4*cos(pi/(q+2))**2)


def ascending_coeffs(labels, times):
    """times is a list of (center, weight) pulses per directed arc."""
    return [sum((a*b1 for s,a in times[i] for t,b1 in times[j] if s<t),Q(0))
            for i,j in zip(labels,labels[1:]+labels[:1])]


def balanced_times(q, labels, k):
    """Trigonometric two-level masses, rationalized only for replay."""
    out = [[] for i in range(q)]
    out[labels[0]] = [(Q(0),Q(1))]
    for i in range(1,k):
        al = pi/(k+2)
        hi = Q(sin(i*al)/(2*cos(al)*sin((i+1)*al))).limit_denominator(10**9)
        out[labels[i]] = [(Q(-i),1-hi),(Q(k+1-i),hi)]
    if k<q:
        for i in range(k,q):
            out[labels[i]] = [(Q(q-i,2*(q-k+1)),Q(1))]
    return out


def times(q, kind):
    f = list(range(q))
    r = list(reversed(f))
    if kind == "strict":
        T = [[(q-i,Q(1))] for i in f]
        U = [[(i,Q(1))] for i in f]
    elif kind == "adjacent":
        base=[[(0,Q(1))],[(-2,Q(1,2)),(2,Q(1,2))],[(1,Q(1))],[(Q(1,2),Q(1))]]
        T=base
        U=base[::-1]
        assert q==4
    else:
        T=balanced_times(q,f,q)
        U=balanced_times(q,r,q)
    ps=ascending_coeffs(f,T)
    us=ascending_coeffs(r,U)
    p=[0]*q
    v=[0]*q
    for i,x in zip(f,ps):
        p[i]=x
    for i,x in zip(r,us):
        v[i]=x
    return T,U,p,v


def schedule(q,kind):
    T,U,p,v=times(q,kind)
    # Split clockwise and counterclockwise pulses into separate intervals.
    # This preserves every relevant directed comparison.
    slew=[(s,i,(i+1)%q,w) for i,row in enumerate(T) for s,w in row]
    offs=max(s for s,i,j,w in slew)-min(s for row in U for s,w in row)+1
    slew+= [(s+offs,i,(i-1)%q,w) for i,row in enumerate(U) for s,w in row]
    assert len({s for s,i,j,w in slew})==len(slew)
    return sorted(slew),p,v


def expansion(q,pulses):
    A=[[Q(0)]*q for _ in range(q)]
    H=[[Q(0)]*q for _ in range(q)]
    for _,i,j,w in pulses:
        # Right multiplication by w(E_ij-E_ii) and its own half-square.
        for k in range(q):
            H[k][j]+=w*A[k][i]
            H[k][i]-=w*A[k][i]
        H[i][j]-=w*w/2
        H[i][i]+=w*w/2
        A[i][j]+=w
        A[i][i]-=w
    return A,H


def compare(q,kind,a=None):
    pulses,p,v=schedule(q,kind)
    A,H=expansion(q,pulses)
    C=[[Q(0)]*q for _ in range(q)]
    B=[[Q(0)]*q for _ in range(q)]
    for i in range(q):
        assert A[i][i]==-2 and A[i][(i+1)%q]==A[i][(i-1)%q]==1
        C[i][(i+2)%q]+=p[i]
        C[i][(i-2)%q]+=v[i]
        B[i][i]=C[i][i]=Q(4)
        for j in ((i+1)%q,(i-1)%q):
            C[i][j]=-2-(p[i]+v[i])/2
            B[i][j]=-2
        assert sum(C[i])==sum(H[i])==0
        assert all(C[i][j]==H[i][j] for j in range(q) if j!=i and not A[i][j])
    maxent=max(abs(C[i][j]-B[i][j]) for i in range(q) for j in range(q))
    row=[sum(abs(c-b0) for c,b0 in zip(C[i],B[i]))/2 for i in range(q)]
    if kind=="strict":
        assert sum(row)/q==Q(2,q)
    if kind=="adjacent":
        assert maxent==Q(1,2) and row==[Q(1,2)]*q
    if kind=="balanced":
        assert abs(float(maxent)-b(q)) < 1e-12
    if a is not None:
        # Compose elementary one-jump Poisson matrices at positive times.
        mat=[[float(i==j) for j in range(q)] for i in range(q)]
        for _,i,j,w in pulses:
            duration=float(w)*(a+a*a*float(C[i][j]-H[i][j]))
            assert duration>=0
            g=1-exp(-duration)
            for k in range(q):
                mass=g*mat[k][i]
                mat[k][i]-=mass
                mat[k][j]+=mass
        assert max(abs(mat[i][j]-float(i==j)-a*float(A[i][j])-a*a*float(C[i][j]))
                   for i in range(q) for j in range(q))<20*a**3
    return B,C,maxent,sum(row)/q,max(row)


def tensor_test(q,kind,D):
    _,C,m,av,w=compare(q,kind,.0001)
    B,_,_,_,_=compare(q,kind,.0002)
    # Common first-order factors cancel all mixed second-order terms.
    pts=list(product(range(q),repeat=D))
    errs=[]
    m2=0
    for x in pts:
        e=Q(0)
        for y in pts:
            val=sum((C[x[i]][y[i]]-B[x[i]][y[i]] for i in range(D)
                if all(x[j]==y[j] for j in range(D) if j!=i)),Q(0))
            val=abs(val)
            e+=val/2
            m2=max(m2,val)
        errs.append(e)
    assert m2==m and sum(errs)/len(pts)==D*av and max(errs)==D*w
    return len(pts)**2


def basic_checks():
    perm_n=0
    arr_n=0
    for q in range(3,9):
        for p in permutations(range(q)):
            asc=sum(p[i] < p[(i+1)%q] for i in range(q))
            assert 1<=asc<=q-1
            perm_n+=1
    for q in range(4,36):
        for k in range(2,q+1):
            x=ascending_coeffs(list(range(q)),balanced_times(q,list(range(q)),k))
            assert all(abs(float(p)-b(k))<1e-12 for p in x[:k])
            assert x[k:]==[Q(0)]*(q-k)
            arr_n+=1
    return perm_n,arr_n


if __name__=='__main__':
    print("PASS cyclic orders and embedded active blocks", basic_checks())
    cases=[(4,"adjacent",1),(4,"adjacent",2),(4,"adjacent",3)]
    for q in (5,6,7,8):
        cases.extend(((q,"strict",2),(q,"balanced",2)))
    print("PASS exact quadratic jets and tensor entries",sum(tensor_test(*e) for e in cases))
