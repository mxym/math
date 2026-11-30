"""Exact period operator-Schmidt spectrum on balanced intact-first-triple cuts."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, sqrt
from random import Random
from collections import Counter
from time import perf_counter
import sys
import numpy as np
from verify_factor_nonflat_matching_gram import matchings, phase
if not __debug__:raise RuntimeError("Use ordinary Python mode.")

def pairs(M,L):
    L=set(L)
    return [a if len(a)==2 else b for g in M
            for a,b in [(set(g)&L,set(g)-L)] if a and b]

def reasonable_cuts(M,n):
    k=len(M[0])
    for J in combinations(range(k),k//2):
        if k%2==0 and 0 not in J:continue
        L={v for j in J for v in M[0][j]}
        q,r=[pairs(m,L) for m in M[1:]]
        b,c=len(q),len(r);overlap=len(set.union(set(),*q)&set.union(set(),*r))
        yield J,b,c,overlap

def keep_rank(ncut,epsilon):
    # Full Choi squared norm is one. The tensor binomial masses are sorted.
    tail=1<< (2*ncut);cnt=0;den=tail
    for w in range(ncut+1):
        mass=3**(ncut-w);mult=comb(ncut,w)
        need=F(tail,den)-epsilon**2
        k=min(mult,max(0,(need*den/mass).__ceil__()))
        tail-=k*mass;cnt+=k
        if F(tail,den)<=epsilon**2:
            assert not cnt or F(tail+mass,den)>epsilon**2
            return cnt
    raise AssertionError("full spectrum must suffice")

def self_test():
    rng=Random(585010);n=6;N=1<<n
    X=np.arange(N);W=np.array([[(-1)**((x&y).bit_count()&1) for x in range(N)] for y in range(N)])
    for _ in range(14):
        M=[]
        for j in range(3):
            z=rng.sample(range(n),n)
            M.append([tuple(z[i:i+3]) for i in range(0,n,3)])
        L=set(M[0][0]);R=set(range(n))-L;B,C=[pairs(m,L) for m in M[1:]]
        order=sorted(L)+sorted(R)
        perm=np.array([sum(((int(x)>>j)&1)<<v for j,v in enumerate(order)) for x in X])
        V=phase(X,M[2])[:,None]*W*phase(X,M[1])[None,:]/sqrt(N)
        a=V[np.ix_(perm,perm)].reshape(8,8,8,8).transpose(1,3,0,2).reshape(64,64)/sqrt(N)
        s=np.linalg.svd(a,compute_uv=False)**2
        m=len(B)+len(C)
        exact=[3**(m-g)/4**m for g in range(m+1) for _ in range(comb(m,g))]
        assert np.allclose(s[:len(exact)],exact,atol=3e-15) and np.max(s[len(exact):])<1e-14
        bb,cc=set.union(set(),*B),set.union(set(),*C)
        ib,ic=sum(1<<j for j in bb),sum(1<<j for j in cc)
        Z=V[(X&ic)==ic,:][:,(X&ib)==ib]
        assert abs(np.linalg.svd(Z,compute_uv=False)[0]**2-2.0**(-len(bb&cc)))<3e-15

def report(n,k):
    t=perf_counter();M=matchings(n);cuts=list(reasonable_cuts(M,n));assert len(cuts)==10
    e1,e2,e3=F(1,20),F(1,40),F(1,40*k)
    row=[(sum((b,c)),J,b,c,g,[keep_rank(b+c,e) for e in (e1,e2,e3)]) for J,b,c,g in cuts]
    row.sort()
    m=row[0][0];R=(1<<m);p=[min(x[-1][i] for x in row) for i in range(3)]
    assert (m,R,p)==({15:(8,256,[232,246,255]),18:(9,512,[455,487,506])}[n])
    # Error lower bound from restricting any omitted canonical history to
    # one column or row. No nonempty canonical deletion can meet epsilon_3.
    assert all(F(1,1<<min(b,c))>e3 for J,b,c,g in cuts)
    print(n,k,'(crossings at banks B/C, count)',sorted(Counter((b,c) for J,b,c,g in cuts).items()),
          'minimum crossing sum / rank / required ranks',m,R,p,
          'min-rank cuts (J / B / C / pins-overlap / single-delete squared error)',
          [(J,b,c,g,F(1,1<<g)) for mm,J,b,c,g,p in row if mm==m],
          'seconds',perf_counter()-t,flush=True)

if __name__=='__main__':
    assert sys.argv[1:] in ([],['--test'])
    if sys.argv[1:]:self_test()
    report(15,5);report(18,3)
