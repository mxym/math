"""Exact checks for diagonal phase plus adaptive Clifford transcript estimation."""
from collections import Counter
from fractions import Fraction as F
from random import Random

if not __debug__:
    raise RuntimeError("run without python -O")

Z = (0, 0)
O = (1, 0)
PHASE = (O, (0, 1), (-1, 0), (0, -1))
ID = (0, 0, 0)

def plus(a, b):
    return a[0] + b[0], a[1] + b[1]

def times(a, b):
    return a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0]

def gsum(xs):
    v = Z
    for x in xs:
        v = plus(v, x)
    return v

def prod(a, b):
    x, z, i = a
    y, w, j = b
    return x ^ y, z ^ w, (i+j+2*((z&y).bit_count())) % 4

def sym(a, b):
    return (((a[0]&b[1]) ^ (a[1]&b[0])).bit_count()) & 1

def dagger_conj(P, gate):
    x, z, a = P
    name, k, j = gate
    xb, zb = (x>>k)&1, (z>>k)&1
    if name == 'H':
        x ^= (xb^zb)<<k
        z ^= (xb^zb)<<k
        a += 2*xb*zb
    elif name == 'S':
        z ^= xb<<k
        a -= xb
    elif name == 'X':
        a += 2*zb
    else:
        assert name == 'CX'
        x ^= xb<<j
        z ^= ((z>>j)&1)<<k
    return x, z, a % 4

def hsign(p):
    x, z, a = p
    s = (a - (x&z).bit_count()) % 4
    assert s % 2 == 0
    return s//2

def dense_pauli(p, n):
    x, z, a = p
    d = 1<<n
    return tuple(tuple(PHASE[(a+2*(z&j).bit_count()) % 4] if i == j^x else Z
                       for j in range(d)) for i in range(d))

def dense_gate(g, n):
    name, k, j = g
    d = 1<<n
    out = [[Z for _ in range(d)] for _ in range(d)]
    for t in range(d):
        b = (t>>k)&1
        if name == 'H':
            for s in (0, 1):
                out[(t & ~(1<<k)) | (s<<k)][t] = ((-1)**(s*b), 0)
        elif name == 'S':
            out[t][t] = PHASE[b]
        elif name == 'X':
            out[t^(1<<k)][t] = O
        else:
            assert name == 'CX'
            out[t^(b<<j)][t] = O
    return tuple(tuple(row) for row in out)

def adj(M):
    return tuple(tuple((M[j][i][0],-M[j][i][1]) for j in range(len(M))) for i in range(len(M)))

def mm(A, B):
    d = len(A)
    return tuple(tuple(gsum(times(A[i][k], B[k][j]) for k in range(d)) for j in range(d))
                 for i in range(d))

def lincomb(weight_mats):
    d = len(weight_mats[0][1])
    return tuple(tuple(gsum((a*M[i][j][0], a*M[i][j][1]) for a,M in weight_mats)
                       for j in range(d)) for i in range(d))

def dense_effect(ops, n):
    ident = dense_pauli(ID,n)
    E, denom = ident, 1
    for what, op in reversed(ops):
        if what == 'U':
            U = dense_gate(op,n)
            E = mm(mm(adj(U), E), U)
            if op[0] == 'H':
                denom *= 2
        elif what == 'M':
            Q2 = lincomb([(1,ident),(1,dense_pauli(op,n))])
            E = mm(mm(Q2,E), Q2)
            denom *= 4
        else:
            assert what == 'N' and sum(w for w,_ in op) == 4
            wmat = []
            for w, p in op:
                P = dense_pauli(p,n)
                wmat.append((w,mm(mm(adj(P),E),P)))
            E = lincomb(wmat)
            denom *= 4
    return E, denom



from itertools import product

def scale(a,b):
    return a*b[0],a*b[1]

def conjugate(a):
    return a[0],-a[1]

def test_phase_table(r,n):
    f=[]
    for j in range(4+r.randrange(6)):
        terms=[r.randrange(1<<n) for _ in range(r.randrange(1,1+n*n))]
        f.append((r.randrange(4),terms))
    def out(x):
        return sum(a*(sum((x&t)==t for t in terms)%2) for a,terms in f)%4
    return [PHASE[out(x)] for x in range(1<<n)]

# For some cases use a genuinely nongrid phase with exact rational cis.
def diag_table(r,n,gr):
    d=test_phase_table(r,n)
    if not gr:
        s=(F(3,5),F(4,5))
        for i in range(len(d)):
            if i.bit_count()%2:
                d[i]=times(d[i],s)
    return d

def add_diag(D,E):
    return tuple(tuple(times(times(conjugate(D[i]),E[i][j]),D[j])
                       for j in range(len(D))) for i in range(len(D)))

def ht(A,B):
    return gsum(times(A[i][j],B[j][i]) for i in range(len(A)) for j in range(len(A)))

def obsterms(ops):
    m = sum(what=='M' for what,_ in ops)
    no = sum(what=='N' for what,_ in ops)
    den=(2**m)*(4**no)
    for u in range(1<<m):
        p,w,j=ID,F(1,den),0
        for what,t in reversed(ops):
            if what=='U':
                p=dagger_conj(p,t)
            elif what=='N':
                w *= sum(a*(-1)**sym(p,b) for a,b in t)
            else:
                assert what=='M'
                if sym(p,t):
                    break
                if (u>>j)&1:
                    p=prod(t,p)
                j+=1
        else:
            assert hsign(p) in (0,1)
            yield p,w

def rr(n,r):
    d=1<<n
    x,z=r.randrange(d),r.randrange(d)
    return x,z,((x&z).bit_count()+2*r.randrange(2))%4

def rand_ops(r,n):
    ops=[]
    for _ in range(5+r.randrange(4)):
        t=r.randrange(5)
        k=r.randrange(n)
        if t<2:
            name=r.choice(('X','H','S','CX') if n>1 else ('X','H','S'))
            j=(k+r.randrange(1,n))%n if n>1 else 0
            ops.append(('U',(name,k,j)))
        elif t<4:
            ops.append(('M',rr(n,r)))
        else:
            ops.append(('N',[(2,ID),(1,rr(n,r)),(1,rr(n,r))]))
    return ops

def randpi(n,r):
    gates=[]
    for _ in range(8):
        a=r.randrange(n)
        other=[j for j in range(n) if j!=a]
        m=r.sample(other,r.randrange(0,min(2,n-1)+1))
        gates.append((1<<a,sum(1<<j for j in m)))
    def val(x,seq):
        for target,ctrl in seq:
            if x&ctrl==ctrl:
                x ^= target
        return x
    p=[val(x,gates) for x in range(1<<n)]
    v=[val(x,gates[::-1]) for x in range(1<<n)]
    assert all(v[p[x]]==x for x in range(1<<n))
    return p,v

def affine(r,n):
    V={r.randrange(1<<n)}
    for _ in range(r.randrange(n+1)):
        y=r.randrange(1<<n)
        V|={x^y for x in V}
    return V

def flat(r,n,trial):
    d=1<<n
    V=affine(r,n)
    pi,inv=randpi(n,r)
    prep=test_phase_table(r,n)
    D=diag_table(r,n,trial%2==0)
    ops=rand_ops(r,n)
    amp=[prep[inv[y]] if inv[y] in V else Z for y in range(d)]
    density=tuple(tuple(scale(F(1,len(V)),times(a,conjugate(b))) for b in amp) for a in amp)
    E,den=dense_effect(ops,n)
    exact=scale(F(1,den),ht(density,add_diag(D,E)))
    got=[]
    for (a,b,e),w in obsterms(ops):
        for x in V:
            y=pi[x]
            y2=y^a
            x2=inv[y2]
            if x2 in V:
                phase=PHASE[(e+2*(y&b).bit_count())%4]
                phase=times(times(times(phase,prep[x]),conjugate(prep[x2])),
                            times(D[y],conjugate(D[y2])))
                got.append(scale(w/len(V),phase))
    assert gsum(got)==exact and exact[1]==0 and 0<=exact[0]<=1

def block_density_choices(r,n,det):
    d=1<<n
    amp=[(r.randrange(-3,4),r.randrange(-3,4)) for _ in range(d)] if not det else [O]+[Z]*(d-1)
    norm=sum(a*a+b*b for a,b in amp)
    if not norm:
        amp[0]=O
        norm=1
    rho=tuple(tuple(scale(F(1,norm),times(a,conjugate(b))) for b in amp) for a in amp)
    q={}
    for a in range(d):
        if a==0 and det:
            q[a]=[0]*8
        else:
            extra=[r.randrange(d) for _ in range(8-d)]
            q[a]=list(range(d))+extra
        T=Counter(q[a])
        assert all(T[x]>0 or rho[x][x^a]==Z for x in range(d))
    return rho,q

def compare_product(r,lengths,trial):
    n=sum(lengths)
    d=1<<n
    D=diag_table(r,n,trial%3==0)
    ops=rand_ops(r,n)
    parts=[block_density_choices(r,k,(trial+ind)%4==0) for ind,k in enumerate(lengths)]
    seg=[(sum(lengths[:i]),(1<<k)-1) for i,k in enumerate(lengths)]
    def get(y):
        return [(y>>s)&mask for s,mask in seg]
    def mix(x,y):
        total=O
        for (rho,q),i,j in zip(parts,get(x),get(y)):
            total=times(total,rho[i][j])
        return total
    density=tuple(tuple(mix(x,y) for y in range(d)) for x in range(d))
    E,den=dense_effect(ops,n)
    exact=scale(F(1,den),ht(density,add_diag(D,E)))
    check=[]
    for (a,b,e),w in obsterms(ops):
        local_a=get(a)
        lists=[q[j] for (rho,q),j in zip(parts,local_a)]
        counts=[Counter(L) for L in lists]
        base_denom=8**len(lists)
        for ys in product(*lists):
            y=sum(v<<s for v,(s,mask) in zip(ys,seg))
            phase=times(PHASE[(e+2*(y&b).bit_count())%4],times(D[y],conjugate(D[a^y])))
            ratio=O
            for (rho,q),a_j,x,cs in zip(parts,local_a,ys,counts):
                ratio=times(ratio,scale(F(8,cs[x]),rho[x][x^a_j]))
            check.append(scale(w/base_denom,times(phase,ratio)))
    assert gsum(check)==exact and exact[1]==0 and 0<=exact[0]<=1

def degree(tab,K):
    t=tab[:]
    assert len(t)==1<<K
    for j in range(K):
        for u in range(len(t)):
            if (u>>j)&1:
                t[u]^=t[u^(1<<j)]
    return max((i.bit_count() for i,z in enumerate(t) if z),default=0)

def test_carries(r):
    for trial in range(144):
        n=1+trial%8; d=1+trial%3; k=2+trial%3
        cand=[a for a in range(1<<n) if a.bit_count()<=d]
        ps=[]
        for _ in range(8+trial%12):
            ps.append((r.randrange(-20,21),r.choices(cand,k=4+trial%6)))
        for j in range(k):
            seq=[]
            for x in range(1<<n):
                v=sum(a*(sum((u&x)==u for u in f)%2) for a,f in ps)
                seq.append((v>>j)&1)
            assert degree(seq,n)<=min(n,d*(2**j))
    # Realizes the full degree bound from carries: four degree-one bits.
    assert degree([(x.bit_count()>>2)&1 for x in range(16)],4)==4
    p=(F(3,5),F(4,5))
    a=scale(F(1,2),plus(O,p))
    b=scale(F(1,2),plus(O,scale(-1,p)))
    assert plus(a,b)==O and plus(a,scale(-1,b))==p

r=Random(8372312)
for i in range(72):
    flat(r,1+i%4,i)
for i in range(42):
    compare_product(r,((1,),(2,),(1,1),(1,2))[i%4],i)
test_carries(r)
print("PASS 72 flat nonlinear images, 42 shift-dependent product-block comparisons, 144 carry cases")
