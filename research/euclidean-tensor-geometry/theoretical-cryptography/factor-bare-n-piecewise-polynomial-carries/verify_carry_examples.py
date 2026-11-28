"""Check fixed prime-digit product and exact carry certificates."""
from math import gcd, isqrt

def digits(n,b):
    a=[]
    while n:
        n,r=divmod(n,b)
        a.append(r)
    return a

def conv(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

cases=(
    (2,[6143,129023],[(0,9),(10,16),(17,21),(22,27),(28,29)],28),
    (2,[8191,131071],[(0,12),(13,17),(18,29)],28),
    (5,[2,2,3,5,7,11,11],None,None),
)
for b,ps,segments,expected in cases:
    n=1
    raw=[1]
    small=1
    for p in ps:
        assert prime(p)
        n*=p
        dp=digits(p,b)
        raw=conv(raw,dp)
        if p<b:
            small*=p
        else:
            assert gcd(*dp)==1 and len(dp)>1
    assert gcd(*raw)==small
    ds=digits(n,b)
    raw+= [0]*(len(ds)-len(raw))
    assert len(raw)==len(ds)
    k=[]; c=0
    for j,w in enumerate(raw):
        c,a=divmod(w+c,b)
        assert a==ds[j]
        k.append(c)
    assert k[-1]==0
    assert raw==[d+b*y-x for d,y,x in zip(ds,k,[0]+k)]
    if segments is not None:
        assert (ps[1]-ps[0])**2 > n and sum(t>0 for t in k)==expected
        assert k[0]==k[-1]==0 and all(k[1:-1])
        assert [i for lo,hi in segments for i in range(lo,hi+1)]==list(range(len(ds)))
        assert all(len({k[i+1]-k[i] for i in range(lo,hi)})<=1 for lo,hi in segments)
        print("PASS:",n,"uses",len(segments),"affine pieces and",expected,"consecutive nonzero carries")
    else:
        assert small==12
        print("PASS: mixed radix-edge case with exact scalar content",small)
