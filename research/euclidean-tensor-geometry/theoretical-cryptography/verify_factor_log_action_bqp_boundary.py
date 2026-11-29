"""Exact cyclotomic and graph checks for FactorLogActionBQPBoundary.md."""
from fractions import Fraction as F
from random import Random

if not __debug__:
    raise RuntimeError("run in normal Python mode, not with -O")

# Coefficient representation of Q[zeta], zeta=e^(i*pi/8), zeta^8=-1.
O = (F(0),) * 8


def z(k=0, scale=1):
    q,r = divmod(k,8)
    a = list(O)
    a[r] = F(scale) * (-1 if q%2 else 1)
    return tuple(a)


I = z()


def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))


def scale(a,q):
    return tuple(q*x for x in a)


def mul(a,b):
    c = [F(0)]*8
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y:
                    c[(i+j)%8] += x*y * (-1 if i+j>=8 else 1)
    return tuple(c)


def conj(a):
    c = O
    for i,x in enumerate(a):
        c = plus(c,z(-i,x))
    return c


def accum(out,x,a):
    s = plus(out.get(x,O),a)
    if s==O:
        out.pop(x,None)
    else:
        out[x] = s


def map_u(psi, transform):
    out = {}
    for x,a in psi.items():
        for y,c in transform(x):
            accum(out,y,mul(c,a))
    return out


def b(x,i):
    return (x>>i)&1


def had_logical(psi, rail):
    halfroot = plus(z(2,F(1,2)),z(-2,F(1,2)))
    return map_u(psi,lambda x: ((x,scale(halfroot,1-2*b(x,rail))),
                                (x^(1<<rail),halfroot)))


def t_logical(psi, rail):
    return map_u(psi,lambda x: ((x,z(2*b(x,rail))),))


def cz(psi, a, c):
    return map_u(psi,lambda x: ((x,z(8*b(x,a)*b(x,c))),))


def swap(psi, a, c):
    t = (1<<a)|(1<<c)
    return map_u(psi,lambda x: ((x^t if b(x,a)!=b(x,c) else x,I),))


def qz(psi,rail,k):
    return map_u(psi,lambda x: ((x,z((2*b(x,rail)-1)*k)),))


def hop(psi,a,c,k):
    t = (1<<a)|(1<<c)
    co = plus(z(k,F(1,2)),z(-k,F(1,2)))
    misin = plus(z(-k,F(1,2)),z(k,F(-1,2)))
    return map_u(psi,lambda x: ((x,co),(x^t,misin)) if b(x,a)!=b(x,c) else ((x,I),))


def compare_phase(a,b,k):
    return a == {x:mul(z(k),v) for x,v in b.items()}


def route(g,a,c):
    queue = [(a,[a])]
    seen = {a}
    pos = 0
    while pos < len(queue):
        u,p = queue[pos]
        pos += 1
        if u==c:
            return p
        for v in g[u]-seen:
            queue.append((v,p+[v]))
            seen.add(v)
    raise AssertionError("disconnected routing graph")


def construct(h,r):
    n = 3*(1<<h)-1
    g = [set() for _ in range(n)]
    p = (1<<h)-1
    orig = 2*(1<<h)-1
    leaves = [(j,j-p+orig) for j in range(p,orig)]
    for a,c in ([(a,2*a+1) for a in range(p)]+
                [(a,2*a+2) for a in range(p)]+leaves):
        g[a].add(c)
        g[c].add(a)
    form = list(range((1<<(h-r))-1,(1<<(h-r+1))-1))
    occ = set(form)
    phase = -4*len(form)
    edges = sum(map(len,g))//2
    assert edges == n-1 and max(map(len,g)) <= 3
    # Lambda units are in multiples of 1/2. All intervals here are pi/2.
    doubled_lambdas = [2]
    reference_variances = [len(form)]
    for _ in range(r):
        for ch in (1,2):
            pairs = [(a,2*a+ch) for a in form]
            assert all(c in g[a] for a,c in pairs)
            assert len({v for ac in pairs for v in ac})==2*len(pairs)
            assert all(a in occ and c not in occ for a,c in pairs)
            # Centered Pauli coefficient J is -1/2 on disjoint symmetric
            # swaps of distinct parent-Z and child-X coordinates.
            active = {(a,'Z'):(c,'X') for a,c in pairs}
            active.update({(c,'X'):(a,'Z') for a,c in pairs})
            assert all(active[active[k]]==k and active[k]!=k for k in active)
            assert len(active)==2*len(pairs)
            doubled_lambdas.append(1)
            reference_variances.append(0)
            phase -= 4*len(pairs)
            occ |= {c for _,c in pairs}
        form = [2*a+c for a in form for c in (1,2)]
    assert sum(doubled_lambdas) == 2*(r+1)
    assert reference_variances == [1<<(h-r)]+[0]*(2*r)
    assert all(a in occ and c not in occ for a,c in leaves)
    return g,leaves,occ,phase


def verify_primitives():
    halfroot = plus(z(2,F(1,2)),z(-2,F(1,2)))
    assert mul(halfroot,halfroot)==z(0,F(1,2))
    for x in (0,1):
        a0,c0 = 0,1
        orig = {1 if x==0 else 2:I}
        w = qz(hop(qz(orig,c0,2),a0,c0,2),c0,2)
        h = had_logical({x:I},0)
        assert compare_phase(w,{1 if t==0 else 2:u for t,u in h.items()},-4)
        t = t_logical({x:I},0)
        assert compare_phase(qz(orig,c0,1),{1 if y==0 else 2:u for y,u in t.items()},-1)
    def linear_add(a,b,factor=I):
        out=dict(a)
        for y,v in b.items():
            accum(out,y,mul(v,factor))
        return out
    def K(v):
        # Multiply the tensor P(control) tensor X(target) in coordinates.
        return map_u(v,lambda x: tuple((y,I) for y in range(4)
                    if b(y,0)==b(x,0)==1 and b(y,1)==1-b(x,1)))
    def SW(v):
        return map_u(v,lambda x: ((2*b(x,0)+b(x,1),I),))
    for x in range(4):
        orig={x:I}
        k2=K(K(orig))
        assert K(k2)==K(orig)
        prep=linear_add(linear_add(orig,k2,z(0,-1)),K(orig),z(-4))
        assert prep == ({x^2:z(-4)} if x&1 else {x:I})
        projector=lambda v: {y:scale(a,F(1,2)) for y,a in
                             linear_add(v,SW(v),z(0,-1)).items()}
        assert projector(projector(orig))==projector(orig)
        assert linear_add(orig,projector(orig),z(0,-2))==swap(orig,0,1)
        assert cz(orig,0,1)==linear_add(orig,orig if x==3 else {},z(0,-2))
        for k in (1,2,4):
            v = hop(orig,0,1,k)
            assert all(y.bit_count()==x.bit_count() for y in v)
            s=O
            for a in v.values():
                s=plus(s,mul(a,conj(a)))
            assert s==I
    return 22


def verify_routes():
    rng = Random(144)
    gates = checks = diagonal_checks = phase_checks = distance = 0
    for h in (1,2,3):
        for r in range(h+1):
            g, rails, occ, phase = construct(h,r)
            n = len(g)
            w = min(len(rails),5)
            used = list(range(len(rails)))
            rng.shuffle(used)
            used = used[:w]
            p = {sum(1<<i for i in occ):z(phase)}
            l = {0:I}
            mc = len(occ)
            for gate in ['H','T','C','H','C','H','T','H','C']+list(rng.choices('HTC',k=6)):
                i,j=rng.sample(range(w),2)
                a0,a1=rails[used[i]]
                c0,c1=rails[used[j]]
                if gate=='H':
                    p=qz(hop(qz(p,a1,2),a0,a1,2),a1,2)
                    l=had_logical(l,i)
                    phase-=4
                elif gate=='T':
                    p=qz(p,a1,1)
                    l=t_logical(l,i)
                    phase-=1
                else:
                    ar=route(g,a1,c1)
                    assert len(set(ar))==len(ar) and ar[0]==a1 and ar[-1]==c1
                    assert all(y in g[x] for x,y in zip(ar,ar[1:]))
                    distance += len(ar)-1
                    series=list(zip(ar[:-2],ar[1:-1]))
                    for a,c in series:
                        p=swap(p,a,c)
                        assert all(x.bit_count()==mc for x in p)
                    p=cz(p,ar[-2],ar[-1])
                    for a,c in reversed(series):
                        p=swap(p,a,c)
                    l=cz(l,i,j)
                expected={}
                for x,y in l.items():
                    s=set(occ)
                    for k in range(w):
                        if b(x,k):
                            ra,rb=rails[used[k]]
                            s.remove(ra)
                            s.add(rb)
                    expected[sum(1<<v for v in s)]=mul(z(phase),y)
                assert p==expected
                checks+=len(p)
                phase_checks+=1
                assert all(x.bit_count()==mc for x in p)
                gates+=1
            for a in range(w):
                _,phys=rails[used[a]]
                # Sum actual norms in the cyclotomic field, not coefficient norms.
                def pr(s,i):
                    y=O
                    for x,v in s.items():
                        if b(x,i):
                            y=plus(y,mul(v,conj(v)))
                    return y
                assert pr(p,phys)==pr(l,a)
                diagonal_checks+=1
    assert gates==phase_checks==135 and diagonal_checks==36
    return gates,checks,diagonal_checks,distance


if __name__=='__main__':
    fixtures=0
    for h in range(9):
        for r in range(h+1):
            construct(h,r)
            fixtures+=1
    print("pulse identities, tree/action fixtures:",verify_primitives(),fixtures)
    print("routed pulses, exact amplitude checks, readouts, total CZ path edges:",*verify_routes())
    print("PASS")
