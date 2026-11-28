"""Exact replay for the circuit/path/nonclassical-cubic/Gauss identities."""
from itertools import combinations, product
from random import Random
if not __debug__:
    raise RuntimeError("Run without -O.")
rng=Random(48031)
zero=(0,0,0,0)


def par(x):
    return x.bit_count() & 1


def evform(f,z):
    return par(f[0]&z)^f[1]


def sx(x,y):
    return x[0]^y[0],x[1]^y[1]


def masks(n,r):
    for c in combinations(range(n),r):
        yield sum(1<<i for i in c)


def submasks(z):
    s=z
    while True:
        yield s
        if s==0:
            return
        s=(s-1)&z


def interp(n,fun,m,r):
    return {w:sum((-1)**((w^s).bit_count())*fun(s)
                  for s in submasks(w))%m
            for j in range(r+1) for w in masks(n,j)}


def ep(p,z,m):
    return sum(c for w,c in p.items() if w&z==w)%m


def solve(n,raw):
    # An independent, bit-vector augmented RREF. Return affine parametrization.
    rows=[a|(b<<n) for a,b in raw]
    piv=[]
    for j in range(n):
        k=len(piv)
        w=next((i for i in range(k,len(rows)) if rows[i]>>j&1),None)
        if w is None:
            continue
        rows[k],rows[w]=rows[w],rows[k]
        q=rows[k]
        for t,r in enumerate(rows):
            if t!=k and r>>j&1:
                rows[t]^=q
        piv.append(j)
    if any(r==1<<n for r in rows):
        return None
    frees=[i for i in range(n) if i not in piv]
    orig=sum((rows[t]>>n&1)<<j for t,j in enumerate(piv))
    dirs=[(1<<i)|sum((rows[t]>>i&1)<<j
                     for t,j in enumerate(piv)) for i in frees]
    assert all(par(a&orig)==b and all(not par(a&v) for v in dirs) for a,b in raw)
    return orig,dirs


def aff(frame,z):
    a,bs=frame
    for i,b in enumerate(bs):
        if z>>i&1:
            a^=b
    return a


def plus(x,y):
    return tuple(a+b for a,b in zip(x,y))


def minus(x,y):
    return tuple(a-b for a,b in zip(x,y))


def times2(x):
    return tuple(2*t for t in x)


def ze(x,e):
    e%=8
    z=list(zero)
    for i,a in enumerate(x):
        j=(i+e)%8
        z[j%4]+=a if j<4 else -a
    return tuple(z)


def root(e):
    return ze((1,0,0,0),e)


def zprod(x,y):
    out=zero
    for i,a in enumerate(y):
        out=plus(out,tuple(a*b for b in ze(x,i)))
    return out


def zstar(x):
    out=zero
    for i,a in enumerate(x):
        out=plus(out,tuple(a*b for b in root(-i)))
    return out


def zsum(it):
    out=zero
    for x in it:
        out=plus(out,x)
    return out


def bornvec(n,initial,gates):
    """Exact state vector scaled by sqrt(2)^h, with no paths."""
    v=[zero]*(1<<n)
    v[initial]=root(0)
    h=0
    for gate,*idx in gates:
        one=1<<idx[0]
        if gate in ('x','cx'):
            for z in range(1<<n):
                if z&one or (gate=='cx' and not(z>>idx[1]&1)):
                    continue
                v[z],v[z|one]=v[z|one],v[z]
        elif gate=='h':
            h+=1
            for z in range(1<<n):
                if z&one:
                    continue
                a,b=v[z],v[z|one]
                v[z],v[z|one]=plus(a,b),minus(a,b)
        else:
            phase={'t':1,'i':-1,'s':2,'z':4,'cz':4,'ccz':4}[gate]
            w=sum(1<<i for i in idx)
            for z in range(1<<n):
                if z&w==w:
                    v[z]=ze(v[z],phase)
    return h,v


def paths(n,initial,gates):
    """Compute affine wire labels and a compact list of phase terms."""
    h=0
    wires=[(0,initial>>i&1) for i in range(n)]
    terms=[]
    for gate,*idx in gates:
        i=idx[0]
        if gate=='h':
            nxt=(1<<h,0)
            terms.append((4,[wires[i],nxt]))
            wires[i]=nxt
            h+=1
        elif gate=='x':
            wires[i]=sx(wires[i],(0,1))
        elif gate=='cx':
            wires[i]=sx(wires[i],wires[idx[1]])
        else:
            phase={'t':1,'i':-1,'s':2,'z':4,'cz':4,'ccz':4}[gate]
            terms.append((phase,[wires[j] for j in idx]))

    def phase(z):
        return sum(c for c,aa in terms if all(evform(a,z) for a in aa))%8

    return h,wires,phase


def pairfun(h,wires,f,event,extra=()):
    constraints=[(a^(a<<h),0) for a,b in wires]+list(extra)
    for row,y in event:
        w=(0,0)
        for i,a in enumerate(wires):
            if row>>i&1:
                w=sx(w,a)
        constraints.append((w[0],y^w[1]))
    B=solve(2*h,constraints)
    if B is None:
        return None
    def fun(z):
        w=aff(B,z)
        return (f(w&((1<<h)-1))-f(w>>h))%8
    return len(B[1]),fun


def dd(fun,dirs,at=0,mod=8):
    return sum((-1)**(len(dirs)-sum(bits))*
               fun(at^xor_mask(d for d,v in zip(dirs,bits) if v))
               for bits in product((0,1),repeat=len(dirs)))%mod


def xor_mask(masks_):
    out=0
    for w in masks_:
        out^=w
    return out


def tensor(d,fun):
    ts=[[[dd(fun,[1<<i,1<<j,1<<k]) for k in range(d)]
         for j in range(d)] for i in range(d)]
    assert all(v in (0,4) for a in ts for b in a for v in b)
    return [[[v//4 for v in b] for b in a] for a in ts]


def tens(t,a,b,c):
    return sum(t[i][j][k] for i in range(len(t)) if a>>i&1
               for j in range(len(t)) if b>>j&1
               for k in range(len(t)) if c>>k&1)%2


def is_cl(p):
    return all((not v) if w.bit_count()>2 else
               (not(v%4)) if w.bit_count()==2 else
               (not(v%2)) if w else True for w,v in p.items())


def qsum(n,q):
    """Eliminate first variable, with the odd/even identities mod 4."""
    mul=root(0)
    while n:
        a=q.get(1,0)
        L=0
        for j in range(1,n):
            z=q.get(1|1<<j,0)
            assert z%2==0
            L|=(z//2)<< (j-1)
        if a&1:
            mul=zprod(mul,plus(root(0),root(2*a)))
            q=interp(n-1,lambda x:ep(q,2*x,4)-a*par(x&L),4,2)
            n-=1
        else:
            B=solve(n-1,[(L,a//2)])
            if B is None:
                return zero
            mul=times2(mul)
            d=len(B[1])
            q=interp(d,lambda x:ep(q,2*aff(B,x),4),4,2)
            n=d
        assert all(not(v%2) for w,v in q.items() if w.bit_count()==2)
    return zprod(mul,root(2*q.get(0,0)))


def clsum(n,P):
    assert is_cl(P)
    q={w:c//2 for w,c in P.items() if w}
    return ze(qsum(n,q),P.get(0,0))


def sliced_exact(n,fun):
    P=interp(n,fun,8,3)
    assert all(ep(P,z,8)==fun(z) for z in range(1<<n))
    # For a tiny replay, use an explicit coordinate cut through each bad
    # monomial. The non-coordinate FPT search has its separate certificate.
    cuts=0
    for w,c in P.items():
        if w and not is_cl({w:c}) and not(w&cuts):
            cuts|=w&-w
    U=[1<<i for i in range(n) if not(cuts>>i&1)]
    d=len(U)
    out=zero
    for a in submasks(cuts):
        q=interp(d,lambda z:fun(aff((a,U),z)),8,3)
        out=plus(out,clsum(d,q))
    return out


def replay_polynomials():
    checks=0
    for n in range(1,7):
        for _ in range(10):
            P={s:rng.randrange(8//(1<<(r-1)))<<(r-1)
               for r in (1,2,3) for s in masks(n,r)}
            P[0]=rng.randrange(8)
            f=lambda z:ep(P,z,8)
            t=tensor(n,f)
            for j in range(20):
                dirs=[rng.randrange(1<<n) for _ in range(4)]
                at=rng.randrange(1<<n)
                assert dd(f,dirs,at)==0
                assert dd(f,dirs[:3],at)==4*tens(t,*dirs[:3])
                # Pick random affine substitutions, including dependencies.
                frame=(at,dirs[:min(4,n)])
                d=len(frame[1])
                g=lambda z:f(aff(frame,z))
                Q=interp(d,g,8,3)
                assert all(ep(Q,z,8)==g(z) for z in range(1<<d))
                assert is_cl(Q)==(not any(tens(t,a,b,c)
                    for a,b,c in product(frame[1],repeat=3)))
                checks+=1
    return checks


def replay_gauss():
    count=0
    for n in range(10):
        for j in range(18):
            P={s:2*rng.randrange(4) for s in masks(n,1)}
            P.update({s:4*rng.randrange(2) for s in masks(n,2)})
            P[0]=rng.randrange(8)
            assert clsum(n,P)==zsum(root(ep(P,z,8)) for z in range(1<<n))
            count+=1
    return count


def run_circuit(n,initial,gates,events):
    h,V=bornvec(n,initial,gates)
    hh,wires,f=paths(n,initial,gates)
    assert h==hh
    count=0
    for event in events:
        expect=zsum(zprod(z,zstar(z)) for i,z in enumerate(V)
                    if all(par(a&i)==b for a,b in event))
        paired=pairfun(h,wires,f,event)
        got=sliced_exact(*paired) if paired else zero
        assert got==expect
        count+=1
    return count


def replay_random():
    checks=0
    for i in range(40):
        n=rng.choice((2,3,4))
        initial=rng.randrange(1<<n)
        gates=[]
        h=0
        for j in range(12):
            d=rng.randrange(n)
            typ=rng.choice(('h','h','x','cx','cz','z','t','s','i','ccz'))
            if typ=='h':
                if h>=6:
                    continue
                h+=1
            if typ in ('cx','cz','ccz'):
                m=3 if typ=='ccz' else 2
                if n<m:
                    continue
                d=rng.sample(range(n),m)
                gates.append((typ,*d))
            else:
                gates.append((typ,d))
        events=[[],[(1,1)],[(1,1),(1,0)]]
        events.append([(rng.randrange(1<<n),rng.randrange(2)) for j in range(2)])
        checks+=run_circuit(n,initial,gates,events)
    return checks


def replay_boundaries():
    no_stab=0
    for m in range(1,4):
        n=2*m+1
        hgate=[('h',j) for j in range(n)]
        dgate=[('ccz',0,j,j+1) for j in range(1,n,2)]
        gates=hgate+dgate+hgate
        h,wires,f=paths(n,0,gates)
        h0,V=bornvec(n,0,gates)
        assert h==h0==2*n
        for event in ([],[(1,1)]):
            expect=zsum(zprod(a,zstar(a)) for i,a in enumerate(V)
                        if all(par(i&w)==c for w,c in event))
            out=zero
            for a,b in product((0,1),repeat=2):
                pair=pairfun(h,wires,f,event,[(1,a),(1<<h,b)])
                if pair is None:
                    continue
                d,g=pair
                P=interp(d,g,8,3)
                assert is_cl(P)
                out=plus(out,clsum(d,P))
            assert out==expect
        q=lambda z:sum((z>>j&1)*(z>>(j+1)&1) for j in range(1,n,2))%2
        s=lambda z:(z&1)*q(z)
        for a in range(1,1<<n):
            g=lambda z:s(z^a)^s(z)
            F=interp(n,g,2,2)
            assert any(v for w,v in F.items() if w.bit_count()==2)
            no_stab+=1

    for m in (1,2):
        n=3*m
        hg=[('h',j) for j in range(n)]
        dg=[('ccz',j,j+1,j+2) for j in range(0,n,3)]
        gates=hg+dg+hg+hg+dg+hg
        h,V=bornvec(n,0,gates)
        assert all(z==zero for z in V[1:])
        assert V[0]==(1<<(h//2),0,0,0)
        hh,wires,f=paths(n,0,gates)
        assert h==hh
        C=[(1<<j,0) for j in range(n,2*h)]
        pair=pairfun(h,wires,f,[(1<<j,0) for j in range(n)],C)
        assert pair[0]==n
        g=pair[1]
        t=tensor(n,g)
        ds=[[sum(t[i][j][k]<<k for k in range(n))
             for j in range(n)] for i in range(n)]
        zeros=0
        for x,y in product(range(1<<n),repeat=2):
            z=xor_mask(ds[i][j] for i in range(n) if x>>i&1
                       for j in range(n) if y>>j&1)
            zeros+=not z
        assert zeros==22**m
    return no_stab


if __name__=="__main__":
    print("weighted difference and affine checks:",replay_polynomials())
    print("exact Gauss elimination:",replay_gauss())
    print("path/state-vector Born event comparisons:",replay_random())
    print("controlled-state nontrivial shifts and two identity boundaries:",
          replay_boundaries())
    print("PASS exact nonclassical path Gowers acceptance")
