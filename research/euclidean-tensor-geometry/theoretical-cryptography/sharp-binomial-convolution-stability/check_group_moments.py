from fractions import Fraction as F
from math import comb
from random import Random

def mul(p,q):
    out=[0]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):
            out[i+j]+=x*y
    return out

def mod(p,q):
    if len(p)<len(q):
        return p+[0]*(len(q)-1-len(p))
    p=p[:]
    for i in range(len(p)-len(q),-1,-1):
        c=p[i+len(q)-1]
        for j,v in enumerate(q):
            p[i+j]-=c*v
    assert not any(p[len(q)-1:])
    return p[:len(q)-1]

def evaluate(p,x):
    ans=0
    for v in p[::-1]:
        ans=ans*x+v
    return ans

def monic_from_moments(M,n):
    E=[1]
    for j in range(1,n+1):
        E.append(sum((-1)**(i-1)*E[j-i]*M[i] for i in range(1,j+1))/j)
    return [(-1)**j*E[j] for j in range(n,-1,-1)]

def PolyPower(p,q,h):
    ans=[1]
    for _ in range(h):
        ans=mod(mul(ans,p),q)
    return ans

rng=Random(446)
inversions=lossless=polarizations=sharp=0
for n in range(1,9):
    for sample in range(12):
        R=[F(rng.randint(-8,8),rng.randint(1,9)) for j in range(n)]
        I=[F(rng.randint(1,15),rng.randint(1,9)) for j in range(n)]
        raw={(a,b):sum(x**a*y**b for x,y in zip(R,I))
                   for a in range(n+1) for b in range(n+1)}
        P=monic_from_moments([raw[0,b] for b in range(n+1)],n)
        acc=[1]
        for y in I:
            acc=mul(acc,[-y,1])
        assert P==acc
        inv=[-x/P[0] for x in P[1:]]
        for k in range(1,n+1):
            coeff=PolyPower(inv,P,k)
            assert len(coeff)<len(P)
            for a in range(k+1):
                assert sum(w*raw[a,j] for j,w in enumerate(coeff))==sum(x**a/y**k for x,y in zip(R,I))
                inversions+=1
        for h in range(1,n+1):
            A=[(R[j],I[j]) for j in range(n)]
            H=[comb(h,i)*sum(x**(h-i)*y**i for x,y in A) for i in range(h+1)]
            for t in range(-n,n+1):
                assert sum((x+t*y)**h for x,y in A)==evaluate(H,t)
                polarizations+=1
    # Certified real separate perturbation roots by sign brackets.
    roots=list(range(1,n+1))
    Q=[1]
    for root in roots:
        Q=mul(Q,[-root,1])
    ends=[(F(3*x-1,3),F(3*x+1,3)) for x in roots]
    c=min(abs(evaluate(Q,e)) for ends2 in ends for e in ends2)/2
    T=Q[:]; T[0]+=c
    for a,b in ends:
        assert evaluate(Q,a)*evaluate(Q,b)<0
        assert evaluate(T,a)*evaluate(T,b)<0
    # E_j(t) read off from Q or T; compute E_j(p0+delta*t) exactly.
    for d in [F(1,17*n),F(1,70*n),F(1,200*n)]:
        p0=F(1,3)
        def symmetric(Poly):
            e=[(-1)**i * Poly[n-i] for i in range(n+1)]
            return [sum(comb(n-i,j-i)*p0**(j-i)*d**i*e[i] for i in range(j+1)) for j in range(n+1)]
        e,f=symmetric(Q),symmetric(T)
        assert e[:n]==f[:n] and e[n]-f[n]==(-1)**(n+1)*c*d**n
        # P(Y) has coefficient vectors of elementary symmetric sums times (Y-1)^j.
        for j in range(n+1):
            coeff=sum((e[k]-f[k])*comb(k,j)*(-1)**(k-j) for k in range(j,n+1))
            assert coeff==(e[n]-f[n])*comb(n,j)*(-1)**(n-j)
            lossless+=1
        sharp+=1
print("physical moment inversions / polarization identities / signed observation coefficients / sharp families:",inversions,polarizations,lossless,sharp)
