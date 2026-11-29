#!/usr/bin/env python3
"""Numerical sanity checks for flat-heat-jet-dissipation.md (NumPy/SciPy).
No quadrature sign is used to prove the all-orders theorem.
"""
from itertools import product
from math import factorial, pi, sqrt, exp
import numpy as np
from scipy.special import eval_hermitenorm


def indices(n,j):
    return [a for a in product(range(j+1),repeat=n) if sum(a)<=j]


def jets(B,cosets,t,J,grid):
    n = B.shape[0]
    cells = np.array(list(product((np.arange(grid)+.5)/grid-.5,repeat=n)))
    x = cells @ B.T
    sig = sqrt(2*t)
    axes = indices(n,J)
    zero = axes.index((0,)*n)
    ws = np.zeros((len(x),len(axes)))
    dw = np.zeros((len(x),len(axes),n))
    maxw = J+1
    for Q,off in cosets:
        x0 = x @ Q.T + off
        for digits in product(range(-4,5),repeat=n):
            v = (x0 + B @ digits)/sig
            g = (2*pi*sig*sig)**(-n/2) * np.exp(-np.sum(v*v,axis=1)/2)
            if max(g) < 1e-36:
                continue
            polys = [[eval_hermitenorm(h,z)/sqrt(factorial(h))
                       for h in range(maxw+1)] for z in v.T]
            for p,a in enumerate(axes):
                f = np.prod([polys[i][e] for i,e in enumerate(a)],axis=0)
                ws[:,p] += g*f
                for i in range(n):
                    gp = -sqrt(a[i]+1)/sig*g*polys[i][a[i]+1]
                    for k in range(n):
                        if k!=i:
                            gp*=polys[k][a[k]]
                    dw[:,p,:] += gp[:,None]*Q[i,:]
    weight = ws[:,zero]*abs(np.linalg.det(B))/(len(cosets)*len(x))
    assert abs(sum(weight)-1)<1e-12, (B,t,sum(weight))
    s = ws/ws[:,zero,None]
    ds = (dw-s[:,:,None]*dw[:,zero,None,:])/ws[:,zero,None,None]
    assert np.max(np.abs(weight @ s[:,1:])) < 2e-11
    return axes, weight, s, ds


def gram(q,wt):
    return q.T@(wt[:,None]*q)


def family(B,cosets,t,J,grid):
    ix,w,s,ds=jets(B,cosets,t,J,grid)
    orders=np.array([sum(a) for a in ix])
    G=gram(s,w)
    ans=[]
    for j in range(1,J+1):
        I=np.where(orders==j)[0]
        L=np.where((orders>0)&(orders<j))[0]
        c = np.linalg.solve(G[L[:,None],L],G[L[:,None],I])
        R=s[:,I]-s[:,L]@c
        G_j=gram(R,w)
        D=ds[:,I,:]-np.einsum("xla,li->xia",ds[:,L,:],c)
        q=2*t*np.einsum("x,xia,xja->ij",w,D,D)-j*G_j
        if len(L):
            assert np.max(np.abs(s[:,L].T@(w[:,None]*R)))<2e-13
        assert np.max(np.abs(s[:,I].T@(w[:,None]*R)-G_j))<2e-13
        assert np.linalg.eigvalsh(G_j).min() > 0
        assert np.linalg.eigvalsh(G_j).max() < 1
        ans.append((G_j,q))
    return ans, G, orders


def main():
    rows = [
        (np.array([[1.0]]),[(np.eye(1),np.zeros(1))],2,5,128,(.010,.020,.035)),
        (np.array([[1.,.34],[0.,.84]]),[(np.eye(2),np.zeros(2))],2,3,96,(.012,.024,.040)),
    ]
    for a in (0.,1/7):
        cosets=[(np.eye(2),np.zeros(2)),(np.diag([-1.,1.]),np.array([-2*a,1.]))]
        rows.append((np.diag([1.,2.]),cosets,2 if a==0 else 1,3,112,(.012,.024,.039)))
    checks=0
    eps=1e-4
    for B,cosets,kappa,J,grid,times in rows:
        first=None
        for t in times:
            center, G, orders = family(B,cosets,t,J,grid)
            if kappa==2:
                oo=(orders[:,None]+orders[None,:])%2!=0
                assert np.max(np.abs(G[oo]))<3e-13
            elif first is None:
                oo=(orders[:,None]+orders[None,:])%2!=0
                assert np.max(np.abs(G[oo])) > 1e-6
            lower,_,_=family(B,cosets,t*exp(-eps),J,grid)
            upper,_,_=family(B,cosets,t*exp(eps),J,grid)
            for j,((F,Q),(U,_),(L,_)) in enumerate(zip(center,upper,lower),start=1):
                err=np.max(np.abs((L-U)/(2*eps)-Q))
                assert err < 7e-7, (B,len(cosets),kappa,j,t,err)
                gap=np.linalg.eigvalsh(Q-kappa*(F-F@F)).min()
                assert gap > 0, (kappa,j,t,gap)
                if first:
                    old_t, old = first
                    inv=np.linalg.inv(F)
                    old_inv=np.linalg.inv(old[j-1][0])
                    diff=(inv-np.eye(len(F)))/t**kappa - (old_inv-np.eye(len(F)))/old_t**kappa
                    assert min(np.linalg.eigvalsh((diff+diff.T)/2)) > 0
                checks+=1
            first=t,center
    print("PASS: normalized jets, analytic dissipation, logistic gap and inverse bound =",checks)


if __name__ == "__main__":
    main()
