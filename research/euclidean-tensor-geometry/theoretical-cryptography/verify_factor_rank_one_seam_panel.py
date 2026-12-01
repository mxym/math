"""Exact streamed rank-one seam factorization for the actual 18/10 word."""
from fractions import Fraction
from verify_factor_moving_sector_arena import pair_flags, source_stats, subs, N, H, A, L, pred
from verify_factor_terminal_permutation import direct_original, pi

def pack(x):
    return (x&7)|((x>>2)&~7)
def unpack(x):
    return (x&7)|((x&~7)<<2)
def sgn(x):
    return (-1)**(x.bit_count()&1)

def unit_controls():
    # Independently apply the complete guarded matrix to each entry.
    from random import Random
    rng=Random(2026120108)
    for j in range(48):
        d=1<<rng.randrange(1,5)
        l=rng.randrange(1,19)
        p=[rng.randrange(2) for _ in range(l)]
        e=[rng.choice([-1,1]) for _ in range(d)]
        V=[[rng.randrange(-10,11) for _ in range(l)] for _ in range(d)]
        panel=[sum(e[b]*V[b][i] for b in range(d))*p[i] for i in range(l)]
        ref=[[
            sum((d*(a==b)-2*p[i]*e[a]*e[b])*V[b][i] for b in range(d))
            for i in range(l)] for a in range(d)]
        new=[[d*V[b][i]-2*e[b]*panel[i] for i in range(l)] for b in range(d)]
        assert new==ref

def source(G):
    data={x:1 for x in subs((N-1)^H)}
    for u,c in G[:18]:
        if u.bit_count()==1:
            data={(x^u if x&c==c else x):v for x,v in data.items()}
        else:
            groups={}
            for x,v in data.items():
                key=x&~u
                groups.setdefault(key,{})[x&u]=v
            out={}
            for x,g in groups.items():
                a=sum(sgn(w)*v for w,v in g.items())
                for w in subs(u):
                    v=2*g.get(w,0)-(sgn(w)*a if x&c==c else 0)
                    if v:out[x|w]=v
            data=out
    assert len(data)==58654
    return data

def from_factors(G):
    D=source(G)
    mididx=list(range(18,21))+list(range(23,30))
    def apply(V,i,b):
        u,c=G[i]
        q=1<<(u.bit_count()-1)
        if q==2:V=[2*a for a in V]
        assert not u&A
        if ((b<<3)&c&A)!=(c&A):return V
        e=pack(u);f=pack(c&~A);w=(L-1)^(e|f)
        if q==1:
            for j in subs(w):
                v=j|f
                V[v],V[v|e]=V[v|e],V[v]
        else:
            for j in subs(w):
                v=j|f
                z=sum(sgn(a)*V[v|a] for a in subs(e))//2
                for a in subs(e):V[v|a]-=sgn(a)*z
        return V
    def middle(b):
        W=[0]*L
        for x,v in D.items():
            i=pred(x,21)
            if (i^b)&2:continue
            y=pack(x)
            if x&64:
                W[y]+=v
                W[y^pack(32)]+=sgn(i^b)*v
            elif i==b:W[y]+=2*v
        for i in mididx:W=apply(W,i,b)
        return W
    q=10+sum(G[i][0].bit_count()==2 for i in mididx)
    guard=pack(512)
    GG=[i for i in range(L) if i&guard]
    assert len(GG)==L//2
    P=[0]*(L//2)
    for b in range(4):
        W=middle(b);s=sgn(b)
        for k,j in enumerate(GG):P[k]+=s*W[j]
    d=0
    norm=0
    for b in range(4):
        W=[2*a for a in middle(b)]
        s=sgn(b)
        for k,j in enumerate(GG):W[j]-=s*P[k]
        for i in range(31,42):W=apply(W,i,b)
        norm+=sum(x*x for x in W)
        for i in range(L):
            x=unpack(i)|(b<<3)
            if not x&512:d+=W[i]*W[pack(pi(x))]
    q+=1+sum(G[i][0].bit_count()==2 for i in range(31,42))
    assert q==21 and norm==1<<(2*q+9)
    return Fraction(2*d,norm)

def verify():
    import sys
    assert __debug__
    unit_controls()
    M,G=pair_flags()
    source_stats(G)
    # Reordering these first-seam and coordinate relabel gates is physical
    # commutation of disjoint three-wire gates, not an approximation.
    for i in (18,19,20):
        assert all(not ((G[i][0]|G[i][1])&(G[j][0]|G[j][1])) for j in (21,22))
    assert G[30]==(24,512) and len(G)==42
    exact=from_factors(G)
    assert exact==Fraction(42647995605099,281474976710656)
    assert 8*L+8*(L//2)+4*L==1048576
    print("48 explicit-matrix seam tests; exact full factored integer bias",exact,
          "and one-MiB arena certificate",flush=True)
    if "--full-reference" in sys.argv:
        assert direct_original(18,10,M)==exact
        print("independent full original-frame integer Walsh matched",flush=True)
if __name__=="__main__":verify()
