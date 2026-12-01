"""Exact scalar-only guard panels on the actual frozen 18/10 word."""
from fractions import Fraction
from verify_factor_moving_sector_arena import pair_flags, N, H, A, L, pred, subs
from verify_factor_rank_one_seam_panel import source, pack, unpack
from verify_factor_terminal_permutation import direct_original, pi

def sign(v):
    return (-1)**(v.bit_count()&1)

def permutation(x,b):
    if x&8196==8196:x^=2048
    if b&1 and x&32:x^=64
    if x&65537==65537:x^=128
    return x

def small_controls():
    from random import Random
    r=Random(2026120109)
    for _ in range(48):
        l=16
        phi=[[r.randrange(-10,11) for j in range(l)] for b in range(4)]
        eps=[(-1)**b.bit_count() for b in range(4)]
        E=tuple(range(0,l,2))
        C=list(range(l));c=list(E);r.shuffle(c)
        for i,j in zip(E,c):C[i]=j
        cs=[r.choice([-1,1]) for j in range(l)]
        Bs=[]
        for b in range(4):
            q=list(range(l));r.shuffle(q);t=[0]*l;s=[0]*l
            for j,k in zip(q[::2],q[1::2]):
                t[j]=k;t[k]=j;s[j]=s[k]=r.choice([-1,1])
            Bs.append((t,s))
        def doC(u):return [s*u[j] for s,j in zip(cs,C)]
        def doB(u,b):
            t,s=Bs[b];return [v*u[j] for v,j in zip(s,t)]
        def dot(u,v):return sum(a*b for a,b in zip(u,v))
        # W record is scaled by two; move the common guard-preserving C.
        W=[sum(e*u[j] for e,u in zip(eps,phi)) if j in E else 0 for j in range(l)]
        Z=doC(W)
        V=[doC(u) for u in phi]
        B=[doB(u,b) for b,u in enumerate(V)]
        J=[sum(e*v[j] for e,v in zip(eps,B)) if j in E else 0 for j in range(l)]
        left=0
        for b,(e,s) in enumerate(zip(eps,phi)):
            u=doC([2*a-e*t for a,t in zip(s,W)])
            left+=dot(u,doB(u,b))
        right=4*sum(dot(v,w) for v,w in zip(V,B))-4*dot(Z,J)+sum(dot(Z,doB(Z,b)) for b in range(4))
        assert left==right

def direct(G):
    D=source(G)
    mid=list(range(18,21))+list(range(23,30))
    guard=pack(512)
    on=[i for i in range(L) if i&guard]
    assert len(on)==L//2
    def app(V,j,b):
        u,c=G[j];f=1<<(u.bit_count()-1)
        if f==2:V=[2*v for v in V]
        if ((b<<3)&c&A)!=(c&A):return V
        assert not u&A
        ub=pack(u);cb=pack(c&~A);outer=(L-1)^(ub|cb)
        if f==1:
            for x in subs(outer):
                i=x|cb;k=i|ub
                V[i],V[k]=V[k],V[i]
        else:
            for x in subs(outer):
                i=x|cb
                d=sum(sign(w)*V[i|w] for w in subs(ub))//2
                for w in subs(ub):V[i|w]-=sign(w)*d
        return V
    def start(b):
        V=[0]*L
        for x,v in D.items():
            a=pred(x,21)
            if (b^a)&2:continue
            y=pack(x)
            if x&64:
                V[y]+=v;V[y^pack(32)]+=sign(a^b)*v
            elif a==b:V[y]+=2*v
        for j in mid:V=app(V,j,b)
        return V
    def detector(V,b,take):
        s=0
        for i in range(L):
            if i&guard:continue
            x=unpack(i)|(b<<3)
            y=pack(permutation(pi(permutation(x,b)),b))
            assert y&guard
            s+=V[i]*V[y]
            if take:V[i],V[y]=V[y],V[i]
        return s
    W=[0]*len(on);J=[0]*len(on);a=0;weight=0
    for b in range(4):
        V=start(b)
        weight+=sum(v*v for v in V)
        for j,k in enumerate(on):W[j]+=sign(b)*V[k]
        for i in range(31,38):V=app(V,i,b)
        V=app(V,40,b)
        a+=detector(V,b,True)
        V=app(V,40,b);V=app(V,37,b)
        for j,k in enumerate(on):J[j]+=sign(b)*V[k]
    assert weight==1<<39
    assert max(map(abs,W))<=1<<21 and max(map(abs,J))<1<<31
    Z=[0]*L
    for j,k in enumerate(on):Z[k]=W[j]
    for i in range(31,37):Z=app(Z,i,0)
    c=sum(Z[k]*J[j] for j,k in enumerate(on))
    Z=app(Z,37,0)
    d=4*(detector(Z,0,False)+detector(Z,1,False))
    Z=app(Z,40,2)
    d+=detector(Z,2,False)+detector(Z,3,False)
    return Fraction(4*a-2*c+d,1<<50)

def verify():
    import sys
    assert __debug__
    small_controls()
    M,G=pair_flags()
    assert G[38:42]==[(2048,8196),(64,40),(49152,16),(128,65537)]
    assert G[37]==(1536,131072)
    assert all(not ((u|c)&(512|A)) for u,c in G[31:37])
    assert not (G[37][0]|G[37][1])&A
    assert sum(u.bit_count()==2 for u,c in G[31:37])==3
    assert 10+sum(G[i][0].bit_count()==2 for i in list(range(18,21))+list(range(23,30)))==15
    assert len({i for u,c in G[38:42] for i in subs(u|c) if i.bit_count()==1})==12
    assert 2*L+8*L+2*(L//2)*4==917504
    exact=direct(G)
    assert exact==Fraction(42647995605099,281474976710656)
    print("one-pass integer scalar",exact,"and 48 independent finite guard controls",flush=True)
    if "--full-reference" in sys.argv:
        assert direct_original(18,10,M)==exact
        print("independent full original-frame integer reference passed",flush=True)
if __name__=="__main__":verify()
