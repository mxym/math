"""Exact affine activations from alternating Boolean symbols, with physical checks."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

from verify_factor_physical_signed_cubic_telescope import *
from verify_factor_fixed_affine_guard_search import (contraction_matrix, echelon,
    affine, affine_forms, subst_exterior, mul, odd, space, rank)
from itertools import combinations
from collections import Counter

def cut_support(T,n):
    I=defaultdict(lambda:[0]*n)
    for q in T:
        for i,j in combinations(ix(q),2):
            r=q^(1<<i)^(1<<j)
            I[r][i]^=1<<j;I[r][j]^=1<<i
    return list(I.values())

def identity(n):
    return sum(1<<(n*i+i) for i in range(n))

def mcols(A,n):
    return [(A>>(n*i))&((1<<n)-1) for i in range(n)]

def compose(A,B,n):
    U=mcols(A,n)
    return sum(xorf_int(U[j] for j in ix(b))<<(n*i)
               for i,b in enumerate(mcols(B,n)))

def center(T,n):
    eqs={((B[j]<<(n*i))^(B[i]<<(n*j)))
         for B in cut_support(T,n)
         for i,j in combinations(range(n),2)}
    _,A=affine(tuple((r,0) for r in eqs if r),n*n)
    return A

def summands(T,n):
    C=center(T,n)
    assert rank(C+[identity(n)])==len(C)
    D=defaultdict(int)
    for i,M in enumerate(C):
        for j in ix(compose(M,M,n)^M):D[j]^=1<<i
    _,V=affine(tuple((r,0) for r in D.values()),len(C))
    I=[xorf_int(C[i] for i in ix(v)) for v in V]
    P=[identity(n)]
    for U in I:
        assert compose(U,U,n)==U
        Q=[]
        for E in P:
            w=compose(E,U,n)
            assert w==compose(U,E,n)
            if w:Q.append(w)
            if E^w:Q.append(E^w)
        P=Q
    assert xorf_int(P)==identity(n)
    return P

def lift(C,z):return xorf_int(C[i] for i in ix(z))
def row_masks(A,n):
    k=mcols(A,n)
    return [sum(((k[i]>>j)&1)<<i for i in range(n)) for j in range(n)]

def volumes(T,n,centroid=True,partial=False):
    h=degree(T)
    S=echelon(contraction_matrix(T).values())
    r=len(S)
    if not r:return None
    if r==h:return [S]
    if not centroid or (r%h and not partial):return None
    C=[affine(tuple((z,int(i==j)) for j,z in enumerate(S)),n)[0] for i in range(r)]
    G=subst_exterior(T,affine_forms(0,C,0,n))
    P=summands(G,r)
    L=[]
    for A in P:
        U=echelon(row_masks(A,r))
        if len(U)!=h:
            if partial:continue
            return None
        L.append(tuple(lift(S,u) for u in U))
    return L

def balanced(R,p):
    S={}
    Q=[]
    for a in R:
        row=a
        while row>>p and row.bit_length() in S:row^=S[row.bit_length()]
        if row>>p:S[row.bit_length()]=row
        else:Q.append(row)
    assert len(S)<=2
    return tuple(S.values())+tuple(Q)

def top(P,h):
    return {a for a in P if a.bit_count()==h}

def product(L):
    T={0}
    for row in L:T=mul(T,{1<<j for j in ix(row)})
    return T

def activate_form(P,p,d,L):
    M=p+d
    o,B=affine(tuple((z,1) for z in L),M)
    assert len(B)==M-len(L)
    y=rank([z&((1<<p)-1) for z in B])
    assert all(z&((1<<p)-1)==0 for z in B[y:])
    Q=subst(P,affine_forms(o,B,0,M))
    assert all((z>>y).bit_count()<=2 for z in Q)
    return Q,y,len(B)-y

def hybrid_steps(R,D,levels,centroid=False):
    L={};high={};c=[F(0)];states=[]
    for (p,d,P),W in R.items():
        place(set(P),p,d,W,D,L,high,c)
    for j in range(levels):
        H={};G=0;zeros=0;intrinsic=0;saved=0
        for (p,d,P),W in high.items():
            Q=set(P);n=p+d
            def add_branch(Z,Y,X,h):
                nonlocal G,zeros
                U,r,f,v=reduce_symbolic(Z,Y,X)
                G+=1
                if U is None:zeros+=1;return
                SS,Y1,X1=U
                place(SS,Y1,X1,-2*W*F(2)**(-h-r),D,L,H,c)
            for h in range(degree(P),D,-1):
                T=top(Q,h)
                if not T:continue
                base=list(compress_groups(T,h))
                V=volumes(T,n,centroid) if len(base)>1 and h>=4 else None
                if V and len(V)<len(base):
                    intrinsic+=len(V);saved+=len(base)-len(V)
                    for B in V:
                        B=balanced(B,p)
                        Q.symmetric_difference_update(product(B))
                        add_branch(*activate_form(Q,p,d,B),h)
                    assert not top(Q,h)
                else:
                    for M,A,C in base:
                        Q.difference_update(C)
                        add_branch(*activate2(Q,p,d,M,A),h)
            place(Q,p,d,W,D,L,H,c)
        high=H
        states.append((j+1,len(L),len(high),sum(abs(w) for w in high.values()),
            sum(abs(w) for w in L.values()),c[0],G,zeros,intrinsic,saved))
        if not high:break
    return L,high,c[0],states

def average_ledger(L,H,c,D):
    total=F(0);num=0
    for (p,d,P),W in L.items():
        G=find_guards(P,p,d);C=list(ix(G))
        todo=[i for i in range(p+d) if not G>>i&1]
        perm={i:j for j,i in enumerate(C+todo)}
        Q={sum(1<<perm[i] for i in ix(t)) for t in P}
        assert all((q>>len(C)).bit_count()<=2 for q in Q)
        _,u,ab=census(Q,len(C),len(todo),0)
        total+=W*u;num+=1<<len(C)
    assert not H
    return total+c,num

def hybrid_replay(quick):
    R=defaultdict(dict)
    for w,b,p,d,g,P in chart():
        if quick and w==12:
            break
        Z,r,_,_=reduce_symbolic(P,p,d)
        if Z is not None:
            Q,Y,X=Z
            K,W=canonical(Q,Y,X,F(2)**(g-r))
            add_into(R[w],K,W)
    result={}
    for w,T in sorted(R.items()):
        L,H,c,S=hybrid_steps(T,3,4,False)
        got,num=average_ledger(L,H,c,3)
        assert got==EXPECTED[w][6]
        row=(len(T),len(L),num,sum(abs(w) for w in L.values()),c,got,
             [t[3] for t in S],[t[8:] for t in S])
        print("actual",w,row,flush=True)
        result[w]=row
    return result

def exact_sum(F0,n):
    return average(F0,n)

def block_tests():
    rng=Random(406)
    cases=0
    for h in (4,5):
        for s in (1,2):
            p=s*(h-2);d=s*2;n=p+d
            B0=[((1<<s)-1)<<(i*s) for i in range(h)]
            for _ in range(8):
                # Two pure blocks, disguise jointly, but preserve public order.
                m=2*n
                # Move all public coordinates from both copies to the front.
                N0=[1<<j for j in (
                    list(range(p))+list(range(2*p,2*p+d))+
                    list(range(p,2*p))+list(range(2*p+d,2*p+2*d)))]
                M=N0[:]
                for _ in range(2*m):
                    t=rng.randrange(m)
                    # A public coordinate may occur in any covector.
                    j=rng.randrange(2*p if t<2*p else m)
                    if t!=j:
                        for k,z in enumerate(M):
                            if z>>t&1:M[k]^=1<<j
                Q=[xorf_int(M[i] for i in ix(b)) for b in B0]
                U=[xorf_int(M[n+i] for i in ix(b)) for b in B0]
                T=top(product(Q)^product(U),h)
                rows=volumes(T,m)
                assert rows is not None and len(rows)==2
                assert {frozenset(space(A)) for A in rows}=={frozenset(space(A)) for A in (Q,U)}
                out=set()
                for A in rows:out^=product(balanced(A,2*p))
                assert top(out,h)==T
                cases+=1
    # An overlapped pair has contraction support rank 7, so is not a
    # direct sum of radical-free quartic blocks.
    assert volumes({0b0001111,0b1110001},7) is None
    B=[1<<i for i in range(4)]
    partial={15,0b00011110000,0b11100010000}
    assert volumes(partial,11) is None
    assert len(volumes(partial,11,partial=True))==1
    assert set(space(volumes(partial,11,partial=True)[0]))==set(space(B))
    return cases

def physical(h,s,brute):
    # h-2 public blocks, followed by two data vectors, each split in half.
    p=s*(h-2);m=2*s;d=2*m;n=p+d
    pub=[((1<<s)-1)<<(i*s) for i in range(h-2)]
    pu=((1<<s)-1)<<p
    qv=((1<<s)-1)<<(p+m+s)
    a=1<<(p+s);b=1<<(p+m)
    Q={a,b}|{(1<<(p+i))|(1<<(p+m+i)) for i in range(m)}
    P=Q^product(pub+[pu,qv])
    H=top(P,h)
    assert len(H)==s**h
    assert len(list(compress_groups(H,h)))==s**(h-1)
    S=balanced(volumes(H,n)[0],p)
    assert Q==P^product(S)
    R,Y,X=activate_form(Q,p,d,S)
    assert 2**m*gauss(Q)==1
    assert 2**m*gauss(R)==4
    assert Y==p-h+2 and X==d-2
    val=F(1)-F(2)**(3-h)
    if brute:assert 2**m*average(P,n)==val
    kept,tail,c,hist=hybrid_steps({(p,d,frozenset(P)):F(2)**m},3,h,True)
    v,_=average_ledger(kept,tail,c,3)
    assert v==val
    return (h,s,len(H),hist[0][8:],v)

def small_signed_tests():
    rng=Random(5881);counts=0
    for i in range(90):
        p=3+i%2; d=2+i%3; n=p+d;h=4
        pub=[1+(1<<j) for j in range(1,p)]
        data=[(1<<(p+j))|rng.randrange(1<<p) for j in range(d)]
        L=rng.sample(pub,2)+rng.sample(data,2)
        T=product(L)
        Z={v for v in range(1<<n) if v.bit_count()<=3
          and (v>>p).bit_count()<=2 and rng.randrange(19)==0}
        P=T^Z
        C=F(1+i%9,2**(1+i%5))
        D={(p,d,frozenset(P)):C}
        ab=C*average(P,n)
        low,high,cn,S=hybrid_steps(D,3,3,True)
        val,_=average_ledger(low,high,cn,3)
        assert ab==val
        counts+=sum(t[8] for t in S)
    return counts

HYBRID={
  9:(1072,1707,4850,F(31341,2048),F(1145,16384),F(3309,8192),
     [F(1927,4096),0],[(62,81),(2,3)]),
  12:(5081,26686,145838,F(13154107,131072),F(-321,524288),F(34425,131072),
      [F(591551,32768),F(45277,65536),F(21,16384),0],[(106,142),(100,115),(8,10),(0,0)]),
}

if __name__=="__main__":
    import sys
    assert all(a=="--quick" for a in sys.argv[1:])
    assert block_tests()==32
    assert small_signed_tests()==90
    print("32 direct-sum, 90 signed and partial/rejection checks: PASS",flush=True)
    print("physical exact activation cases:",[physical(h,s,s<=2) for h,s in
        ((4,1),(4,2),(5,2),(6,2),(5,3),(4,6))],flush=True)
    quick="--quick" in sys.argv
    results=hybrid_replay(quick)
    assert results==({9:HYBRID[9]} if quick else HYBRID)
    print("intrinsic normalized path activation: exact PASS")
