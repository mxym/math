#!/usr/bin/env python3
"""Exact laminar stabilizer completion and graph tree-phase replay."""
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")


def bits(x):
    while x:
        b=x&-x
        yield b.bit_length()-1
        x^=b


def xor_many(v):
    y=0
    for x in v:
        y^=x
    return y


def lin(B,u):
    return xor_many(B[i] for i in bits(u))


def lookup(V):
    D={}
    for i,x in enumerate(V):
        c=1<<i
        while x:
            k=x.bit_length()-1
            if k not in D:
                D[k]=(x,c)
                break
            y,u=D[k]
            x^=y;c^=u
    return D


def coord(D,x):
    a=0
    while x:
        k=x.bit_length()-1
        if k not in D:
            return None
        z,y=D[k]
        x^=z; a^=y
    return a


def basis(V):
    return [x for x,_ in lookup(V).values()]


def kernel(rows,n):
    D=lookup(rows)
    ans=[]
    for j in range(n):
        if j in D:
            continue
        v=1<<j
        for k in sorted(D):
            if (D[k][0]&v).bit_count()&1:
                v|=1<<k
        ans.append(v)
    return ans


def bitdot(x,y):
    return (x&y).bit_count()&1


def sun(x,y,n):
    mask=(1<<n)-1
    return bitdot(x&mask,y>>n)^bitdot(x>>n,y&mask)


def formrank(S,A,n):
    m=A|(A<<n)
    return len(basis([sum(sun(x&m,y,n)<<i for i,y in enumerate(S)) for x in S]))


def orth(S,n):
    m=(1<<n)-1
    return kernel([((x&m)<<n)|(x>>n) for x in S],2*n)


def complement_in(W,S,n):
    V=list(S)
    L=[]
    for a in W:
        if coord(lookup(V),a) is None:
            V.append(a)
            L.append(a)
    return L


def intersect(A,B):
    cols=A+B
    coeff=kernel([sum((v>>j&1)<<i for i,v in enumerate(cols))
                  for j in range(max(cols,default=0).bit_length())],len(cols))
    return basis(lin(A,w&((1<<len(A))-1)) for w in coeff)


def extend(S,cuts,n):
    T=list(S)
    for A in cuts:
        mask=A|(A<<n)
        K=kernel([sum(sun(x&mask,y,n)<<j for j,x in enumerate(S)) for y in S],len(S))
        T += [lin(S,k)&mask for k in K]
    T=basis(T)
    assert all(not sun(x,y,n) for x,y in combinations(T,2))
    assert all(formrank(T,A,n)==formrank(S,A,n) for A in cuts)
    L=complement_in(orth(T,n),T,n)
    D=lookup(T+L)
    def q(v):
        return coord(D,v)>>len(T)
    def p(x,y):
        return sun(lin(L,x),lin(L,y),n)
    pieces=[[1<<i for i in range(len(L))]]
    m=(1<<n)-1
    for A in cuts:
        coords=list(bits(A|(A<<n)))
        local=[lin([1<<i for i in coords],w)
               for w in kernel([sum(sun(v,1<<i,n)<<j for j,i in enumerate(coords)) for v in T],len(coords))]
        U=basis(q(v) for v in local)
        Up=kernel([sum(p(x,1<<j)<<j for j in range(len(L))) for x in U],len(L))
        assert len(intersect(U,Up))==0
        new=[]
        for W in pieces:
            left=intersect(W,U); right=intersect(W,Up)
            assert len(left)+len(right)==len(W)
            if left:
                new.append(left)
            if right:
                new.append(right)
        pieces=new
    out=T.copy()
    for W in pieces:
        while W:
            x=W.pop()
            i=next(j for j,y in enumerate(W) if p(x,y))
            y=W.pop(i)
            out.append(lin(L,x))
            W=[z^((x if p(y,z) else 0)^(y if p(x,z) else 0)) for z in W]
    assert len(out)==len(basis(out))==n
    assert all(not sun(x,y,n) for x,y in combinations(out,2))
    assert all(coord(lookup(out),x) is not None for x in S)
    assert all(formrank(out,A,n)==formrank(S,A,n) for A in cuts)
    return out


def h(v,j,n):
    return v^(((v>>j&1)^(v>>(n+j)&1))*((1<<j)|(1<<(n+j))))


def sg(v,j,n):
    return v^(((v>>j)&1)<<(n+j))


def cn(v,i,j,n):
    return v^(((v>>i&1)<<j)|((v>>(n+j)&1)<<(n+i)))


def graph(S,n):
    S=list(S)
    mask=(1<<n)-1
    while True:
        xs=[v&mask for v in S]
        D=lookup(xs)
        if len(D)==n:
            break
        zero=kernel([sum((v>>j&1)<<i for i,v in enumerate(xs)) for j in range(n)],n)[0]
        zz=lin(S,zero)>>n
        j=next(bits(zz))
        S=[h(v,j,n) for v in S]
        assert len(lookup([v&mask for v in S]))==len(D)+1
    Z=[lin(S,coord(D,1<<i))>>n for i in range(n)]
    Z=[z&~(1<<i) for i,z in enumerate(Z)]
    assert all(((x>>j)&1)==((Z[j]>>i)&1) for i,x in enumerate(Z) for j in range(n))
    return Z


def tree(rng,A):
    ii=list(bits(A))
    if len(ii)==1:
        return (A,())
    rng.shuffle(ii)
    mid=rng.randrange(1,len(ii))
    left=sum(1<<i for i in ii[:mid])
    right=A^left
    return (A,(tree(rng,left),tree(rng,right)))


def cuts(T):
    return [T[0]]+[x for t in T[1] for x in cuts(t)]


def phase_verify(G,T,n):
    nodes=cuts(T)
    SOL={A:lookup([G[j]&~A for j in bits(A)]) for A in nodes}
    def eval_node(T,x):
        A,ch=T
        if not ch:
            j=next(bits(A))
            return ((G[j]&~A) if x&A else 0),0
        (B,_),(C,_)=ch
        s,u=eval_node(ch[0],x)
        t,v=eval_node(ch[1],x)
        z=coord(SOL[C],t)
        y=lin([1<<i for i in bits(C)],z)
        return (s^t)&~A, u^v^bitdot(s,y)
    for x in range(1<<n):
        exact=sum(((x>>i)&1)*((x>>j)&1)*((G[i]>>j)&1)
                  for i,j in combinations(range(n),2))&1
        assert eval_node(T,x)==(0,exact)
    return 1<<n


def main():
    rng=Random(77033)
    tests=cnt=0
    for n in range(2,9):
        for _ in range(18):
            r=rng.randrange(n+1)
            s=[1<<(n+j) for j in range(r)]
            for _ in range(9*n):
                j=rng.randrange(n); choice=rng.randrange(3)
                if choice==0:
                    s=[h(v,j,n) for v in s]
                elif choice==1:
                    s=[sg(v,j,n) for v in s]
                else:
                    k=rng.choice([i for i in range(n) if i!=j])
                    s=[cn(v,j,k,n) for v in s]
            T=tree(rng,(1<<n)-1)
            W=extend(s,cuts(T),n)
            G=graph(W,n)
            for A in cuts(T):
                assert 2*len(basis([G[j]&~A for j in bits(A)]))==formrank(s,A,n)
            cnt+=phase_verify(G,T,n)
            tests+=1
    # Nonlaminar obstruction: all 15 extensions of XXXX, ZZZZ.
    s=[15,15<<4]
    L=complement_in(orth(s,4),s,4)
    sols=set()
    for a,b in combinations(range(1,16),2):
        x,y=lin(L,a),lin(L,b)
        if not sun(x,y,4):
            sols.add(tuple(sorted((a,b,a^b))))
    assert len(sols)==15
    p=[]
    for u in sols:
        C=s+[lin(L,u[0]),lin(L,u[1])]
        p.append((formrank(C,3,4),formrank(C,5,4)))
    assert all(a or b for a,b in p) and any(not a for a,b in p) and any(not b for a,b in p)
    print("PASS laminar groups=%d, tree phases=%d, crossing extensions=%d" %(tests,cnt,len(sols)))


if __name__=="__main__":
    main()
