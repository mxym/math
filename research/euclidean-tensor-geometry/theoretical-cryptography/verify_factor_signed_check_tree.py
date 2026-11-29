#!/usr/bin/env python3
"""Signed check-code branch-tree replay, with two independent exact sums."""
from itertools import product
from random import Random
from verify_factor_ordered_pauli_commuting_dilation import comm, mul, parity
from verify_factor_bounded_rank_readout_pencil import acc, mul8, scale, xor
from verify_factor_variation_rank_projected_state import folded_h, coords
from verify_factor_projected_phase_core import expval, group, normproj, unsigned


def plus(vals):
    V=list(vals)
    return tuple(sum(v[j] for v in V) for j in range(4))


def i_times(v,k):
    return mul8(v,acc([2*k]))


def lx(v,n):
    return v&((1<<n)-1),v>>n


def kv(q,n):
    return q[0]|(q[1]<<n)


def mask(a,n):
    return a|(a<<n)


def off(q,a):
    return q[0]&a,q[1]&a,0


def cphase(a,b,n):
    return 2*parity((a>>n)&b)


def compress(p,where):
    n=len(where)
    x,z,k=p
    return (sum(((x>>j)&1)<<i for i,j in enumerate(where)),
            sum(((z>>j)&1)<<i for i,j in enumerate(where)),k)


def labels(ps,n):
    return {kv(p,n):p[2] for p in ps}


def view(code,A,n):
    MA=mask(A,n)
    L0={a for a in code if a&~MA==0}
    L1={a for a in code if a& MA==0}
    seen={}
    B={}
    for c in sorted(code):
        if c in seen:
            continue
        B[c]=(set(),set())
        for u,v in product(L0,L1):
            h=c^u^v
            assert h not in seen
            seen[h]=(c,u)
            B[c][0].add(h&MA)
            B[c][1].add(h&~MA)
            assert code[h]%4==(code[c]+code[u]+code[v]+cphase(c,u^v,n))%4
    assert all(not(a[0]&b[0] or a[1]&b[1])
               for c,a in B.items() for d,b in B.items() if c!=d)
    assert len(B)*len(L0)*len(L1)==len(code)
    return L0,L1,B,seen


def dp(n,leaf,phase,O,code,atoms):
    if isinstance(leaf,int):
        A=atoms[leaf]
    else:
        B1=dp(n,leaf[0],phase,O,code,atoms)
        B2=dp(n,leaf[1],phase,O,code,atoms)
        A=B1[0]|B2[0]
    L0,L1,B,seen=view(code,A,n)
    MA=mask(A,n)
    pp=[j for j in range(n) if A>>j&1]
    xx=coords([1<<j for j in pp])
    p=[phase[y] for y in xx]
    OW=O[A]
    def direct(c):
        raw=(*lx(c&MA,n),0)
        return plus(expval(p,compress(mul(OW,mul(raw,(*lx(u,n),code[u]))),pp))
                    for u in L0)
    if isinstance(leaf,int):
        out={c:direct(c) for c in B}
    else:
        A1,A2=B1[0],B2[0]
        LC={v for v in L0 if v&~mask(A1,n)==0}
        RC={v for v in L0 if v&~mask(A2,n)==0}
        reps=[]
        have=set()
        for c in sorted(L0):
            if c not in have:
                reps.append(c)
                have|={c^u^w for u,w in product(LC,RC)}
        assert len(reps)<=min(len(B1[1]),len(B2[1]))
        def access(B,u):
            c,s=B[2][u]
            return i_times(B[1][c],-code[s]-cphase(c&mask(B[0],n),s,n))
        out={}
        for c in B:
            out[c]=plus(i_times(mul8(access(B1,c^v),access(B2,c^v)),
                                code[v]+cphase(c&MA,v,n)) for v in reps)
            assert out[c]==direct(c)
    return A,out,seen,max(len(B),1 if isinstance(leaf,int) else max(B1[3],B2[3]))


def partition(q,atoms,n):
    term={}
    for j,a in enumerate(atoms):
        x,z=q[0]&a,q[1]&a
        k=(x&z).bit_count()%4
        term[a]=x,z,k
    x,z,k=term[atoms[0]]
    term[atoms[0]]=x,z,(q[2]-sum(term[m][2] for m in atoms[1:]))%4
    def more(tr):
        if isinstance(tr,int):
            return atoms[tr]
        L,R=map(more,tr)
        term[L|R]=mul(term[L],term[R])
        return L|R
    return term,more


def read(n,P,H,O,tr,atoms):
    code=labels(H,n)
    So,bo=partition(O,atoms,n)
    A=bo(tr)
    Si,bi=partition((0,0,0),atoms,n)
    assert A==bi(tr)==(1<<n)-1
    wid=0
    D=dp(n,tr,P,Si,code,atoms)
    wid=max(wid,D[3])
    a=D[1][0]
    if any(comm(O,h) for h in H):
        b=(0,0,0,0)
    else:
        N=dp(n,tr,P,So,code,atoms)
        wid=max(wid,N[3])
        b=N[1][0]
    assert (b,a)==normproj(P,H,O)
    return b,a,wid


def even_chain(k):
    n=3*k
    atoms=[7<<(3*j) for j in range(k)]
    P=[4*(sum(((y>>(3*j))&7)==7 for j in range(k))%2) for y in range(1<<n)]
    H=group([(0,(1<<(3*j))|(1<<(3*(j+1))),0) for j in range(k-1)])
    tr=0
    for j in range(1,k):
        tr=(tr,j)
    NN,DD,w=read(n,P,H,(0,1,0),tr,atoms)
    assert w==2
    assert scale(NN,3**k+1)==scale(DD,3**k-1)


def main():
    rng=Random(243)
    cases=0
    for n,atoms,tr in [(2,[1,2],(0,1)),(4,[1,6,8],((0,1),2)),
                       (5,[3,4,24],(0,(1,2))),(7,[7,24,96],((0,2),1))]:
        axes=[0]*n
        for _ in range(16):
            ops=[(rng.randrange(1<<n)&a,rng.randrange(8)) for a in atoms for _ in range(2)]
            P=[(-sum(t*parity(v&y) for v,t in ops))%8 for y in range(1<<n)]
            pool=unsigned(n)
            H=group(folded_h(n,rng.randrange(n+1),rng,pool))
            O=rng.choice(pool)
            read(n,P,H,O,tr,atoms)
            cases+=1
    # Globally commuting group with locally anticommuting projected labels.
    P=[(-x.bit_count())%8 for x in range(4)]
    H=group([(3,0,0),(0,3,0)])
    assert any(h[2]==0 and h[:2]==(3,3) for h in H)  # physical -YY
    read(2,P,H,(3,3,2),(0,1),[1,2])
    for k in (2,3,4):
        even_chain(k)
    print("PASS: %d exact random signed branch trees; local anticommutation; "
          "three width-one all-linked CCZ chains"%cases)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("run in normal Python mode, without -O")
    main()
