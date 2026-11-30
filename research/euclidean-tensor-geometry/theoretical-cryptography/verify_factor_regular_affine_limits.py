#!/usr/bin/env python3
"""Exact linear-regular stress ranks and a compiled IQP threshold readout."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb
from verify_factor_echo_quadratic_aggregation import exact_circuit
from verify_factor_regular_echo_stress import exact_radical, path_echo
from verify_factor_signed_multi_orbit import echelon, ev, indices, par, pow2

if not __debug__:
    raise RuntimeError("Run without -O.")

H16=[(0,10,9),(1,2,14),(2,8,0),(3,1,7),(4,12,3),(5,13,10),(6,5,4),
     (7,4,13),(8,6,11),(9,14,5),(10,11,1),(11,0,15),(12,9,8),(13,15,2),
     (14,7,12),(15,3,6)]

def fwt(v):
    a=v[:]
    k=1
    while k<len(a):
        for i in range(0,len(a),2*k):
            for j in range(i,i+k):
                u,w=a[j],a[j+k]
                a[j],a[j+k]=u+w,u-w
        k*=2
    return a

def opp(n,triples):
    q=Counter(tuple(sorted([a,b])) for p in triples for a,b in combinations(p,2))
    d=Counter(a for p in triples for a in p)
    assert set(d)==set(range(n))
    delta=max(d.values())
    private=[sum(q[tuple(sorted(set(p)-{a}))]==1 for p in triples if a in p)
             for a in range(n)]
    return q,d,delta,private

def leaf_lower(private,delta):
    # Necessary sum of n-c smallest private-pair counts <= 4*Delta^2*c.
    n=len(private)
    v=sorted(private)
    return next(c for c in range(n+1) if sum(v[:n-c])<=4*delta*delta*c)

def iqptest():
    n=16
    ts=[sum(1<<i for i in p) for p in H16]
    q,d,domain,ps=opp(n,H16)
    assert set(q.values())=={1} and set(d.values())=={3}
    assert leaf_lower(ps,domain)==2
    G=[0]*n
    T=[[0]*n for i in range(n)]
    for i,j,k in H16:
        tri=[i,j,k]
        for a in tri:
            e,f=[z for z in tri if z!=a]
            T[a][e]^=1<<f
            T[a][f]^=1<<e
            G[e]|=1<<f
            G[f]|=1<<e
    shifts=[0]*n
    W=fwt([1-2*ev(ts,x) for x in range(1<<n)])
    p=[a*a for a in W]
    cc=fwt(p)
    den=1<<(2*n)
    assert sum(p)==den
    old=0
    for j in range(1<<n):
        a=j^(j>>1)
        if a^old:
            t=(a^old).bit_length()-1
            shifts=[u^v for u,v in zip(shifts,T[t])]
        old=a
        size=sum(v.bit_count() for v in shifts)
        rk=len(echelon(shifts))
        assert size==6*a.bit_count()
        assert all(v.bit_count()<=6 for v in shifts)
        assert rk%2==0 and 6*rk>=a.bit_count()
        assert cc[a]==0 or abs(cc[a])*(1<<(rk//2))==den
        assert pow(abs(cc[a]),12)*(1<<a.bit_count())<=pow(den,12)
    S=[]
    forbidden=0
    for i in range(n):
        if forbidden>>i&1:
            continue
        S.append(i)
        forbidden|=(1<<i)|G[i]
        for j in indices(G[i]):
            forbidden|=G[j]
    assert S==[0,4]
    m=len(S)
    allS=sum(1<<i for i in S)
    C=[0]*(m+1)
    for a in range(1<<n):
        C[(allS&~a).bit_count()]+=p[a]
    assert all(Fraction(v,den)==comb(m,j)*Fraction(9,16)**j*Fraction(7,16)**(m-j)
               for j,v in enumerate(C))
    threshold=(17*m+31)//32
    assert threshold==2
    exact=Fraction(sum(C[threshold:]),den)
    assert exact==Fraction(81,256)
    # Compile the final two-bit all-zero predicate into one flag. CNOT-
    # Toffoli basis permutations do not change the saved IQP probabilities.
    # The actual gate list below also verifies the quantum bias independently.
    V=[('H',i) for i in range(n)]+[('T',*p) for p in H16]+[('H',i) for i in range(n)]
    for i in S:
        V += [('H',i),('P',i),('H',i)]
    V += [('H',n),('T',n,*S),('H',n)]
    physical=exact_circuit(n+1,V,n)
    assert physical==1-2*exact==Fraction(47,128)
    return S,exact,physical

def deep_leaf_bound():
    M=[[(8,0,5),(1,4,7),(6,2,3)],[(7,8,2),(4,6,5),(1,3,0)],
       [(0,2,4),(3,7,5),(8,1,6)]]
    n=9
    t=6
    U=[('H',i) for i in range(n)]
    for j in range(6):
        U += [('T',*i) for i in M[j%3]]
        if j<5:
            U += [('H',i) for i in range(n)]
    U += [('H',t)]
    N,H,f=path_echo(n,U+[('P',t)]+list(reversed(U)))
    a,fr,e,_=exact_radical(N,f)
    T=[tuple(indices(q)) for q in fr if q.bit_count()==3]
    _,_,domain,ps=opp(a,T)
    assert len(T)==24 and a==69 and domain==2 and sum(ps)==72
    c=leaf_lower(ps,domain)
    assert c==5
    return a,c

def main():
    S,m,b=iqptest()
    a,c=deep_leaf_bound()
    print("PASS all 65536 shifts; independent sites",S,"acceptance",m,
          "exact actual 17-wire flag bias",b,"; deep residual vars/lower leaf codim",a,c)
if __name__=="__main__":
    main()
