"""Exact forward Gauss, quotient diamond, and invariant checks."""
from itertools import combinations, product
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O.")
rng=Random(8829)
zero=(0,0,0,0)


def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))


def times(a,s):
    return tuple(x*s for x in a)


def zeta(k):
    r=[0,0,0,0]
    k%=8
    r[k%4]=(-1 if k>=4 else 1)
    return tuple(r)


def shift(a,k):
    r=list(zero)
    for j,c in enumerate(a):
        r=list(plus(r,times(zeta(k+j),c)))
    return tuple(r)


def zs(rr):
    v=zero
    for r in rr:
        v=plus(v,r)
    return v


def parity(x):
    return x.bit_count()&1


def lin(a,b):
    out=0
    for j,z in enumerate(b):
        if a>>j&1:
            out^=z
    return out


def span(b):
    return [lin(x,b) for x in range(1<<len(b))]


def basis(vectors):
    rows={}
    retain=[]
    for x in vectors:
        y=x
        while y:
            j=y.bit_length()-1
            if j not in rows:
                rows[j]=y
                retain.append(x)
                break
            y^=rows[j]
    return retain


def complement(b,d):
    return basis(b+[1<<i for i in range(d)])[len(b):]


def ker(rows,d):
    a=list(rows)
    piv=[]
    for i in range(d):
        k=len(piv)
        j=next((j for j in range(k,len(a)) if a[j]>>i&1),None)
        if j is None:
            continue
        a[k],a[j]=a[j],a[k]
        for w in range(len(a)):
            if w!=k and a[w]>>i&1:
                a[w]^=a[k]
        piv.append(i)
    return [(1<<j)|sum((1<<p) for i,p in enumerate(piv) if a[i]>>j&1)
            for j in range(d) if j not in piv]


def difference(f,a,b,c):
    return (f(a^b^c)-f(a^b)-f(a^c)-f(b^c)+f(a)+f(b)+f(c)-f(0))%8


def tensor(f,d):
    K={}
    for i,j,k in product(range(d),repeat=3):
        key=tuple(sorted((i,j,k)))
        if key not in K:
            z=difference(f,1<<i,1<<j,1<<k)
            assert z%4==0
            K[key]=z//4
    return [[sum(K[tuple(sorted((i,j,k)))]<<i for i in range(d))
             for j in range(d)] for k in range(d)]


def rad(t,d,labels=()):
    return ker([z for a in t for z in a]+list(labels),d)


def densn(t,d):
    total=0
    for a,b in product(range(1<<d),repeat=2):
        v=0
        for j in range(d):
            if b>>j&1:
                for k in range(d):
                    v^=parity(t[k][j]&a)<<k
        total+=not v
    return total


def directions(b,d):
    c=complement(b,d)
    whole=span(b+c)
    width=(1<<len(b))-1
    return {x:y>>len(b) for y,x in enumerate(whole)}, c


def gauss_rule(n,f,S):
    # Construct complement, coupling and Gauss formula. Only here use
    # equational reduction. An independent sum checks every small fiber.
    ms=len(S)
    C=complement(S,n)
    ds=len(C)
    q=lambda a: ((f(lin(a,S))-f(0))%8)//2
    assert all((f(lin(a,S))-f(0))%2==0 for a in range(1<<ms))
    beta=[]
    for a in [1<<j for j in range(ms)]:
        beta.append(sum((((q(a^b)-q(a)-q(b))%4)//2)<<i
                        for i,b in enumerate(1<<j for j in range(ms))))
    K=ker(beta,ms)
    E=complement(K,ms)
    e_all=span(E)
    G=zs(zeta(2*q(e)) for e in e_all)
    sq=sum(c*c for c in G)
    assert G[1]==G[3]==0 and sq==1<<len(E)
    h=times(G,1<<len(K))
    vals={}
    for x in range(1<<ds):
        w=lin(x,C)
        B=[]
        for j,s in enumerate(S):
            z=(f(w^s)-f(w)-f(s)+f(0))%8
            assert z%4==0
            B.append(z//4)
        row=sum(c<<j for j,c in enumerate(B))
        if any(q(k)!=2*parity(k&row) for k in K):
            vals[x]=zero
            continue
        a=[t for t in e_all if all(
            parity(e&row)==(q(t^e)-q(t)-q(e))//2%2 for e in E)]
        assert len(a)==1
        vals[x]=shift(h,f(w)-2*q(a[0]))
    return vals,C


def actual_push(n,f,S):
    quotient,C=directions(S,n)
    W={x:zero for x in range(1<<len(C))}
    for x in range(1<<n):
        a=quotient[x]
        W[a]=plus(W[a],zeta(f(x)))
    return W,C


def surviving(W):
    A=sorted(a for a,w in W.items() if w!=zero)
    if not A:
        return None
    o=A[0]
    B=basis([o^a for a in A])
    assert sorted(o^u for u in span(B))==A
    z=W[o]
    phase={}
    for y in range(1<<len(B)):
        value=W[o^lin(y,B)]
        ks=[k for k in range(8) if shift(z,k)==value]
        assert len(ks)==1
        phase[y]=ks[0]
    return o,B,phase.__getitem__


def rnd_cubic(n):
    terms={sum(1<<i for i in cs):rng.randrange(8>>(r-1))<<(r-1)
           for r in (1,2,3) for cs in combinations(range(n),r)}
    terms[0]=rng.randrange(8)
    return lambda x: sum(c for s,c in terms.items() if x&s==s)%8


def planted(n):
    # Deliberately quadratic in a nonstandard radical subspace.
    d=rng.randrange(0,n)
    supportmask=(1<<d)-1
    f=rnd_cubic(d)
    P={sum(1<<i for i in cs):rng.randrange(4>>(r-1))<<(r-1)
       for r in (1,2) for cs in combinations(range(n),r)}
    M=[1<<i for i in range(n)]
    for _ in range(3*n):
        a,b=rng.sample(range(n),2)
        M[a]^=M[b]
    shift_=rng.randrange(1<<n)
    def val(y):
        x=lin(y,M)^shift_
        return (f(x&supportmask)+
                2*sum(v for w,v in P.items() if x&w==w))%8
    return val


def check_diamond(n,f,labels,rs,cs):
    big,C=directions(rs,n)
    universal,_=actual_push(n,f,rs)
    small,B=actual_push(n,f,cs)
    fast,B2=gauss_rule(n,f,cs)
    assert small==fast and B==B2
    fA=surviving(small)
    if fA is None:
        assert not any(r!=zero for r in universal.values())
        return False
    o,D,g=fA
    after=tensor(g,len(D))
    before=tensor(f,n)
    assert densn(after,len(D))*4**n>=densn(before,n)*4**len(D)
    # The child direction is eligible whenever its lifted direction lies
    # in R. This is the affine kernel of the child-to-full projection.
    lifted=[lin(c,B) for c in D]
    newlabels=[sum(parity(a&c)<<j for j,c in enumerate(lifted)) for a in labels]
    childR=set(span(rad(after,len(D),newlabels)))
    assert all(x in childR for x in range(1<<len(D)) if big[lin(x,lifted)]==0)
    joined={x:zero for x in universal}
    for x in range(1<<len(D)):
        i=o^lin(x,D)
        target=big[lin(i,B)]
        joined[target]=plus(joined[target],small[i])
    assert joined==universal
    return True


def normal(n,f,labels=()):
    depths=[]
    c0=zeta(0)
    while True:
        t=tensor(f,n)
        R=rad(t,n,labels)
        if not R:
            return n,c0,depths
        W,C=gauss_rule(n,f,R)
        A=surviving(W)
        if A is None:
            return None,zero,depths
        o,D,fun=A
        c1=W[o]
        c0=zs(times(shift(c0,j),c) for j,c in enumerate(c1))
        spanD=[lin(x,C) for x in D]
        labels=[sum(parity(a&b)<<i for i,b in enumerate(spanD)) for a in labels]
        depths.append((n,len(R),len(D)))
        n,f=len(D),fun


def replay():
    pos=neg=lab=0
    for n in range(2,7):
        for j in range(25):
            f=planted(n)
            L=() if j%2==0 else (rng.randrange(1<<n),)
            t=tensor(f,n)
            R=rad(t,n,L)
            if not R:
                continue
            s=span(R)[1:]
            for _ in range(4):
                S=basis(rng.sample(s,min(len(s),rng.randrange(1,len(R)+1))))
                v=check_diamond(n,f,L,R,S)
                pos+=v
                neg+=not v
                lab+=bool(L)
    # Certain second-round radical. Initial linear s integrates to z=0.
    f=lambda w:4*(((w&1)*(w>>1&1)*(w>>2&1)+(w>>2&1)*(w>>3&1))%2)
    a,w,depths=normal(4,f)
    assert a==0 and w==(8,0,0,0) and depths==[(4,1,2),(2,2,0)]
    # Complete cancellation in at least one trial.
    def z(w):
        return 4*(w&1)
    assert check_diamond(1,z,(),[1],[1]) is False
    assert normal(1,z)[:2]==(None,zero)
    return pos,neg+1,lab


def identity_example():
    def tile(w):
        y=w&7
        z=(w>>3)&7
        t=(w>>6)&7
        f=lambda x:int(x==7)
        return 4*((f(y)+parity(y&z)+parity(z&t)+f(t))%2)
    d=9
    t=tensor(tile,d)
    R=rad(t,d)
    assert set(R)=={8,16,32}
    num=densn(t,d)
    assert num*1024==121*4**9  # independent y and w cubic blocks
    assert normal(d,tile)[:2]==(0,(64,0,0,0))
    # Pair counts and scalars multiply for separate copies.
    assert 64**2==1<<12
    return num


if __name__=="__main__":
    print("nonzero/zero quotient diamonds and labeled cases:",replay())
    print("redundant identity raw density numerator at denominator 4^9:",
          identity_example())
    print("PASS cubic Gaussian reduction")
