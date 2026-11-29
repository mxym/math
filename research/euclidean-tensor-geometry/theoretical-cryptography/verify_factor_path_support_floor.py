"""Exact path support, hard-core optimum and phase transfer verifications."""
from fractions import Fraction as F
from random import Random

if not __debug__:
    raise RuntimeError("normal Python3 required")

support_checks=0
min_checks=0
for n in range(4,15):
    full=(1<<n)-1
    m=n-2
    path=[((1<<(j-1)) if j else 0)|((1<<(j+1)) if j+1<n else 0)
          for j in range(n)]
    def z_to_x(z):
        return sum((((row&z).bit_count()&1)<<j) for j,row in enumerate(path))
    # Derive possible supports independently using matrix rows.
    ws={z for z in range(1,1<<n) if not z_to_x(z)&~z}
    js={j<<1 for j in range(1<<m) if not (j&(j<<1))}
    assert ws=={full^j for j in js}
    assert min(z.bit_count() for z in ws)==n//2+1
    support_checks+=1<<n
    weights=[(s,1<<(n-s.bit_count())) for s in ws]
    vals=[]
    for r in range(1,1<<n):
        t=sum(w for s,w in weights if not (s&r).bit_count()&1)
        if t: vals.append(t)
        min_checks+=1
    opt=F(1,12)*(1-F(1,1<<(2*(m//2))))
    assert F(min(vals),1<<n)==opt
    r=6 if n%2==0 else 4
    assert F(sum(w for s,w in weights if not (s&r).bit_count()&1),1<<n)==opt

sign_checks=0
for m in range(2,17):
    expected=max(F(2,3)+F((-1)**m,3*(1<<m)),
                 F(2,3)-F(5*(-1)**m,3*(1<<m)))
    cand=0
    for marked in range(1,1<<m):
        a,b=1,1-2 if marked&1 else 3
        for j in range(1,m):
            a,b=b,b+(-2 if marked>>j&1 else 2)*a
        cand=max(cand,abs(b))
        sign_checks+=1
    assert F(cand,1<<m)==expected

# Direct Gaussian-integer Hadamard-rotated amplitudes vs last-bit transfer.
def plus(a,b):
    return a[0]+b[0],a[1]+b[1]
def prod(a,b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]
def sign(a,k):
    return (-a[0],-a[1]) if k else a
rng=Random(9126)
transfers=0
for n in range(4,13):
    for _ in range(8):
        old=[(rng.randrange(1,5),rng.randrange(-3,4)) for _ in range(n)]
        # Each original unnormalised (a, i b) has H image
        # ((a+i b),(a-i b)), apart from its common sqrt2.
        y=rng.randrange(1<<n)
        weights=[((a,b),(a,-b)) for a,b in old]
        v=[(1,0),(0,0)]
        for j,w in enumerate(weights):
            v=[prod(plus(v[0],v[1]),w[0]),
               sign(prod(plus(v[0],sign(v[1],1)),w[1]),(y>>j)&1)]
        guess=plus(*v)
        got=(0,0)
        for u in range(1<<n):
            t=(1,0)
            for j in range(n):
                t=prod(t,weights[j][u>>j&1])
            got=plus(got,sign(t,((u&(u>>1)).bit_count()+
                                 (u&y).bit_count())&1))
        assert guess==got
        transfers+=1
print("support masks:",support_checks,"parity restrictions:",min_checks)
print("signed hard-core words:",sign_checks,"complex transfers:",transfers)
print("path support floor: exact checks pass")
