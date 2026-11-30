#!/usr/bin/env python3
"""Check central-character width on exact Pauli circuits, using integer/rational arithmetic."""
from fractions import Fraction as F
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O.")

def ids(a):
    while a:
        b=a&-a
        yield b.bit_length()-1
        a^=b

def bdot(x,y):
    return (x&y).bit_count()&1

def span(rows):
    b={}
    for a in rows:
        while a:
            j=a.bit_length()-1
            if j not in b:
                b[j]=a
                break
            a^=b[j]
    return list(b.values())

def coord(rows,a):
    b={}
    for i,r in enumerate(rows):
        v=1<<i
        while r:
            j=r.bit_length()-1
            if j not in b:
                b[j]=(r,v)
                break
            t,u=b[j]
            r^=t
            v^=u
        assert r
    u=0
    while a:
        j=a.bit_length()-1
        if j not in b:
            return None
        b0,v=b[j]
        a^=b0
        u^=v
    return u

def solve(n,eqs):
    """Return origin and kernel basis, or None."""
    b={}
    for a,t in eqs:
        while a:
            j=a.bit_length()-1
            if j not in b:
                b[j]=(a,t)
                break
            v,s=b[j]
            a^=v
            t^=s
        if not a and t:
            return None
    z=0
    free=[1<<i for i in range(n) if i not in b]
    for i,(r,t) in sorted(b.items()):
        if bdot(r,z)!=t:
            z|=1<<i
        free=[u|((1<<i) if bdot(r,u) else 0) for u in free]
    return z,free

def xor_all(seq):
    s=0
    for x in seq:
        s^=x
    return s

def inter(a,b):
    a,b=span(a),span(b)
    if not a or not b:
        return []
    rr=[xor_all(1<<i for i,u in enumerate(a+b) if u>>j&1)
        for j in range(max(a+b).bit_length())]
    uu=solve(len(a)+len(b),((r,0) for r in rr))[1]
    z=[xor_all(a[i] for i in ids(u&((1<<len(a))-1))) for u in uu]
    assert len(z)==len(span(z))
    return z

# Pauli (x,z,h) denotes i**h X**x Z**z, with raw XZ order.
I=(0,0,0)
def mul(a,b):
    x,z,h=a
    y,w,j=b
    return x^y,z^w,(h+j+2*bdot(z,y))%4

def signed(a,b):
    x,z,h=a
    return x,z,(h+2*b)%4

def seqmul(seq):
    p=I
    for a in seq:
        p=mul(p,a)
    return p

def label(n,p):
    return p[0]|p[1]<<n

def hp(n,b):
    x,z=b&((1<<n)-1),b>>n
    return x,z,(x&z).bit_count()%4

def sp(n,a,b):
    m=(1<<n)-1
    return bdot(a&m,b>>n)^bdot(a>>n,b&m)

def symp(n,v):
    v=span(v)
    pairs=[]; R=[]
    while v:
        a=v.pop()
        if not any(sp(n,a,b) for b in v):
            R.append(a)
            continue
        j=next(j for j,b in enumerate(v) if sp(n,a,b))
        b=v.pop(j)
        pairs.append((a,b))
        v=[u^(a if sp(n,u,b) else 0)^(b if sp(n,u,a) else 0) for u in v]
    return pairs,R

def normalized(n,p):
    return label(n,p),(p[2]-hp(n,label(n,p))[2])%4

def add_item(d,v,w):
    if w:
        d[v]=d.get(v,0)+w
        if not d[v]:
            del d[v]

def active_gate(k,rho,paulis):
    # Gate expansion in the Hermitian Pauli basis. Track real coefficients.
    q={0:F(-2)}
    for p in paulis:
        t={}
        for a,z in q.items():
            add_item(t,a,z/2)
            b,h=normalized(k,mul(hp(k,a),p))
            assert h%2==0
            add_item(t,b,(z if h==2 else -z)/2)
        q=t
    if not paulis:
        q={0:F(-2)}
    add_item(q,0,F(1))
    out={}
    for b,r in rho.items():
        for a,s in q.items():
            u=mul(hp(k,a),hp(k,b))
            for c,t in q.items():
                j,h=normalized(k,mul(u,hp(k,c)))
                # The imaginary summands cancel in swapped (a,c) pairs.
                if h%2==0:
                    add_item(out,j,r*s*t*(1 if h==0 else -1))
    return out

def initial(k,paulis):
    d={0:F(1)}
    for p in paulis:
        t=dict(d)
        for a,z in d.items():
            j,h=normalized(k,mul(hp(k,a),p))
            assert h%2==0 and j not in t
            t[j]=z*(1 if h==0 else -1)
        d=t
    return d

def raw_decompose(n,S,gates,O):
    lbl=lambda p:label(n,p)
    V=span(lbl(p) for G in gates+[[O]] for p in G)
    pairs,R=symp(n,V)
    xrow=[a for a,_ in pairs]
    zrow=[b for _,b in pairs]
    rows=xrow+zrow+R
    k=len(pairs)
    c=len(R)
    allp=[hp(n,u) for u in rows]
    def split(p):
        u=coord(rows,lbl(p))
        assert u is not None
        v=seqmul(allp[i] for i in ids(u))
        assert lbl(p)==lbl(v)
        mm=(1<<k)-1
        return (u&mm,(u>>k)&mm,(p[2]-v[2])%4),u>>(2*k)
    Srow=list(map(lbl,S))
    def stabilizer(v):
        return seqmul(S[i] for i in ids(coord(Srow,v)))
    eqs=[]
    for v in inter(Srow,R):
        p,r=split(stabilizer(v))
        assert p[0]==p[1]==0 and p[2]%2==0
        eqs.append((r,p[2]//2))
    origin,ker=solve(c,eqs)
    def pull(p,r):
        return signed(p,bdot(r,origin)),sum((1<<j) for j,d in enumerate(ker) if bdot(r,d))
    activeS=[]; Si=[]
    for v in inter(Srow,V):
        p,r=split(stabilizer(v))
        l=label(k,p)
        if coord(activeS,l) is None:
            activeS.append(l)
            Si.append(pull(p,r))
    assert len(Si)<=k
    program=[Si]+[[pull(*split(p)) for p in G] for G in gates]+[[pull(*split(O))]]
    return k,c,len(ker),program

def centres(n,S,gates,O,width_only=False):
    k,c,f,program=raw_decompose(n,S,gates,O)
    forms=[span(x for _,x in L) for L in program]
    suffix=[[] for _ in range(len(program)+1)]
    for i in reversed(range(len(program))):
        suffix[i]=span(forms[i]+suffix[i+1])
    left=[]; W=[]
    peak=0
    d={0:{}}
    for j,L in enumerate(program):
        T=span(W+forms[j])
        left=span(left+forms[j])
        W1=inter(left,suffix[j+1])
        peak=max(peak,len(W1))
        w0=[coord(T,u) for u in W]
        w1=[coord(T,u) for u in W1]
        ll=[coord(T,u) for _,u in L]
        assert None not in w0+w1+ll
        if width_only:
            W=W1
            continue
        em={}
        scale=F(1,1<<(len(T)-len(W1)))
        for s in range(1<<len(T)):
            a0=sum(1<<i for i,v in enumerate(w0) if bdot(v,s))
            a1=sum(1<<i for i,v in enumerate(w1) if bdot(v,s))
            pp=[signed(p,bdot(v,s)) for (p,_),v in zip(L,ll)]
            if j==0:
                out=initial(k,pp)
            elif j==len(gates)+1:
                z,h=normalized(k,pp[0])
                assert h%2==0
                out={0:d[a0].get(z,0)*(1 if h==0 else -1)}
            else:
                out=active_gate(k,d[a0],pp)
            out1=em.setdefault(a1,{})
            for a,r in out.items():
                add_item(out1,a,scale*r)
        d=em
        W=W1
    return (k,c,f,peak) if width_only else (k,c,f,peak,d[0].get(0,0))

# Independent dense check with exact Gaussian integers. Common state norms cancel.
def plus(a,b):
    return a[0]+b[0],a[1]+b[1]
def minus(a,b):
    return a[0]-b[0],a[1]-b[1]
def rot(a,h):
    r,s=a
    return ((r,s),(-s,r),(-r,-s),(s,-r))[h%4]
def times(a,d):
    return a[0]*d,a[1]*d

def apply(p,v):
    x,z,h=p
    return [rot(v[u^x],h+2*bdot(z,u^x)) for u in range(len(v))]

def dense(n,v,G,O):
    for L in G:
        a=v
        for p in L:
            a=[minus(s,t) for s,t in zip(a,apply(p,a))]
        v=[minus(times(s,1<<len(L)),times(t,2)) for s,t in zip(v,a)]
    q=apply(O,v)
    D=sum(x*x+y*y for x,y in v)
    N=sum(x*u+y*w for (x,y),(u,w) in zip(v,q))
    assert not sum(x*w-y*u for (x,y),(u,w) in zip(v,q))
    return F(N,D)

def cliff(n,g,p):
    kind,i,*rest=g
    z0=[(0,1<<j,0) for j in range(n)]
    x0=[(1<<j,0,0) for j in range(n)]
    if kind=='H':
        x0[i],z0[i]=z0[i],x0[i]
    elif kind=='S':
        x0[i]=(1<<i,1<<i,1)
    elif kind=='C':
        j=rest[0]
        x0[i]=(1<<i|1<<j,0,0)
        z0[j]=(0,1<<i|1<<j,0)
    else:
        raise ValueError(g)
    return seqmul([(0,0,p[2])]+[x0[j] for j in ids(p[0])]+[z0[j] for j in ids(p[1])])

def conj(n,gs,p):
    for g in gs:
        p=cliff(n,g,p)
    return p

def dense_cliff(v,g):
    kind,i,*rest=g
    a=1<<i
    if kind=='H':
        return [minus(v[u^a],v[u]) if u&a else plus(v[u],v[u^a]) for u in range(len(v))]
    if kind=='C':
        return [v[u^((1<<rest[0]) if u&a else 0)] for u in range(len(v))]
    if kind=='S':
        return [rot(z,bool(u&a)) for u,z in enumerate(v)]
    raise ValueError(g)

def construct(n,U,t):
    # Factor U=C W and keep original all-zero input. All Clifford ops in C here are H.
    hs=[]
    G=[]
    for kind,*q in U:
        if kind=='H':
            hs.append(('H',*q))
        elif kind=='T':
            G.append([conj(n,reversed(hs),(0,1<<j,0)) for j in q])
        else:
            raise ValueError(kind)
    S=[(0,1<<j,0) for j in range(n)]
    return S,G,conj(n,reversed(hs),(0,1<<t,0))


def affxor(items):
    b,v=0,0
    for a,w in items:
        b^=a;v^=w
    return b,v

def afpoly(l):
    b,v=l
    return ({0} if b else set())|{1<<j for j in ids(v)}

def pmul(a,b):
    d=set()
    for u in a:
        for v in b:
            w=u|v
            if w in d:
                d.remove(w)
            else:
                d.add(w)
    return d

def gate_descr(k,L):
    rows=[]; eig=[]
    for p,r in L:
        b,h=normalized(k,p)
        assert h%2==0
        if coord(rows,b) is None:
            rows.append(b);eig.append((h//2,r))
    P=[hp(k,u) for u in rows]
    tests=[]
    for p,r in L:
        m=coord(rows,label(k,p))
        q=seqmul(P[i] for i in ids(m))
        h=(p[2]-q[2])%4
        assert h%2==0
        tau=affxor([(1^(m.bit_count()&1)^(h//2),r)]+[eig[i] for i in ids(m)])
        tests.append(tau)
    return P,eig,tests

def qmean(n,phi):
    assert all(i.bit_count()<=2 for i in phi)
    rs=[0]*n
    for t in phi:
        if t.bit_count()==2:
            u,v=ids(t)
            rs[u]^=1<<v
            rs[v]^=1<<u
    def pol(a,b):
        return sum(bdot(rs[i],b) for i in ids(a))&1
    def q(a):
        return sum(t!=0 and (t&a)==t for t in phi)&1
    W=[1<<i for i in range(n)]
    neg=0 in phi
    h=0
    while W:
        a=W.pop()
        j=next((i for i,b in enumerate(W) if pol(a,b)),None)
        if j is None:
            if q(a):
                return F(0)
        else:
            b=W.pop(j)
            neg^=q(a)&q(b)
            h+=1
            W=[u^(a if pol(u,b) else 0)^(b if pol(u,a) else 0) for u in W]
    return F((-1 if neg else 1),1<<h)

def direct_echo(n,S,G,O,descs_only=False):
    k,c,f,L=raw_decompose(n,S,G,O)
    desc=[gate_descr(k,H) for H in L[1:-1]]
    counts=[0]*4
    for P,e,ex in desc:
        if (1,0) in ex or not P: counts[0]+=1
        elif len(P)==1: counts[1]+=1
        elif len(P)==2 and not any(t!=(0,0) for t in ex): counts[2]+=1
        else: counts[3]+=1
    if descs_only:
        return (k,c,f,*counts)
    a,l=L[-1][0]
    z,h=normalized(k,a)
    assert h%2==0
    B=[(hp(k,z),afpoly((h//2,l)),F(1),0)]
    peak=1
    for H,(P,e,ex) in reversed(list(zip(L[1:-1],desc))):
        rank=len(P)
        if not rank or (1,0) in ex:
            continue
        Hphase=None
        if rank==1:
            phi={0}
            for t in ex:
                phi=pmul(phi,afpoly((1^t[0],t[1])))
        right=[]
        for R,Q,a,orig in B:
            rr=label(k,R)
            comm=[sp(k,label(k,p),rr) for p in P]
            if not any(comm):
                right.append((R,Q,a,orig))
            elif rank==1:
                right.append((R,Q^phi,a,orig))
            elif rank==2 and all(t==(0,0) for t in ex):
                x,y=comm
                Q1=Q^afpoly(affxor([(x*y,0)]+([e[0]] if y else [])+([e[1]] if x else [])))
                val=mul(mul(R,P[0] if y else I),P[1] if x else I)
                z,h=normalized(k,val)
                right.append((hp(k,z),Q1,a,(orig+h)%4))
            else:
                if Hphase is None:
                    Hphase=[]
                    d=len(H)
                    for u in range(1<<d):
                        v=seqmul(H[i][0] for i in ids(u))
                        l=xor_all(H[i][1] for i in ids(u))
                        coeff=F((-1 if u.bit_count()%2==0 else 1),1<<(d-1))+(1 if not u else 0)
                        if coeff:
                            Hphase.append((v,l,coeff))
                for v,l,r in Hphase:
                    for u,m,s in Hphase:
                        b,h=normalized(k,mul(mul(v,R),u))
                        right.append((hp(k,b),Q^afpoly((0,m^l)),a*r*s,(orig+h)%4))
        B=right
        peak=max(peak,len(B))
    srow=[label(k,p) for p,_ in L[0]]
    re=im=F(0)
    for R,Q,a,old in B:
        u=coord(srow,label(k,R))
        if u is None:
            continue
        p=seqmul(L[0][i][0] for i in ids(u))
        l=xor_all(L[0][i][1] for i in ids(u))
        exp=(old+R[2]-p[2])%4
        a*=qmean(f,Q^afpoly((0,l)))
        if exp%2==0:
            re+=a if not exp else -a
        else:
            im+=a if exp==1 else -a
    assert not im
    return (k,c,f,*counts,peak,re)

def more_tests():
    r=Random(18034)
    maxleaves=0
    allc=[0]*4
    for seed in range(48):
        n=5
        X=lambda j:(1<<j,0,0)
        Z=lambda j:(0,1<<j,0)
        # Force the intended active/radical split without using a normal form in the dense calculation.
        G=[[P] for i in range(3) for P in (X(i),Z(i))]+[[Z(i)] for i in (3,4)]
        C=[('H',3),('H',4)]
        for j in range(3):
            if r.randrange(2):
                C.append(('H',j))
            if r.randrange(2):
                C.append(('S',j))
        O=seqmul(r.choice([X(j),Z(j),mul((0,0,1),mul(X(j),Z(j)))]) for j in range(3))
        p,q=Z(0),X(1)
        a,b=Z(3),Z(4)
        # Rank-two always active, with genuinely varying eigenvalue signs.
        G += [[mul(p,a),mul(q,b),signed(seqmul([p,q,a,b]),1)], [X(0),a,b]]
        if seed%3!=0:
            G += [[X(1),Z(2),b]]
        if seed%3!=1:
            G += [[Z(0),Z(1),X(2)]]
        r.shuffle(G)
        S=[conj(n,C,Z(j)) for j in range(n)]
        v=[(1,0)]+[(0,0)]*((1<<n)-1)
        for gate in C:
            v=dense_cliff(v,gate)
        res=direct_echo(n,S,G,O)
        assert res[0:3]==(3,2,2),res
        ref=dense(n,v,G,O)
        assert res[-1]==ref,(seed,res,ref)
        maxleaves=max(maxleaves,res[-2])
        allc=[x+y for x,y in zip(allc,res[3:7])]
    assert all(allc),allc
    print('PASS Gauss/exception echo against 48 dense circuits, classes:',allc,'max leaves',maxleaves)

    m=8;k=m*m;c=2*m;n=k+c
    O=(0,(1<<k)-1,0)
    S=[(0,1<<j,0) for j in range(k)]+[(1<<j,0,0) for j in range(k,n)]
    Gx=[];Gz=[]
    for a in range(m):
        for b in range(m):
            j=a*m+b
            T=[(0,1<<(k+a),0),(0,1<<(k+m+b),0)]
            Gx.append([(1<<j,0,0)]+T)
            Gz.append([(0,1<<j,0)]+T)
    M=direct_echo(n,S,Gx+Gz,O)
    W=centres(n,S,Gx+Gz,O,True)
    assert M==(k,c,c,0,2*k,0,0,1,F(1,2))
    assert W==(k,c,c,c)
    print('PASS algebraic rank-one gate family:',W,M[-1])

def tests():
    r=Random(347)
    smaller=0;nontriv=0;fdrop=0
    for case in range(80):
        n=r.randrange(3,7)
        k0=r.randrange(1,min(n,3)+1)
        c0=n-k0
        def randcliff(m):
            out=[]
            for _ in range(m):
                a,b=r.sample(range(n),2)
                g=r.randrange(3)
                out.append(('C',a,b) if not g else ('H' if g==1 else 'S',a))
            return out
        gates=[]; C=randcliff(12)
        for nn in range(r.randrange(3,9)):
            kind=r.randrange(3)
            ai=r.randrange(k0)
            active=[(1<<ai,0,0),(0,1<<ai,0),(1<<ai,1<<ai,1)][kind]
            ps=[signed(active,r.randrange(2))]
            for a in r.sample(range(k0,n),min(c0,r.randrange(3))):
                ps.append((0,1<<a,r.randrange(2)*2))
            gates.append([conj(n,C,p) for p in ps])
        O=conj(n,C,(0,1,0))
        J=randcliff(4)+C
        v=[(1,0)]+[(0,0)]*((1<<n)-1)
        for g in J:
            v=dense_cliff(v,g)
        S=[conj(n,J,(0,1<<j,0)) for j in range(n)]
        st=centres(n,S,gates,O)
        val=dense(n,v,gates,O)
        assert val==st[-1],(case,n,k0,st,val)
        assert direct_echo(n,S,gates,O)[-1]==val
        assert st[0]<=k0
        smaller+=st[0]<n
        nontriv+=st[-1] not in (0,1,-1)
        fdrop+=st[1]>st[2]
    assert nontriv and fdrop
    print('PASS exact independent dense contractions: 80; fewer active:',smaller,
          'nontrivial observable:',nontriv,'centre support drops:',fdrop)

    c=80;n=c+1
    z=[sum(1<<j for j in range(i+1,n)) for i in range(c)]
    S=[(0,1,0)]+[(1<<j,0,0) for j in range(1,n)]
    G=[[(1,0,0),(0,z[j],0),(0,z[j+1],0)] for j in range(c-1)]
    for j in range(0,len(G),3):
        G[j][0]=(0,1,0)
    M=centres(n,S,G,(0,1,0))
    assert M[:4]==(1,80,80,1)
    assert direct_echo(n,S,G,(0,1,0))[-1]==M[-1]
    print('PASS 80 central bits, width 1:',M)

    C=[[(8,0,5),(1,4,7),(6,2,3)],[(7,8,2),(4,6,5),(1,3,0)],
       [(0,2,4),(3,7,5),(8,1,6)]]
    U=[('H',j) for j in range(9)]
    for i in range(6):
        U += [('T',*x) for x in C[i%3]]
        if i<5:
            U += [('H',k) for k in range(9)]
    U += [('H',6)]
    S,G,O=construct(9,U,6)
    M=centres(9,S,G,O,True)
    assert M==(9,0,0,0)
    R=direct_echo(9,S,G,O,True)
    assert R==(9,0,0,0,0,0,18),R
    val=dense(9,[(1,0)]+[(0,0)]*511,G,O)
    assert val==F(3309,8192)
    print('PASS genuine regular echo: exact F',val,'reduced-cost params',M)

if __name__=='__main__':
    tests()
    more_tests()
