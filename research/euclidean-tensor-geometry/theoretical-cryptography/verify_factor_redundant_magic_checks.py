#!/usr/bin/env python3
"""Exact checks of maximal magic moments after one unbiased Pauli check."""
from itertools import product
from random import Random


def mul(p,q):
    x,z,k=p
    y,w,l=q
    return x^y,z^w,(k+l+2*((z&y).bit_count()%2))%4


def comm(p,q):
    return ((p[0]&q[1])^(p[1]&q[0])).bit_count()%2


def single(n,p,sign_y,sign_z):
    x,z,k=p
    if x&~z: return (0,0)
    w=z.bit_count()
    t=(k-(x&z).bit_count())%4
    assert t%2==0
    s=-1 if (t//2+((x&sign_y)^(z&~x&sign_z)).bit_count())%2 else 1
    e=(n+1)//2-(w+1)//2
    a=s*(1<<e)
    return (0,a) if w%2 else (a,0)


def quotient(n,h,Y=0,Z=0):
    maxima=[]
    two=0
    excess=0
    short=0
    m=1<<n
    hi=1<<((n+1)//2)
    target=(0,hi//2)
    for x,z in product(range(m),repeat=2):
        if (x,z)==(0,0) or (x,z)>=(x^h[0],z^h[1]) or (x,z)==h[:2]:
            continue
        p=x,z,(x&z).bit_count()%4
        if comm(p,h): continue
        a=single(n,p,Y,Z)
        b=single(n,mul(p,h),Y,Z)
        c=a[0]+b[0],a[1]+b[1]
        if c in ((hi,0),(-hi,0)): excess+=1
        if c in (target,(0,-target[1])):
            maxima.append(p)
            if a!=(0,0) and b!=(0,0):
                two+=1
                assert (p[0]|p[1]).bit_count()==3
                ph=mul(p,h)
                assert (ph[0]|ph[1]).bit_count()==3
            else:
                minrep=p if a!=(0,0) else mul(p,h)
                assert (minrep[0]|minrep[1]).bit_count()==1
                short+=1
    return maxima,two,short,excess


def check(n,h,sy,sz):
    x,z,k=h
    X=(x&~z).bit_count()
    W=(x|z).bit_count()
    A,T,S,E=quotient(n,h,sy,sz)
    assert T==2*int(X==2 and W==4)+2*(n-W)*int(X==W==2)
    assert S==W-X+2*(n-W)
    assert E==int(X==W==2)
    assert len(A)==S+T
    if W==1:
        assert E==0 and len(A)==2*(n-1)
        assert all(sum(comm(p,q) for q in A)==1 for p in A)
    else:
        assert E or len(A)<2*(n-1)


def main():
    rng=Random(247)
    count=0
    for n in range(1,5):
        m=1<<n
        for x,z in product(range(m),repeat=2):
            if not x&~z: continue
            for s in (0,2):
                check(n,(x,z,((x&z).bit_count()+s)%4),rng.randrange(m),rng.randrange(m))
                count+=1
    wider=0
    for n in range(5,9):
        for x in range(1,n+1):
            for s in (0,2):
                # All positions are touched; Y/Z variations alter only the checks'
                # local naming and signs.
                mask=(1<<n)-1
                X=(1<<x)-1
                zz=mask^X
                ys=rng.randrange(mask+1)&zz
                check(n,(X|ys,zz,(ys.bit_count()+s)%4),rng.randrange(mask+1),rng.randrange(mask+1))
                wider+=1
    print(f"PASS {count} exact unbiased signed checks through four sites; "
          f"{wider} support patterns through eight sites")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("run in normal Python mode without -O")
    main()
