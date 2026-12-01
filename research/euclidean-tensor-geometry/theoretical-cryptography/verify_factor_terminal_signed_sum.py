"""Exact weighted signed-permutation detector and rank-limited evaluation for 15/16."""
from collections import Counter
from fractions import Fraction
from verify_factor_unrestricted_terminal_blocks import shape, primitive, original_tables, ids, sub, par
from verify_factor_terminal_permutation import direct_original

H0=6756; H=6758; N=1<<15; B=16432; SCOPE=23799

def leaf(x):
    alpha=(x&1)^(((x>>1)&1)&((x>>12)&1))
    r=((x>>11)&1)^(alpha&((x>>14)&1))
    u=r&((x>>4)&1)
    y=x^(((x>>6)&1)<<10)^(u<<12)^(((x>>1)&1)&u)
    s=((x>>7)&1)^(((x>>2)&1)&r)
    return y,s

def hblock(U,trim=False):
    V={}
    for x,c in U.items():
        alpha=(x&1)^(((x>>1)&1)&((x>>12)&1))
        if not x&32 or (trim and not (alpha or x&(1<<11))):
            V[x]=V.get(x,0)+2*c
            continue
        for m in sub(B^32):
            V[x^m]=V.get(x^m,0)+(1 if not m or par(m) else -1)*c
    return {x:z for x,z in V.items() if z}

def col(x,trim=False):
    A=hblock({x:1},trim)
    W={}
    for i,a in A.items():
        y,s=leaf(i)
        W[y]=-a if s else a
    return hblock(W,trim)

def signed_matchings(A):
    K=list(A); G={}
    for x in K:
        P=A[x]
        assert all(A[y].get(x)==a for y,a in P.items())
        zsum=sum(map(abs,P.values()))
        assert zsum<=10 and not zsum&1
        G[x]=[(y,1 if a>0 else -1) for y,a in sorted(P.items()) for k in range(abs(a))]
        G[x]+= [(x,1),(x,-1)]*((10-zsum)//2)
    assert Counter(y for P in G.values() for y,s in P)=={x:10 for x in K}
    R={x:Counter() for x in K}
    for deg in range(10,0,-1):
        assert all(len(v)==deg for v in G.values())
        to={}
        def path(x,seen):
            for y,s in G[x]:
                if y in seen:continue
                seen.add(y)
                if y not in to or path(to[y][0],seen):
                    to[y]=x,s
                    return True
            return False
        for x in K:assert path(x,set())
        assert len(to)==len(K) and len({x for x,s in to.values()})==len(K)
        for y,(x,s) in to.items():
            G[x].remove((y,s));R[x][y]+=s
    assert all({y:a for y,a in C.items() if a}==A[x] for x,C in R.items())

def integer_factored(T):
    state=[int(not (x&H)) for x in range(N)]
    q=0
    def gate(g,j):
        nonlocal state,q
        a= g&(H^((N-1) if j&1 else 0)); b=g^a
        if a.bit_count()==1:
            for x in range(N):
                if x&g==b:
                    y=x|a;state[x],state[y]=state[y],state[x]
            return
        assert a.bit_count()==2
        dm=list(ids(a));i,k=dm
        state=[2*v for v in state]
        for x in range(N):
            if x&g!=b:continue
            if j==13:
                assert g==B
                alpha=(x&1)^(((x>>1)&1)&((x>>12)&1))
                if not (alpha or x&(1<<11)):continue
            u=x|i;v=x|k;w=x|a
            z=(state[x]-state[u]-state[v]+state[w])//2
            state[x]-=z;state[u]+=z;state[v]+=z;state[w]-=z
        q+=1
    for j in range(13):
        for g in T[j%3]:gate(g,j)
    gate(B,13)
    den=1<<(2*q+15-H.bit_count())
    assert q==33 and sum(v*v for v in state)==den
    z=0
    for x,u in enumerate(state):
        y,s=leaf(x)
        z+=(-u if s else u)*state[y]
    return Fraction(z,den)

def verify():
    import sys
    assert __debug__
    sys.setrecursionlimit(8192)
    T=original_tables(15)
    G=T[13%3]
    assert H==H0^2 and B in G and B&~H==16400 and 4099 in G
    def detector(h):
        S,O=primitive(15,7,h)
        for j in (15,14):
            z,u=shape(15,S,O,T[j%3],j,h)
            assert z=="pass";S,O=u
        return S,O
    S0,O0=detector(H0)
    S,O=detector(H)
    assert S==S0 and O==O0 and not S&2
    z,(s,old)=shape(15,S0,O0,[1216,8452,2568],13,H0)
    assert z=="pass" and not s&2
    for x,(y,p) in old.items():
        r=((x>>11)&1)^((x&1)&((x>>14)&1))
        assert y==x^(((x>>6)&1)<<10)^((r&((x>>4)&1))<<12)
        assert p==((x>>7)&1)^(r&((x>>2)&1))
    z,(s,O)=shape(15,S,O,[g for g in G if g!=B],13,H)
    assert z=="pass" and s|B==SCOPE and s.bit_count()==10
    for x,(y,a) in O.items():
        assert leaf(x)==(y,a)
        assert leaf(y)==(x,a)
    A={x:col(x) for x in sorted(sub(SCOPE))}
    hist=Counter(len(v) for v in A.values())
    assert hist=={1:1280,4:256,8:512}
    assert max(sum(map(abs,v.values())) for v in A.values())==10
    assert all(sum(a*a for a in v.values())==16 for v in A.values())
    assert all(A[x]==col(x,True) for x in A)
    signed_matchings(A)
    rank=sum(bool((x&1)^(((x>>1)&1)&((x>>12)&1)) or x&(1<<11))
        for x in range(N) if x&B==32)
    touches=sum(1<<((H^((N-1) if j&1 else 0))&g).bit_count() for j in range(13) for g in T[j%3])
    assert rank==3072 and touches==194 and touches+4*rank//(N//8)==197
    print("local scope",SCOPE.bit_count(),"support multiplicities",sorted(hist.items()),
          "10 verified signed permutations; residual rank",rank,flush=True)
    exact=integer_factored(T)
    assert exact==direct_original(15,16,T)
    assert exact==Fraction(265563071560977371675,2361183241434822606848)
    u=Fraction(1,1<<53);gamma=(N+1)*u/(1-(N+1)*u)
    assert gamma<Fraction(1,1<<37) and 33+4+3<52
    print("exact full scalar (two independent integer routes)",exact,
          "absolute binary64 error <=",gamma,"< 2^-37",flush=True)
if __name__=='__main__':verify()
