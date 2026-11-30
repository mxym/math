#!/usr/bin/env python3
"""Exact real-Pauli expansions and local moment/closure verification."""
from fractions import Fraction as F
from math import gcd
from random import Random
from verify_factor_central_pauli_readout import construct, dense, label, sp, span

if not __debug__:
    raise RuntimeError("Run without -O.")

def even(n,v):
    return (v&(v>>n)).bit_count()%2==0

def msign(n,a,b):
    return -1 if ((a>>n)&b&((1<<n)-1)).bit_count()%2 else 1

def add(n,aa,bb,sign=1):
    a,d=aa; b,e=bb
    g=gcd(d,e)
    out={u:z*(e//g) for u,z in a.items()}
    for v,c in b.items():
        out[v]=out.get(v,0)+sign*c*(d//g)
    return trim(out,d*e//g)

def trim(a,d):
    a={u:c for u,c in a.items() if c}
    g=gcd(d,*a.values())
    if g>1:
        return {u:c//g for u,c in a.items()},d//g
    return a,d

I=lambda:({0:1},1)
def mm(n,aa,bb):
    a,d=aa; b,e=bb
    out={}
    for v,c in a.items():
        for w,f in b.items():
            key=v^w
            out[key]=out.get(key,0)+c*f*msign(n,v,w)
    return trim(out,d*e)

def adj(n,aa):
    a,d=aa
    return {v:c if even(n,v) else -c for v,c in a.items()},d

def trace(aa):
    a,d=aa
    return F(a.get(0,0),d)

def scalar(a):
    return {0:a.numerator},a.denominator

def signedpauli(n,p):
    x,z,h=p
    assert h%2==0
    return ({label(n,p):1 if h==0 else -1},1)

def expand(n,Pauli):
    W=I()
    for p in Pauli:
        W=mm(n,W,add(n,I(),signedpauli(n,p),-1))
    H,d=W
    return add(n,I(),({v:2*c for v,c in H.items()},d*(1<<len(Pauli))),-1)

def cc(n,W,K):
    return mm(n,mm(n,adj(n,W),K),W)

def monomial(n,v,sgn=1):
    return ({v:sgn},1)

def is_cliff(n,A):
    p,d=A
    # A Clifford Choi vector in its Bell-coordinate stabilizer basis has
    # uniform absolute amplitude on its nonzero entries.
    if len(set(abs(x) for x in p.values()))!=1:
        return False
    if not len(p) or len(p)&(len(p)-1):
        return False
    for g in range(2*n):
        B=cc(n,adj(n,A),monomial(n,1<<g))
        b,e=B
        if len(b)!=1 or abs(next(iter(b.values())))!=e:
            return False
    return True

def span_dim(n,V):
    Va=span(V)
    rem=Va[:]
    r=0
    while rem:
        a=rem.pop()
        j=next((i for i,b in enumerate(rem) if sp(n,a,b)),None)
        if j is not None:
            b=rem.pop(j)
            rem=[u^(a if sp(n,b,u) else 0)^(b if sp(n,a,u) else 0) for u in rem]
            r+=1
    return len(Va),r

def power_moment(n,A,p):
    M=mm(n,adj(n,A),A)
    u=I()
    for _ in range(p):
        u=mm(n,u,M)
    return trace(u)


def matrix(n,A):
    D=1<<n
    a,d=A
    M=[[F(0) for _ in range(D)] for _ in range(D)]
    for p,t in a.items():
        x=p&(D-1);z=p>>n
        for i in range(D):
            M[i^x][i]+=F(-t if (z&i).bit_count()%2 else t,d)
    return M

def Mmul(A,B):
    return [[sum(x*y for x,y in zip(a,b)) for b in zip(*B)] for a in A]

def Md(A):
    return list(map(list,zip(*A)))

def test_moments():
    rng=Random(349)
    dims=set()
    other=0
    for seed in range(24):
        n=3
        X=lambda j:(1<<j,0,0)
        Z=lambda j:(0,1<<j,0)
        C=expand(n,[Z(0),X(1)])
        # CNOT's label map: X0 maps to X0 X1, Z1 to Z0 Z1.
        def shift(q):
            return q^((1<<1) if q&1 else 0)^((1<<n) if q&(1<<(n+1)) else 0)
        gates=[]
        for _ in range(seed%4+1):
            q=rng.choice([X,Z]);p=q
            gates.append([p(j) for j in rng.sample(range(n),rng.randrange(1,n+1))])
        V=span(label(n,p) for G in gates for p in G)
        R=span(V+[shift(v) for v in V])
        # Exact relative support under a non-Pauli C.
        W=I()
        for G in gates:
            W=mm(n,expand(n,G),W)
        T=mm(n,adj(n,C),cc(n,W,C))
        flags={0}
        for v in R:
            flags |= {v^u for u in flags}
        assert set(T[0])<=flags
        # Select a nontrivial commuting-on-the-complement Clifford candidate.
        L=monomial(n,R[-1]) if seed%2 and even(n,R[-1]) else I()
        other+=L!=I()
        U=mm(n,adj(n,L),T)
        a=trace(U)
        E=add(n,U,scalar(a),-1)
        P=Mmul(Md(matrix(n,E)),matrix(n,E))
        Qm=P
        dd,kk=span_dim(n,R)
        dims.add((dd,kk))
        assert power_moment(n,E,1)==1-a*a
        for p in range(1,4):
            tau=sum(Qm[i][i] for i in range(1<<n))/(1<<n)
            assert power_moment(n,E,p)==tau
            Qm=Mmul(Qm,P)
    assert other and len(dims)>=6
    # Exact sharp weight 2^-(k+c) with k=1, c=3.
    n=6
    Z=lambda j:(0,1<<j,0)
    R=[1]+[1<<(n+j) for j in range(4)]
    dim,k=span_dim(n,R)
    assert (dim,k)==(5,1)
    E=I()
    for j in range(4):
        E=mm(n,E,({0:1,label(n,Z(j)):1},2))
    assert power_moment(n,E,5)*2**(dim-k)==1
    print('PASS 24 local moments against dense rational trace powers, algebra dimensions',
          sorted(dims),'sharp central weight')

def exact_pauli_gate_fixtures():
    n=3
    X=expand(n,[(1<<i,0,0) for i in range(3)])
    Z=expand(n,[(0,1<<i,0) for i in range(3)])
    O=monomial(n,1)
    Q=O
    f=[]
    for W in (Z,X,X,Z):
        Q=cc(n,W,Q)
        f.append(is_cliff(n,Q))
    assert Q==O
    assert f==[True,False,True,True]
    print('PASS Clifford recovery at ordered cuts:',f)

    # Long word in a fixed six-dimensional Pauli algebra. Use exact
    # approximations to the two-reflection recurrence to select a test,
    # then prove each reported certificate with rational comparisons only.
    XY=mm(n,X,Z)
    W=I()
    C=monomial(n,1<<n)
    found=None
    for t in range(1,180):
        W=mm(n,XY,W)
        K=cc(n,W,C)
        T=mm(n,adj(n,C),K)
        a=trace(T)
        E=add(n,T,scalar(a),-1)
        h,e=E
        total=F(sum(abs(z) for z in h.values()),e)
        if not h or is_cliff(n,K):
            continue
        # p=6 and eight effective spectral slots.
        if 8*power_moment(n,E,6)<F(1,4)**12 and total>F(1,4):
            found=t,a,total
            break
    assert found is not None
    t,a,total=found
    # Direct independent exact bias using a Gaussian-integer dense circuit.
    G=[]
    for j in range(t):
        G += [[(0,1<<i,0) for i in range(n)],[(1<<i,0,0) for i in range(n)]]
    err=F(0); adc=None; xs=0
    for x in range(8):
        v=[(int(j==x),0) for j in range(8)]
        b=dense(n,v,G,(0,1,0))
        sign=-1 if x&1 else 1
        assert b==sum(F(z*(-1 if ((v0>>n)&x).bit_count()%2 else 1),K[1])
                     for v0,z in K[0].items() if not v0&7)
        if abs(b-sign*a)>err:
            err=abs(b-sign*a); adc=b; xs=x
    assert 0<err<F(1,4)
    assert t==39
    print('PASS non-Clifford long rank-six block: repetitions',t,
          'moment bound <1/4, Pauli l1 >1/4, worst computational input',xs,
          'bias',float(adc),'error',float(err),'certificate scalar',float(a))

def maxflat(n,H):
    ranked=sorted(map(abs,H[0].values()),reverse=True)
    ranks=[1<<j for j in range(2*n+1)]
    return max((F(sum(ranked[:a])**2,a*H[1]**2),a) for a in ranks)

def deep():
    n=9
    C=[[(8,0,5),(1,4,7),(6,2,3)],[(7,8,2),(4,6,5),(1,3,0)],
       [(0,2,4),(3,7,5),(8,1,6)]]
    U=[('H',i) for i in range(n)]
    for i in range(6):
        U += [('T',*w) for w in C[i%3]]
        if i<5:
            U += [('H',j) for j in range(n)]
    U += [('H',6)]
    S,G,O=construct(n,U,6)
    H=signedpauli(n,O)
    good=[0]; max_size=1; scores=[]
    for i,g in enumerate(reversed(G),1):
        H=cc(n,expand(n,g),H)
        if is_cliff(n,H):
            good.append(i)
        max_size=max(max_size,len(H[0]))
        scores.append(maxflat(n,H)[0])
    value=F(sum(z for v,z in H[0].items() if not v&((1<<n)-1)),H[1])
    assert value==F(3309,8192)
    assert value==dense(n,[(1,0)]+[(0,0)]*511,G,O)
    score,k=maxflat(n,H)
    print('PASS genuine deep echo',value,'exact Clifford cuts',good,'max Pauli support',max_size,
          'maximum flat Choi overlap squared',score,float(score),'channels',k)
    assert good==[0,1,2,3]
    assert max_size==121667
    assert score==F(313354767961,549755813888) and k==32768
    assert 1-score>F(13,20)**2
    assert max(scores[3:])==F(25,32)
    print('All remaining cuts: maximum flat-overlap squared at most 25/32')

if __name__=='__main__':
    test_moments()
    exact_pauli_gate_fixtures()
    deep()
