#!/usr/bin/env python3
"""Exact tableau envelopes and a signed stabilizer projection at a physical cut."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from random import Random
from verify_factor_central_pauli_readout import (
    bdot, conj, construct, coord, dense, dense_cliff, ids, inter, label,
    seqmul, solve, sp, span, xor_all)

if not __debug__:
    raise RuntimeError("Run without -O.")

def envelope_squared(n,S,T,V):
    """Square of max absolute matrix element over all unitary operators in A(V)."""
    V=span(V)
    def restricted(R):
        rr=[label(n,p) for p in R]
        equations=[sum(1<<j for j,q in enumerate(rr) if sp(n,p,q)) for p in V]
        ker=solve(len(rr),((a,0) for a in equations))[1]
        return rr,[xor_all(rr[j] for j in ids(u)) for u in ker]
    s,A=restricted(S)
    t,B=restricted(T)
    J=inter(A,B)
    for j in J:
        pp=seqmul(S[i] for i in ids(coord(s,j)))
        qq=seqmul(T[i] for i in ids(coord(t,j)))
        assert pp[:2]==qq[:2]
        if pp[2]!=qq[2]:
            assert (pp[2]-qq[2])%4==2
            return F(0)
    q=len(span(sum(1<<j for j,b in enumerate(B) if sp(n,a,b)) for a in A))
    m=len(A)+len(B)-q-2*len(J)
    assert m>=0
    return F(1,1<<m)

# Exact Gaussian integers independent of the rank formula.
def conjint(a):
    return a[0],-a[1]
def plus(a,b):
    return a[0]+b[0],a[1]+b[1]
def times(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def gsum(seq):
    a=(0,0)
    for z in seq:
        a=plus(a,z)
    return a

def mgram(M):
    return [[gsum(times(a,conjint(b)) for a,b in zip(row,t)) for t in M] for row in M]
def mm(A,B):
    return [[gsum(times(a,b) for a,b in zip(x,y)) for y in zip(*B)] for x in A]
def rank(M):
    # Exact rational real representation of a Gaussian-integer matrix, and divide rank by two.
    T=[[F(a) for a,b in row]+[F(-b) for a,b in row] for row in M]
    T += [[F(b) for a,b in row]+[F(a) for a,b in row] for row in M]
    r=0
    for col in range(len(T[0])):
        i=next((j for j in range(r,len(T)) if T[j][col]),None)
        if i is None:
            continue
        T[i],T[r]=T[r],T[i]
        for j in range(r+1,len(T)):
            ratio=T[j][col]/T[r][col]
            if ratio:
                T[j]=[a-ratio*b for a,b in zip(T[j],T[r])]
        r+=1
    assert r%2==0
    return r//2

def dense_capacity_squared(n,k,c,v,w):
    # Arbitrary unitary on the first k active qubits in each center sector;
    # the remaining qubits are inert. Generate partial cross matrices directly.
    d=1<<k
    b=1<<(n-k-c)
    scale_v=sum(z[0]*z[0]+z[1]*z[1] for z in v)
    scale_w=sum(z[0]*z[0]+z[1]*z[1] for z in w)
    positive=[]
    for z in range(1<<c):
        V=[[v[i|(z<<k)|(j<<(k+c))] for j in range(b)] for i in range(d)]
        W=[[w[i|(z<<k)|(j<<(k+c))] for j in range(b)] for i in range(d)]
        M=[[gsum(times(a,conjint(b0)) for a,b0 in zip(row,ww)) for ww in W] for row in V]
        H=mgram(M)
        trace=sum(H[j][j][0] for j in range(d))
        assert not any(H[j][j][1] for j in range(d))
        if trace:
            r=rank(H)
            assert r
            h2=mm(H,H)
            assert [[(a*r,b*r) for a,b in row] for row in h2] == [
                [(a*trace,b*trace) for a,b in row] for row in H]
            positive.append(r*trace)
    if not positive:
        return F(0)
    assert len(set(positive))==1
    return F(positive[0]*len(positive)**2,scale_v*scale_w)

def envelope_tests():
    R=Random(350)
    hist={}
    for run in range(144):
        n=R.randrange(2,6)
        k=R.randrange(n+1)
        c=R.randrange(n-k+1)
        def C(m):
            out=[]
            for _ in range(m):
                z,j=R.sample(range(n),2)
                g=R.randrange(3)
                out.append(('C',z,j) if g==2 else ('S' if g else 'H',z))
            return out
        A,B,Q=C(8),C(8),C(7)
        def prep(T):
            v=[(1,0)]+[(0,0)]*((1<<n)-1)
            for G in T:
                v=dense_cliff(v,G)
            return v
        S=[conj(n,A+Q,(0,1<<j,0)) for j in range(n)]
        T=[conj(n,B+Q,(0,1<<j,0)) for j in range(n)]
        V=[label(n,conj(n,Q,p)) for p in [(1<<j,0,0) for j in range(k)]+[(0,1<<j,0) for j in range(k+c)]]
        a=envelope_squared(n,S,T,V)
        b=dense_capacity_squared(n,k,c,prep(A),prep(B))
        assert a==b,(n,k,c,a,b)
        hist[a]=hist.get(a,0)+1
    assert all(a in hist for a in (F(0),F(1,2),F(1),F(1,4)))
    print('PASS 144 exact independently assembled block singular values:',[(str(s),hist[s]) for s in sorted(hist)])


def rot(z,k):
    a,b=z
    return [(a,b),(-b,a),(-a,-b),(b,-a)][k%4]

def bases_1q():
    # Representatives under H and S, canonicalized by the exact signed X/Z images.
    I=[[((1,0) if x==y else (0,0)) for y in range(2)] for x in range(2)]
    H=[[(1,0),(1,0)],[(1,0),(-1,0)]]
    S=[[(1,0),(0,0)],[(0,0),(0,1)]]
    X=[[(0,0),(1,0)],[(1,0),(0,0)]]
    Z=[[(1,0),(0,0)],[(0,0),(-1,0)]]
    out=[]
    queue=[I]
    seen=set()
    while queue:
        U=queue.pop(0)
        d=sum(a*a+b*b for a,b in U[0])
        Ua=[[conjint(s) for s in row] for row in zip(*U)]
        key=tuple((F(a,d),F(b,d)) for Q in (X,Z) for row in mm(mm(U,Q),Ua) for a,b in row)
        if key in seen:
            continue
        seen.add(key)
        out.append((U,d))
        queue += [mm(H,U),mm(S,U)]
    assert len(out)==24
    return out

def explicit_cliff_witness(n,k,c,v,w,goal):
    assert k<=1 and c<=2
    a=1<<k;b=1<<(n-k-c);d=1<<c
    scale=sum(p*p+q*q for p,q in v)*sum(p*p+q*q for p,q in w)
    for U,ss in (bases_1q() if k else [([[(1,0)]],1)]):
        S=[[[v[(z<<k)|(u<<(k+c))|i] for u in range(b)] for i in range(a)] for z in range(d)]
        T=[[[w[(z<<k)|(u<<(k+c))|i] for u in range(b)] for i in range(a)] for z in range(d)]
        r={}
        for z in range(d):
            M=mm(U,S[z])
            for x in range(a):
                for w0 in range(a):
                    r[z,x,w0]=gsum(times(conjint(T[z][i][u]),rot(M[i^x][u],2*bdot(i^x,w0)))
                                              for i in range(a) for u in range(b))
        # U_z = i^{ell(z)+2q(z)} X^{linear(z)} Z^{linear(z)} U.
        for x,w0 in product(range(d) if k else (0,),repeat=2):
            for l in product(range(4),repeat=c):
                for q in (0,1) if c==2 else (0,):
                    v0=gsum(rot(r[z,bdot(x,z),bdot(w0,z)],
                                sum(l[j] for j in ids(z))+2*q*int(z==3))
                            for z in range(d))
                    v2=F(v0[0]**2+v0[1]**2,scale*ss)
                    assert v2<=goal
                    if v2==goal:
                        return True
    return False

def constructible_tests():
    R=Random(35093)
    cases=[]
    for count in range(16):
        n=4;c=count%3;k=count%2
        def C(m):
            out=[]
            for _ in range(m):
                z,j=R.sample(range(n),2)
                g=R.randrange(3)
                out.append(('C',z,j) if g==2 else ('S' if g else 'H',z))
            return out
        cases.append((n,k,c,C(9),C(9)))
    # Entangling controls and quadratic centre phase respectively.
    cases += [(2,1,1,[('H',1)],[('H',1),('C',1,0)]),
              (2,0,2,[('H',0),('H',1)],[('H',0),('C',0,1),('H',1)])]
    pos=0
    for n,k,c,S,T in cases:
        v=[(1,0)]+[(0,0)]*((1<<n)-1)
        w=v
        for g in S:
            v=dense_cliff(v,g)
        for g in T:
            w=dense_cliff(w,g)
        goal=dense_capacity_squared(n,k,c,v,w)
        assert explicit_cliff_witness(n,k,c,v,w,goal)
        pos+=bool(goal)
    assert pos>=12
    print('PASS explicit small global Clifford optimizers:',len(cases),'positive',pos)
 
def papply(p,v):
    a,b,h=p
    assert h%2==0
    return tuple((1-2*(bdot(b,x^a)^(h//2)))*v[x^a] for x in range(len(v)))

def project_raw(G,v):
    a=v
    for p in G:
        a=tuple(x-y for x,y in zip(a,papply(p,a)))
    return a

def reflect(n,G,v):
    A,d=v
    p=project_raw(G,A)
    D=1<<len(G)
    out=tuple(D*a-2*b for a,b in zip(A,p))
    g=gcd(d*D,*out)
    return tuple(a//g for a in out),d*D//g

def css_dict_step(G,D):
    P={}
    for a,w in D.items():
        P[a]=P.get(a,0)+w
        raw=project_raw(G,a)
        x=next((s for s in raw if s),0)
        if not x:
            continue
        assert all(z in (0,x,-x) for z in raw)
        a=tuple(z//x for z in raw)
        P[a]=P.get(a,0)-w*F(2*x,1<<len(G))
    return {a:x for a,x in P.items() if x}

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def rational_solve(G,rhs):
    A=[list(map(F,row))+[F(rhs[i])] for i,row in enumerate(G)]
    n=len(A)
    for i in range(n):
        assert A[i][i]>0
        A[i]=[x/A[i][i] for x in A[i]]
        for j in range(i+1,n):
            q=A[j][i]
            if q:
                A[j]=[a-q*b for a,b in zip(A[j],A[i])]
    u=[F(0)]*n
    for i in reversed(range(n)):
        u[i]=A[i][-1]-dot(A[i][i+1:n],u[i+1:])
    assert [dot(row,u) for row in G]==list(rhs)
    return u

S48=[0,1,2,4,95,8,12,9,10,11,14,13,19,15,17,16,33,29,30,31,44,67,45,20,
     21,40,74,97,23,37,69,98,91,38,36,39,24,26,47,25,43,22,58,73,59,51,65,61]

def genuine():
    n=9; N=1<<n
    M=[[(8,0,5),(1,4,7),(6,2,3)],[(7,8,2),(4,6,5),(1,3,0)],
       [(0,2,4),(3,7,5),(8,1,6)]]
    U=[('H',i) for i in range(n)]
    for i in range(6):
        U += [('T',*w) for w in M[i%3]]
        if i<5: U += [('H',j) for j in range(n)]
    U += [('H',6)]
    S,G,O=construct(n,U,6)
    D={(1,)+(0,)*(N-1):F(1)}
    for H in G[:9]:
        D=css_dict_step(H,D)
    keys=list(D)
    assert len(keys)==99
    P=lcm(*(x.denominator for x in D.values()))
    w=[sum(int(c*P)*a[i] for a,c in D.items()) for i in range(N)]
    assert dot(w,w)==P*P
    true=dense(n,[(1,0)]+[(0,0)]*(N-1),G,O)
    assert true==F(3309,8192)
    for count in (28,48):
        atoms=[keys[i] for i in S48[:count]]
        g=[[dot(x,y) for y in atoms] for x in atoms]
        u=rational_solve(g,[F(dot(a,w),P) for a in atoms])
        D1=lcm(*(v.denominator for v in u))
        v=tuple(sum(int(c*D1)*a[i] for a,c in zip(atoms,u)) for i in range(N))
        R=lcm(P,D1)
        err=tuple((R//P)*a-(R//D1)*b for a,b in zip(w,v))
        assert all(dot(a,err)==0 for a in atoms)
        energy=F(dot(err,err),R*R)
        assert energy+F(dot(v,v),D1*D1)==1
        q,vden=v,D1
        for H in G[9:]:
            q,vden=reflect(n,H,(q,vden))
        q=papply(O,q)
        for H in reversed(G[9:]):
            q,vden=reflect(n,H,(q,vden))
        # Only the retained ket was propagated across the suffix and back.
        base=F(dot(v,q),D1*vden)
        cross=F(2*dot(err,q),R*vden)
        lo,hi=base+cross-energy,base+cross+energy
        assert lo<=true<=hi
        if count==28:
            assert lo>F(6802,100000) and hi<F(63353,100000)
        else:
            assert lo>F(34882,100000)>F(1,3)
            assert hi<F(46699,100000)
            assert energy<F(591,10000)
        print('PASS regular cut rank',count,'physical beta in',float(lo),float(hi),
              'exact energy',float(energy),'base',float(base),'signed cross',float(cross))

if __name__=='__main__':
    envelope_tests()
    constructible_tests()
    genuine()
