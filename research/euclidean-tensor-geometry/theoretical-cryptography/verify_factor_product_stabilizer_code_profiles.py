"""Exact code-mass profile regressions, signed binary Pauli groups."""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from random import Random
from math import lcm

if not __debug__:
    raise RuntimeError("run without -O")

def p(n):
    return n.bit_count()&1
def split(u,n):
    return u&((1<<n)-1),u>>n
def is_commute(u,v,n):
    x,z=split(u,n); y,w=split(v,n)
    return not p((x&w)^(z&y))
def choose_basis(L):
    B=[]; seen={0}
    for u in L:
        if u not in seen:
            B.append(u)
            seen|={v^u for v in seen}
    return B

@lru_cache(None)
def spaces(n):
    N=1<<(2*n)
    comm=[sum(1<<v for v in range(N) if is_commute(u,v,n)) for u in range(N)]
    lev={(0,)}
    layers=[[(0,)]]
    for _ in range(n):
        nxt=set()
        for H in lev:
            allowed=(1<<N)-1
            for u in H: allowed&=comm[u] & ~(1<<u)
            while allowed:
                low=allowed&-allowed; allowed^=low
                v=low.bit_length()-1
                nxt.add(tuple(sorted(H+tuple(u^v for u in H))))
        lev=nxt
        layers.append(sorted(lev))
    return layers

def coeff_phase(u,n):
    x,z=split(u,n)
    return (x&z).bit_count()

def word(B,n):
    arr=[(0,0)]
    for g in B:
        x,z=split(g,n)
        arr+= [(u^g, (e+coeff_phase(g,n)+2*p(split(u,n)[1]&x))%4)
               for u,e in arr]
    out=[]
    for u,e in arr:
        a=(e-coeff_phase(u,n))%4
        assert a in (0,2)
        out.append((u,1-a))
    return out

@lru_cache(None)
def group_words(n):
    return [[(L,word(choose_basis(L),n)) for L in lay] for lay in spaces(n)]

def vals(E,mapping):
    out=[E[u]*s for u,s in mapping]
    h=1
    while h<len(out):
        for i in range(0,len(out),2*h):
            for j in range(i,i+h):
                a,b=out[j],out[j+h]
                out[j],out[j+h]=a+b,a-b
        h*=2
    return out

def prof(E,den,n,find_groups=False):
    ans=[]; optimizers=[]
    for r,arr in enumerate(group_words(n)):
        best=-1;q=[]
        for L,mapping in arr:
            ns=vals(E,mapping)
            m=max(ns)
            if m>best:
                best=m;q=[]
            if find_groups and m==best:
                q.append((L, mapping,tuple(j for j,w in enumerate(ns) if w==m)))
        ans.append(F(best,den*(1<<r)))
        optimizers.append(q)
    return ans,optimizers

def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a):return a[0],-a[1]
def phase(k):return ((1,0),(0,1),(-1,0),(0,-1))[k%4]
def expect_vec(V,n):
    Q=1<<n
    ans=[]
    for g in range(Q*Q):
        x,z=split(g,n)
        a=(0,0)
        for j,v in enumerate(V):
            u=mul(conj(V[j^x]),v)
            if p(j&z):u=-u[0],-u[1]
            a=add(a,u)
        a=mul(a,phase(coeff_phase(g,n)))
        assert a[1]==0
        ans.append(a[0])
    assert ans[0]>0
    return ans,ans[0]

def tensor(data):
    n=sum(k for _,_,k in data)
    den=1
    for E,d,k in data: den*=d
    nums=[]
    for u in range(1<<(2*n)):
        x,z=split(u,n)
        v=1; j=0
        for E,d,k in data:
            mask=(1<<k)-1
            v*=E[((x>>j)&mask)|(((z>>j)&mask)<<k)]
            j+=k
        nums.append(v)
    return nums,den,n

def one_site(x,y,z):
    v=(F(1),x,z,y)
    den=lcm(*(s.denominator for s in v))
    return [int(s*den) for s in v],den,1

def from_vec(V,n):
    E,den=expect_vec(V,n)
    return E,den,n

def generate(rng,n):
    V=[(rng.randrange(-4,5),rng.randrange(-4,5)) for _ in range(1<<n)]
    if not any(a or b for a,b in V):
        V[0]=(1,0)
    return from_vec(V,n)

def mix_prof(ds):
    f=[F(1)]
    for E,d,n in ds:
        g,_=prof(E,d,n)
        f=[max(f[i]*g[k-i] for i in range(len(f)) if 0<=k-i<len(g))
           for k in range(len(f)+len(g)-1)]
    return f

def one_site_check():
    cases=(
        ((0,0,-1),(F(1,3),0,F(1,7)),(0,0,0),(0,0,0)),
        ((F(1,7),0,F(1,4)),(F(1,13),F(-4,7),0),(F(1,5),0,0),(0,0,0)),
        ((0,-1,0),(1,0,0),(0,0,1),(0,0,0)),
        ((0,0,0),(0,0,0),(0,0,0),(0,0,0)),
        ((F(1,2),0,0),(0,F(1,2),0),(0,0,F(1,2)),(0,0,F(-1,2))),
    )
    eq=0
    for V in cases:
        data=[one_site(*u) for u in V]
        E,d,n=tensor(data)
        f,gs=prof(E,d,n,True)
        A=[max(map(abs,v)) for v in V]
        target=[F(1)]
        for a in sorted(A,reverse=True):target.append(target[-1]*(1+a)/2)
        assert f==target
        # In examples with unique intermediate site ordering, check all
        # maximizers' forced one-site generators by their exact signs.
        AA=A.count(1)
        for r,rows in enumerate(gs):
            fixed={i for i in range(n) if A[i]==1 and r>AA}
            inter=[i for i in range(n) if 0<A[i]<1]
            best=sorted(inter,key=lambda i:-A[i])[:max(0,r-AA)]
            if len({A[i] for i in inter})==len(inter):fixed|=set(best)
            for L,W,signs in rows:
                for i in fixed:
                    wh=[j for j,s in enumerate(V[i]) if abs(s)==A[i]]
                    assert len(wh)==1
                    j=wh[0];want=1 if V[i][j]>0 else -1
                    g=((1<<i) if j in (0,1) else 0)|((1<<(i+n)) if j in (1,2) else 0)
                    e,s=next((u,a) for u,(h,a) in enumerate(W) if h==g)
                    assert all(s*(1-2*p(c&e))==want for c in signs)
                    eq+=len(signs)
    return len(cases),eq

def three_bound(E,d):
    f,_=prof(E,d,3)
    a=F(max(map(abs,E[1:])),d)
    assert a>=F(1,3)
    assert f[2]>=(1+a+(1+a)**2/(1+5*a))/4>=F(1,2)
    assert f[3]*f[3]>=F(1,8)
    return f

def random_group(rng,n,r):
    S={0};B=[]
    for _ in range(r):
        while True:
            q=rng.randrange(1<<(2*n))
            if q not in S and all(is_commute(q,x,n) for x in B):
                break
        S|={x^q for x in S};B.append(q)
    return word(B,n)

def main():
    r=Random(11097)
    counts=tuple(map(len,spaces(4)))
    assert counts==(1,255,5355,11475,2295)
    A,eq=one_site_check()
    hog=from_vec([(-1,2)]+[(1,0)]*7,3)
    E,d,_=hog
    assert all(F(abs(b),d)==F(1,3) for b in E[1:])
    assert three_bound(E,d)[2]==F(1,2)
    for _ in range(52):
        E,d,_=generate(r,3)
        three_bound(E,d)
    full=0
    for lens in ((1,3),(2,2),(1,1,2)):
        for j in range(3):
            ds=[generate(r,m) if j or m!=3 else hog for m in lens]
            nums,d,n=tensor(ds)
            f,_=prof(nums,d,n)
            assert f==mix_prof(ds)
            full+=1
    larger=0
    for lens in ((2,3),(3,3),(1,2,3)):
        for j in range(4):
            ds=[generate(r,m) if j or m!=3 else hog for m in lens]
            nums,d,n=tensor(ds)
            f=mix_prof(ds)
            for k in range(n+1):
                for _ in range(22):
                    W=random_group(r,n,k)
                    assert F(max(vals(nums,W)),d*(1<<k))<=f[k]
                    larger+=1
    print("PASS",counts,"isotropic ranks;",A,"mixed profiles;",eq,
          "optimal code signs;",full,"exhaustive 4-qubit block profiles;",
          53,"pure three-qubit bounds;",larger,"larger code spaces")
if __name__=="__main__":
    main()
