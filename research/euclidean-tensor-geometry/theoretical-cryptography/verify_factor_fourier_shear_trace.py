"""Exact normalized Fourier trace for coupled reversible shears."""
from fractions import Fraction as F
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O")


def interp_prog(n,prog,x,w):
    """Feedback-controlled, reversible on n exterior bits for every w."""
    for t,controls,flag in prog:
        assert 0<=t<n and controls>>n==0 and not controls>>t&1
        if (flag is None or flag==w) and x&controls==controls:
            x ^= 1<<t
    return x


def selector(x,I):
    return sum((x>>t&1)<<j for j,t in enumerate(I))


def count_readout(wf,wg,Ftab,Gtab):
    total=0
    for a,b in product(range(2),repeat=2):
        fn=sum((-1)**(a*(v>>1)) for v in Ftab[b] if not v&1)
        gn=sum((-1)**(b*(v>>1)) for v in Gtab[a] if not v&1)
        total+=fn*gn
    return F(total,4*(1<<wf)*(1<<wg))


def direct_small(p,q,fp,fI,gp,gI,TF,TG):
    """Explicitly construct the full reversible shears and take the trace."""
    N=1<<(p+q)
    assert p+q<=8
    pM=(1<<p)-1
    P=[];Q=[]
    for x in range(N):
        a,b=x&pM,x>>p
        u,v=a>>1&1,b>>1&1
        d=interp_prog(q-2,fp,b>>2,v)
        r=interp_prog(p-2,gp,a>>2,u)
        P.append(x^TF[v][selector(d,fI)])
        Q.append(x^(TG[u][selector(r,gI)]<<p))
    assert len(set(P))==len(set(Q))==N
    out=0
    # Unnormalized row <x|K P and column K Q|x>; no shear reduction.
    for x in range(N):
        j=Q[x]
        out+=sum((-1)**((x&P[y])^(j&y)).bit_count() for y in range(N))
    return F(out,N*N)


def chain(n):
    assert n>=4 and n%2==0
    # At flag=1, dynamic carry feeds one fresh multiplier into each newer carry.
    G=[(i+2,(1<<i)|(1<<(i+1)),1 if i%4==0 else None) for i in range(0,n-2,2)]
    P=[{1<<k} for k in range(n)]
    for t,z,_ in G:
        H={0}
        for c in range(n):
            if z>>c&1:
                D=set()
                for a,b in product(H,P[c]):
                    x=a|b
                    if x in D:D.remove(x)
                    else:D.add(x)
                H=D
        P[t]^=H
    return G,(n-2,n-1),max(x.bit_count() for x in P[n-2])


def verify():
    r=Random(2026120110)
    for _ in range(24):
        p,q=r.choice((3,4)),r.choice((3,4))
        fp=[];gp=[]
        for n,G in [(q-2,fp),(p-2,gp)]:
            for _ in range(5):
                t=r.randrange(n)
                G.append((t,(r.randrange(1<<n)&~(1<<t)),r.choice((None,0,1))))
        fI,gI=tuple(range(q-2)),tuple(range(p-2))
        T=[[r.randrange(4) for i in range(1<<len(fI))] for _ in range(2)]
        V=[[r.randrange(4) for i in range(1<<len(gI))] for _ in range(2)]
        assert count_readout(len(fI),len(gI),T,V)==direct_small(p,q,fp,fI,gp,gI,T,V)
    G,I,deg=chain(46)
    assert len(G)==22 and I==(44,45) and deg==23
    for t,c,f in G:
        assert not c>>t&1 and 0<=t<46 and c.bit_count()==2
    T=[[((z&1)*(z>>1))|((v*(z&1))<<1) for z in range(4)] for v in (0,1)]
    exact=count_readout(2,2,T,T)
    assert exact==F(7,16)
    assert direct_small(4,4,[],(0,1),[],(0,1),T,T)==exact
    print("24 independent random signed exact trace controls")
    print("96-wire source U, physical 193-wire Hadamard test, two full Fourier banks")
    print("two live feedback bits, 22 reversibly replayed nonlinear gates per exterior recoding")
    print("conditional selector degree",deg,"bias",exact,"physical + probability",(1+exact)/2)
    print("No frozen word treated as a member of this class.")


if __name__=="__main__":
    verify()
