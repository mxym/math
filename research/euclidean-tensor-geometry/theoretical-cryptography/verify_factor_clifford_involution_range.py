"""Exact signed stabilizer spectra and coordinate-readout tests."""
from itertools import combinations, product
from collections import Counter
from random import Random

if not __debug__:
    raise RuntimeError("Use ordinary Python, not -O.")

pc=int.bit_count
R=Random(89017951)


def rank(v):
    p={}
    for x in v:
        while x:
            q=x.bit_length()
            if q not in p:
                p[q]=x
                break
            x^=p[q]
    return len(p)


def subspaces(n,k):
    for piv in combinations(range(n),k):
        a=[1<<i for i in piv]
        loc=[(r,1<<c) for r,p in enumerate(piv) for c in range(p+1,n) if c not in piv]
        for z in range(1<<len(loc)):
            v=a[:]
            d=z
            while d:
                b=d&-d
                r,c=loc[b.bit_length()-1]
                v[r]^=c
                d^=b
            yield v


def symp(a,b,n):
    m=(1<<n)-1
    return (pc((a&m)&(b>>n))+pc((b&m)&(a>>n)))&1


def pauli_product_sign(a,b,n):
    mask=(1<<n)-1
    c=a^b
    # Hermitian Pauli convention i^wt(x & z) X^x Z^z.
    e=pc(a&(a>>n)&mask)+pc(b&(b>>n)&mask)-pc(c&(c>>n)&mask)
    e+=2*pc((a>>n)&b&mask)
    assert e%2==0
    return (-1)**((e%4)//2)


def signed_group(v,t,n):
    G={0:1}
    for i,a in enumerate(v):
        sign=(-1)**((t>>i)&1)
        G.update({k^a:s*sign*pauli_product_sign(k,a,n) for k,s in G.items()})
    assert len(G)==1<<n
    return G


def forms(n):
    for a in range(min(2,n)+1):
        for t in range((n-a)//2+1):
            r=a+2*t
            for rem in range(3 if r<n else 1):
                B={0:1}
                for j in range(a):
                    B={w^u:s for w,s in B.items() for u in (1<<j,(1<<j)|(1<<(n+j)))}
                for j in range(a,a+2*t,2):
                    q,l=1<<(n+j),1<<(n+j+1)
                    B={w^u:s*(-1 if u==q^l else 1) for w,s in B.items()
                       for u in (0,q,l,q^l)}
                lab=(0,1<<r,1<<(r+n))[rem]
                B={w^lab:s for w,s in B.items()}
                def new(v,n=n,a=a,t=t):
                    x=v&((1<<a)-1)
                    for j in range(a,a+2*t,2):
                        x^= ((v>>j&1)<<(j+1)) ^ ((v>>(j+1)&1)<<j)
                    return v^(x<<n)
                out=set()
                if not r and not rem:
                    out={(1,0)}
                elif a or rem:
                    out={(0,-1)}|{(sign,e) for sign in (1,-1) for e in range(r%2,r+1,2)}
                else:
                    out={(0,-1),(1,r)}|{(sign,e) for sign in (1,-1) for e in range(0,r,2)}
                yield r,B,new,out,set()


def stabilizer_range():
    total=checked=0
    detail=[]
    for n in range(1,5):
        F=list(forms(n))
        visits=0
        for U in subspaces(2*n,n):
            if any(symp(x,y,n) for x,y in combinations(U,2)):
                continue
            E=[rank(U+[S(x) for x in U])-n for r,B,S,want,have in F]
            for j in range(1<<n):
                G=signed_group(U,j,n)
                for (r,B,S,want,have),pred in zip(F,E):
                    v=sum(c*G.get(k,0) for k,c in B.items())
                    if not v:
                        have.add((0,-1))
                    else:
                        m=abs(v)
                        assert m&(m-1)==0
                        exp=r-2*(m.bit_length()-1)
                        assert exp==pred and exp%2==r%2
                        have.add((1 if v>0 else -1,exp))
                    checked+=1
                visits+=1
        assert visits=={1:6,2:60,3:1080,4:36720}[n]
        assert all(want==have for _,_,_,want,have in F)
        detail.append((n,len(F),visits))
        total+=len(F)
    return total,checked,detail


def cf(t,z):
    return (pc(t)*(pc(t)-1)//2+3*pc(t&z)+z) % 8


def moving(n,k,perm,z,left):
    # Injection followed by a parameter-dependent graph on unused positions;
    # the intrinsic left inverse reads the fixed graph-input coordinates.
    # Opposite state uses a separate fixed coordinate projection.
    inv=lambda y: sum(((y>>perm[i])&1)<<i for i in range(k))
    lab=[]
    for t in range(1<<k):
        y=sum(((t>>i)&1)<<perm[i] for i in range(k))
        for w in range(k,n):
            b=((z>>(w%3))&1)^((pc(t&((3*w+1)^(z<<1)))&1))
            y^=b<<perm[w]
        lab.append(y)
        assert inv(y)==t
    return lab,inv


def phase_frequency_canonical(tab):
    return tuple(tab[j]-tab[j+4] for j in range(4))


def coordinate_readout():
    zero=unequal=0
    n=5
    v=list(range(n))
    for _ in range(64):
        k1,k2=R.randrange(n+1),R.randrange(n+1)
        q1,q2=R.sample(v,n),R.sample(v,n)
        shift=9 # one J on bit 0 and X on residual bit 3
        read=lambda y: (1-2*(y&1)+4*((y&6)==6)) % 8
        for z in range(4):
            A,ix=moving(n,k1,q1,z,True)
            B,iy=moving(n,k2,q2,z,False)
            val=[0]*8
            for u,y in enumerate(A):
                for w,x in enumerate(B):
                    if y==x^shift:
                        val[(read(x)+cf(w,z)-cf(u,z^1))%8]+=1
            if not sum(val):
                zero+=1
            if k1!=k2:
                unequal+=1
            calc=[0]*8
            for t,y in enumerate(A if k1<=k2 else B):
                x=y^shift
                if k1<=k2:
                    lu=t
                    ru=iy(x)
                    resid=x^B[ru]
                    src=x
                else:
                    lu=ix(x)
                    ru=t
                    resid=x^A[lu]
                    src=y
                ph=(read(src)+cf(ru,z)-cf(lu,z^1))%8
                for w in range(1<<n):
                    phase=(ph+4*(pc(w&resid)&1))%8
                    calc[phase]+=1
            assert phase_frequency_canonical(calc)==tuple((1<<n)*x for x in phase_frequency_canonical(val))
    assert zero and unequal
    return 256,zero,unequal


if __name__=="__main__":
    print(stabilizer_range(),coordinate_readout(),"exact signed Clifford range PASS")
