#!/usr/bin/env python3
from functools import lru_cache
from fractions import Fraction as F
from random import Random
from verify_factor_central_pauli_readout import (
    add_item, bdot, conj, construct, coord, dense, dense_cliff, hp, ids, label,
    mul, normalized, seqmul, signed, solve, sp, span, xor_all)
if not __debug__:
    raise RuntimeError("Run without -O.")

def reflect(n,axes):
    a={0:F(-2)}
    for p in axes:
        c={}
        for r,v in a.items():
            add_item(c,r,v/2)
            q,h=normalized(n,mul(hp(n,r),p))
            assert not h%2
            add_item(c,q,(1 if h else -1)*v/2)
        a=c
    add_item(a,0,F(1))
    return a

class Gate:
    def __init__(self,n,axes):
        self.n=n
        self.w=span(label(n,p) for p in axes)
        c=reflect(n,axes)
        x={p:coord(self.w,p) for p in c}
        self.offsets=[]
        for s in range(1<<len(self.w)):
            q={}
            for p,a in c.items():
                for r,b in c.items():
                    z,h=normalized(n,mul(hp(n,p),hp(n,r)))
                    assert h%2==0
                    add_item(q,z,(-1 if bdot(s,x[p])^(h//2) else 1)*a*b)
            assert all(not bdot(coord(self.w,a),s) for a in q)
            self.offsets.append(q)
    @property
    def forward(self):
        return self.offsets
    def image(self,v,fw=False):
        s=sum(1<<i for i,p in enumerate(self.w) if sp(self.n,v,p))
        for p,c in self.offsets[s].items():
            q,h=normalized(self.n,mul(hp(self.n,v),hp(self.n,p)))
            assert h%2==0
            yield q,c*(-1 if h else 1)

class Block:
    def __init__(self,n,gates):
        self.n=n
        self.w=span(v for G in gates for v in G.w)
        self.rows=[]
        self.offsets=[]
        self.forward=[]
        for s in range(1<<len(self.w)):
            V=solve(2*n,[((p>>n)|(p&((1<<n)-1))<<n,(s>>i)&1)
                         for i,p in enumerate(self.w)])[0]
            self.rows.append(V)
            def spread(seq):
                D={V:F(1)}
                for G in seq:
                    F0={}
                    for u,c in D.items():
                        for v,d in G.image(u):
                            add_item(F0,v,c*d)
                    D=F0
                assert all(coord(self.w,u^V) is not None for u in D)
                return {u^V:c for u,c in D.items()}
            self.offsets.append(spread(reversed(gates)))
            self.forward.append(spread(gates))
    def image(self,v,fw=False):
        s=sum(1<<j for j,w in enumerate(self.w) if sp(self.n,v,w))
        V=self.rows[s]
        table=self.forward[s] if fw else self.offsets[s]
        for u,c in table.items():
            a,h=normalized(self.n,mul(hp(self.n,v),hp(self.n,u)))
            b,j=normalized(self.n,mul(hp(self.n,V),hp(self.n,u)))
            k=(h-j)%4
            assert k%2==0
            yield a,c*(-1 if k else 1)

def arestrict(A,eqs):
    a,V=A
    q=solve(len(V),((sum(1<<i for i,r in enumerate(V) if f(r)),c^f(a)) for f,c in eqs))
    if q is None:
        return None
    z,R=q
    return a^xor_all(V[i] for i in ids(z)),tuple(xor_all(V[i] for i in ids(u)) for u in R)

def intersect(n,P,Q):
    p,A=P;q,B=Q
    d=solve(len(A+B),[(sum(1<<j for j,u in enumerate(A+B) if u>>i&1),(p^q)>>i&1)
                      for i in range(2*n)])
    if d is None:
        return None
    def map1(a):
        return xor_all(A[i] for i in ids(a&((1<<len(A))-1)))
    a,R=d
    return p^map1(a),tuple(map(map1,R))

def reduced(W,u):
    for w in sorted(W, reverse=True):
        if u>>(w.bit_length()-1)&1:
            u^=w
    return u

def canon(A):
    u,V=A
    W=span(V)
    W=tuple(sorted([reduced([z for z in W if z.bit_length()<v.bit_length()],v) for v in W],reverse=True))
    return reduced(W,u),W

def merge(A,cap):
    D=list(set(map(canon,A)))
    while True:
        group={}
        for a,W in D:
            group.setdefault(W,[]).append(a)
        if all(len(L)==1 for L in group.values()):
            break
        nxt=[]
        for W,L in group.items():
            L.sort()
            if len(L)%2:
                nxt.append((L.pop(),W))
            for u,v in zip(L[::2],L[1::2]):
                nxt.append(canon((u,list(W)+[u^v])))
        D=list(set(nxt))
    D.sort(key=lambda a:(-len(a[1]),a))
    M=[]
    for a,V in D:
        if not any(not reduced(W,a^b) and all(not reduced(W,v) for v in V) for b,W in M):
            M.append((a,V))
    if len(M)>cap:
        b=M[0][0]
        return [canon((b,[p for _,W in M for p in W]+[a^b for a,_ in M]))]
    return M

def advance(n,S,g,cap,fw=False):
    N=[]
    for A in S:
        for p,C in enumerate(g.forward if fw else g.offsets):
            if Q:=arestrict(A,[(lambda u,v=v:sp(n,v,u),p>>j&1) for j,v in enumerate(g.w)]):
                a,V=Q
                N.extend((a^v,V) for v in C)
    return merge(N,cap)

def syndrome(n,S,gs):
    signed_codes=[S]
    spaces=[tuple(sorted(span(label(n,p) for p in S),reverse=True))]
    for G in gs:
        good={s for s,D in enumerate(G.forward) if len(D)==1}
        K=span(good)
        assert len(good)==1<<len(K) and 0 in good
        rows=solve(len(G.w),[(x,0) for x in K])[1]
        ps=[sum(1<<i for i,p in enumerate(G.w) if sp(n,p,label(n,z))) for z in S]
        directions=solve(len(S),[(sum(1<<i for i,q in enumerate(ps) if bdot(q,u)),0)
                                 for u in rows])[1]
        Z=[]
        for r in directions:
            p=seqmul(S[i] for i in ids(r))
            u,h=normalized(n,p)
            assert h%2==0
            ((q,w),)=G.image(u,fw=True)
            assert w in (-1,1)
            Z.append(signed(hp(n,q),h//2^(w<0)))
        S=Z
        signed_codes.append(S)
        spaces.append(tuple(sorted(span(label(n,p) for p in S),reverse=True)))
    return spaces,signed_codes

def cut_numbers(n,S,G,O,cap,want=True):
    g=[s if isinstance(s,(Gate,Block)) else Gate(n,s) for s in G]
    F0=[[(0,tuple(label(n,p) for p in S))]]
    A,signs=syndrome(n,S,g)
    for gg in g:
        F0.append(advance(n,F0[-1],gg,cap,True))
    records=[None]*(len(g)+1)
    repres=[None]*(len(g)+1)
    start=[(label(n,O),())]
    for j in reversed(range(len(g)+1)):
        Q,T,H=start,F0[j],A[j]
        cells=[]
        for P in Q:
            for r in T:
                q=intersect(n,P,r)
                if q is not None:
                    hh=arestrict(q,[(lambda v,s=s:sp(n,s,v),0) for s in H])
                    if hh is not None:
                        a0,L0=hh
                        cells.append((reduced(H,a0),[reduced(H,u) for u in L0]))
        # Equality of exact expectations modulo the conserved stabilizer is
        # a real sign, so make quotient replacements before the next image.
        K=merge(cells,max(1,cap**2))
        hmax=max((len(V) for p,V in K),default=-1)
        records[j]=(len(Q),max((len(a) for _,a in Q),default=-1),len(T),
                     max((len(a) for _,a in T),default=-1),len(H),len(K),hmax)
        if want:
            J={}
            for a0,V in K:
                vals=[a0]
                for u in V:
                    vals.extend([a^u for a in vals])
                J.update((u,u) for u in vals)
            repres[j]=J
        if j:
            start=advance(n,K,g[j-1],cap)
    return g,A,signs,repres,records

def evaluate(n,S,G,O,cap):
    g,A,signs,L,rec=cut_numbers(n,S,G,O,cap)
    @lru_cache(None)
    def orig(j,u):
        S=signs[j]
        z=coord([label(n,p) for p in S],u)
        assert z is not None
        return seqmul(S[i] for i in ids(z))
    init={}
    for k,u in L[0].items():
        assert u==0
        init[k]=orig(0,u)[2]-hp(n,u)[2]
        init[k]=F(1 if init[k]%4==0 else -1)
    tab=init
    def exp_at(j,u):
        R=A[j]
        r=reduced(R,u)
        if r not in tab or any(sp(n,u,v) for v in R):
            return F(0)
        a=L[j][r]
        p=orig(j,a^u)
        v,h=normalized(n,mul(hp(n,a),p))
        assert v==u and h%2==0
        return (-1 if h else 1)*tab[r]
    for j,G0 in enumerate(g):
        tab={k:sum(a*exp_at(j,q) for q,a in G0.image(v)) for k,v in L[j+1].items()}
    hh=O[2]-hp(n,label(n,O))[2]
    val=exp_at(len(g),label(n,O))*(1 if hh%4==0 else -1)
    return val,[len(z) for z in L],rec

def test_small():
    rng=Random(352)
    sizes=0
    improved=0
    for run in range(96):
        n=rng.randrange(3,7)
        Z=lambda j:(0,1<<j,0)
        for _ in range(1):
            def C(h):
                out=[]
                for __ in range(h):
                    a,b=rng.sample(range(n),2)
                    g=rng.randrange(3)
                    out.append(('H' if g else 'S',a) if g<2 else ('C',a,b))
                return out
            C0=C(5)
            v=[(1,0)]+[(0,0)]*((1<<n)-1)
            for g0 in C0: v=dense_cliff(v,g0)
            S=[conj(n,C0,Z(j)) for j in range(n)]
            G=[]
            for _ in range(rng.randrange(3,9)):
                Q=C(6)
                G.append([signed(conj(n,Q,Z(i)),rng.randrange(2)) for i in rng.sample(range(n),rng.randrange(1,4))])
            O=signed(conj(n,C(7),Z(rng.randrange(n))),rng.randrange(2))
        a,h0,r=evaluate(n,S,G,O,1)
        b,h1,r1=evaluate(n,S,G,O,8)
        c=dense(n,v,G,O)
        assert a==b==c,(run,n,a,b,c)
        if run<24:
            Z=[Block(n,[Gate(n,H) for H in G[j:j+2]]) for j in range(0,len(G),2)]
            u,_,_=evaluate(n,S,Z,O,8)
            assert u==a
        sizes=max(sizes,max(h1))
        improved+=int(max(h1)<max(h0))
    print('PASS 96 exact tableau/readout comparisons in two cap modes; lower peak',improved,'largest table',sizes)

def product_family():
    X=lambda j:(1<<j,0,0)
    Z=lambda j:(0,1<<j,0)
    word=(X,Z,X,Z)
    a=dense(3,[(1,0)]+[(0,0)]*7,[[P(i) for i in range(3)] for P in word],Z(0))
    for k in (4,8,12):
        n=3*k
        S=[Z(i) for i in range(n)]
        G=[[P(3*j+i) for i in range(3)] for j in range(k) for P in word]
        O=seqmul(Z(3*j) for j in range(k))
        if k==8:
            # Destroy the small geometric support without changing the symplectic width.
            r=Random(352874)
            C=[('C',a,b) for a,b in (r.sample(range(n),2) for _ in range(6*n))]
            C += [('H',a) for a in range(0,n,2)]
            S=[conj(n,C,p) for p in S]
            G=[[conj(n,C,p) for p in g] for g in G]
            O=conj(n,C,O)
        b,h,r=evaluate(n,S,G,O,1)
        assert b==a**k and max(h)<=64,(k,b,a**k,max(h),r[0])
        raw=[(label(n,O),())]
        for g in reversed(G):
            raw=advance(n,raw,Gate(n,g),1)
        assert len(raw)==1 and len(raw[0][1])==6*k
        print('PASS product phase-family',n,'qubits, bias',b,'ordinary backward hull dim',len(raw[0][1]),
              'maximum quotient table',max(h))

def macro_test():
    n=3
    X=lambda j:(1<<j,0,0)
    Z=lambda j:(0,1<<j,0)
    S=[X(j) for j in range(n)]
    G=[[Z(0),Z(1),Z(2)],[Z(0),Z(1),signed(Z(2),1)]]
    A,sg=syndrome(n,S,[Gate(n,H) for H in G])
    assert [len(a) for a in A]==[3,0,0]
    W=Block(n,[Gate(n,H) for H in G])
    A,sg=syndrome(n,S,[W])
    assert [len(a) for a in A]==[3,3]
    O=mul(X(0),Z(1))
    assert evaluate(n,S,[W],O,1)[0]==dense(n,[(1,0)]*8,G,O)==1
    print('PASS two distinct CCZ reflections transport the full signed stabilizer only as a block')

def full():
    n=9
    C=[[(8,0,5),(1,4,7),(6,2,3)],[(7,8,2),(4,6,5),(1,3,0)],
       [(0,2,4),(3,7,5),(8,1,6)]]
    U=[('H',i) for i in range(n)]
    for i in range(6):
        U += [('T',*w) for w in C[i%3]]
        if i<5: U += [('H',j) for j in range(n)]
    U += [('H',6)]
    S,G,O=construct(n,U,6)
    a,ds,r=evaluate(n,S,G,O,64)
    print('REGULAR BETA',a,'cut table sizes',ds)
    assert a==F(3309,8192)==dense(n,[(1,0)]+[(0,0)]*511,G,O)
    assert max(ds)==118784

if __name__=='__main__':
    test_small()
    macro_test()
    product_family()
    full()
