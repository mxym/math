#!/usr/bin/env python3
"""Exact two-channel examples and observer-fixed realization checks."""
from itertools import product
from random import Random
from sympy import Matrix, eye, diag, zeros, Rational

J=Matrix([[0,1],[-1,0]])

def normalize(Rs, poles, upto=4):
    q=Rs[0].rows
    assert sum(Rs,zeros(q))==eye(q)
    cs,bs,dd=[],[],[]
    for R,xi in zip(Rs,poles):
        _,piv=R.rref()
        if not piv:
            continue
        C=R[:,list(piv)]
        B=Matrix.hstack(*(C.gauss_jordan_solve(R[:,j])[0] for j in range(q)))
        assert C*B==R
        cs.append(C)
        bs.append(B)
        dd.extend([xi]*C.cols)
    C=Matrix.hstack(*cs)
    B=Matrix.vstack(*bs)
    T=Matrix.hstack(B,*C.nullspace())
    M=T.inv()*diag(*dd)*T
    assert (T.inv()[:q,:]==C)
    X=eye(M.rows)
    for k in range(upto+1):
        R=sum((xi**k*S for xi,S in zip(poles,Rs)),zeros(q))
        assert X[:q,:q]==R
        X=X*M
    return M


rng=Random(1901)
samples=[]
for t in range(1,6):
    for _ in range(8):
        samples.append([rng.randint(1,12) for i in range(t)])
classes=[0,0]
powers=choices=0
for weights in samples:
    W=sum(weights)
    H=[diag(x,-x) for x in weights]
    if W!=1:
        H.append(diag(1-W,0))
    H.append(diag(0,1+W))
    t=len(H)
    choices+=2**len(weights)
    good=[s for s in product((-1,1),repeat=len(weights))
          if sum(a*b for a,b in zip(s,weights))==0]
    s=next(iter(good),None)
    if s:
        K=[a*b for a,b in zip(s,weights)]
        classes[0]+=1
    else:
        K=[-sum(weights[1:]),*weights[1:]]
        classes[1]+=1
    K+=[0]*(t-len(K))
    R=[h+k*J for h,k in zip(H,K)]
    assert all(h==(r+r.T)/2 for h,r in zip(H,R))
    assert sum(r.rank() for r in R)==t+(s is None)
    p=[Rational(i,20*t) for i in range(1,t+1)]
    M=normalize(R,p)
    assert M.rows==t+(s is None)
    powers+=5
print("Two-channel signed-area panels / balanced and one-extra-state / tried signs / lag identities:",
      len(samples), classes, choices, powers)

# One invisible residue may strictly increase the realized dimension but never
# improves the minimum. Its exact area is absorbed into a visible residue.
H=[diag(1,-1),diag(0,2)]
K=J
x=[Rational(1,29),Rational(2,29),Rational(3,29)]
M=normalize([H[0]+K,H[1],-K],x)
N=normalize(H,x[:2])
assert M.rows==4 and N.rows==3
U,V=eye(M.rows),eye(N.rows)
for _ in range(16):
    assert U[:2,:2]+U[:2,:2].T==V[:2,:2]+V[:2,:2].T
    U,V=U*M,V*N
# A mandatory definite rank two residue supplies all balance slack.
R=[diag(2,-2)+2*J,diag(1,4)-2*J,diag(-2,0),diag(0,-1)]
M=normalize(R,[Rational(k,31) for k in range(1,5)])
assert M.rows==5
print("Absorption lag checks / definite-slack minimum dimension:",16,M.rows)
