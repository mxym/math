"""Exact native-gate checks for the affine-flat reconstruction lemmas."""
from fractions import Fraction as F
from itertools import product

def toggle_many(controls,target,dirty):
    if len(controls)<=2:
        return [(controls,target)]
    j=(len(controls)+1)//2
    U,V=controls[:j],controls[j:]
    keep=dirty[0]
    left=toggle_many(U,keep,dirty[1:])
    right=toggle_many((keep,)+V,target,dirty[1:])
    return left+right+left+right

def perm(x,controls,target):
    return x^(1<<target) if all((x>>i)&1 for i in controls) else x

def monomial(a,controls,target):
    b=[0]*len(a)
    for x,v in enumerate(a):
        if v:
            b[perm(x,controls,target)]=v
    return b

def had(a,q):
    b=[0]*len(a)
    bit=1<<q
    for x,v in enumerate(a):
        if v:
            y=x&~bit
            b[y]+=v
            b[y|bit]+=(-v if x&bit else v)
    return b

def val(xa,nb,had_count):
    # Convert integer amplitude x / 2^(had_count/2) to flat-normalized
    # amplitude on a purported support of dimension nb.
    d=had_count-nb
    assert d>=0 and d%2==0
    return F(xa,1<<(d//2))

def trials(k):
    data=tuple(range(1,k+1))
    target=k+1
    n=k+2+k.bit_length()
    work=tuple(range(k+2,n))
    W=toggle_many((0,)+data,target,work)
    for x in range(1<<n):
        acc=x
        for cs,t in W:
            acc=perm(acc,cs,t)
        assert acc==perm(x,(0,)+data,target)
    start=[0]*(1<<n)
    start[1<<target]=1
    for q in range(n):
        start=had(start,q)
    for q in data:
        start=monomial(start,(),q)
    for cs,t in W:
        start=monomial(start,cs,t)
        assert all(abs(v)==1 for v in start)
    for q in data:
        start=monomial(start,(),q)
    data_mask=((1<<(k+1))-2)
    for x,v in enumerate(start):
        phase=((x>>target)&1)^((x&1) and (x&data_mask)==0)
        assert v==(-1 if phase else 1)
    inner=had(start,0)
    assert all((v!=0)==((x&1)==((x&data_mask)==0))
               for x,v in enumerate(inner))
    assert sum(v*v for x,v in enumerate(inner) if x&1)==(1<<(n+1-k))
    zeros=[x for x in range(1<<n) if not x&1]
    means={x:F(start[x]+start[x|1],2) for x in zeros}
    # Random signed-parent expectation at a merge uses the two old
    # normalized amplitudes with equal weights.
    assert all(means[x]==val(inner[x],n-1,n+1) for x in zeros)
    restored=had(inner,0)
    assert all(v==2*w for v,w in zip(restored,start))
    # At expansion only known q=0 parent is used; omitted amplitude
    # errors are quantitatively equal to old off-support probability.
    err=F(sum((means[x&~1]-val(v,n,n+2))**2
              for x,v in enumerate(restored)),1<<n)
    assert err==F(1,1<<k)
    # Deterministic origin-and-basis gives wrong slopes and constant,
    # while randomized shifted queries have error 2/2^k on every slope.
    def label(y):
        return int(y==0)
    assert label(0)==1 and all(label(1<<j)==0 for j in range(k))
    for j in range(k):
        assert sum(label(y)^label(y^(1<<j)) for y in range(1<<k))==2
    return len(W),1<<n

if __name__=="__main__":
    stats=[trials(k) for k in range(3,9)]
    print("Exact dirty-bit native permutation checks:",sum(n for _,n in stats))
    print("Rare affine-graph errors, random-slope correction and omitted-mass identity: 6 native families")
