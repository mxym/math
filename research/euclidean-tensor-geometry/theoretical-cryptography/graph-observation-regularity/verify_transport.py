"""Exact finite fixtures for path compression; not a general decision algorithm."""
from collections import deque
from fractions import Fraction as F
from itertools import product

def eye(n):
    return tuple(tuple(F(i == j) for j in range(n)) for i in range(n))

def mm(A,B):
    return tuple(tuple(sum(a*b for a,b in zip(r,c)) for c in zip(*B)) for r in A)

def mv(A,v):
    return tuple(sum(a*b for a,b in zip(r,v)) for r in A)

def rr(rows,n):
    a=[list(map(F,r)) for r in rows]
    piv=[]
    for j in range(n):
        k=next((k for k in range(len(piv),len(a)) if a[k][j]),None)
        if k is None: continue
        i=len(piv);a[i],a[k]=a[k],a[i]
        q=a[i][j];a[i]=[x/q for x in a[i]]
        for k in range(len(a)):
            if k!=i and a[k][j]:
                q=a[k][j];a[k]=[x-q*y for x,y in zip(a[k],a[i])]
        piv.append(j)
    return tuple(map(tuple,a[:len(piv)])),piv

def inv(A):
    n=len(A)
    R,piv=rr(tuple(a+b for a,b in zip(A,eye(n))),2*n)
    assert piv==list(range(n))
    return tuple(r[n:] for r in R)

def basis_kernel(W,n):
    R,piv=rr(W,n)
    return tuple(tuple((F(j==k) if j not in piv else -R[piv.index(j)][k])
                       for j in range(n)) for k in range(n) if k not in piv)

def create(n,rows,edges):
    return {i:tuple(tuple(map(F,r)) for r in A) for i,(_,_,A) in enumerate(edges)}

def check(n,N,edges,final,expected_active,depth,finite):
    A=create(n,final,edges);Ai={i:inv(a) for i,a in A.items()}
    edges=[(u,v) for u,v,_ in edges]
    E=[]
    for i,j in product(range(n),repeat=2):
        E.append(tuple(tuple(F((a,b)==(i,j)) for b in range(n)) for a in range(n)))
    rev={v:[i for i,(_,w) in enumerate(edges) if w==v] for v in range(N)}
    nxt={u:[i for i,(w,_) in enumerate(edges) if w==u] for u in range(N)}
    def cons(W):
        return [tuple(l[i]*z[j] for i,j in product(range(n),repeat=2))
                for l in W for z in basis_kernel(W,n)]
    def plus(u,p,v):
        return (tuple(sum(x*y for x,y in zip(v,[z for r in mm(mm(A[u],e),Ai[u]) for z in r])) for e in E),p)
    Q=deque();B=[[] for _ in range(N)];path=[[] for _ in range(N)]
    def add(u,l,w):
        r=rr(B[u]+[l],n*n)[0]
        if len(r)>len(B[u]):
            B[u]=list(r);path[u].append(w);Q.append((u,l,w))
    for f,W in final.items():
        for l in cons(W):add(f,l,((),f))
    while Q:
        v,l,(w,f)=Q.popleft()
        for i in rev[v]:
            u,_=edges[i];a,ww=plus(i,((i,)+w,f),l);add(u,a,ww)
    kernel=[set() for _ in range(N)]
    for f,W in final.items():kernel[f].add(rr(W,n)[0])
    lens=[];rounds=0
    for _ in range(depth):
        K2=[set(t) for t in kernel]
        for i,(u,v) in enumerate(edges):
            K2[u].update(rr(mm(W,A[i]),n)[0] for W in kernel[v])
        rounds+=1
        lens.append([len(k) for k in K2])
        if K2==kernel:break
        kernel=K2
    assert (rounds<depth)==finite
    for u in range(N):
        direct=rr([l for W in kernel[u] for l in cons(W)],n*n)[0]
        assert tuple(B[u])==direct
        cert=[]
        for w,f in path[u]:
            P=eye(n);v=u
            for i in w:
                assert edges[i][0]==v
                P=mm(A[i],P);v=edges[i][1]
            assert v==f and len(w)<=N*n*n
            W=rr(mm(final[f],P),n)[0];assert W in kernel[u]
            cert.extend(cons(W))
        assert rr(cert,n*n)[0]==direct
    def reachable(u):
        S={u};Q=[u]
        while Q:
            for i in nxt[Q.pop()]:
                v=edges[i][1]
                if v not in S:S.add(v);Q.append(v)
        return S
    succ=[reachable(u) for u in range(N)]
    active=set().union(*(S for u,S in enumerate(succ) if any(u in succ[edges[i][1]] for i in nxt[u])))
    assert active==set(expected_active)
    # Actual loop labels and normalized generators agree, verified using independent connector words.
    comparisons=0
    for r in sorted(active):
        C={u for u in succ[r] if r in succ[u]}
        def choose(u,v):
            Q=deque([(u,eye(n))]);seen={u}
            while Q:
                w,P=Q.popleft()
                if w==v:return P
                for i in nxt[w]:
                    a=edges[i][1]
                    if a in C and a not in seen:
                        seen.add(a);Q.append((a,mm(A[i],P)))
            raise AssertionError("path")
        P={u:choose(r,u) for u in C};Q={u:choose(u,r) for u in C}
        for i,(u,v) in enumerate(edges):
            if u in C and v in C:
                g=mm(mm(inv(P[v]),A[i]),P[u])
                assert g==mm(inv(mm(Q[v],P[v])),mm(mm(Q[v],A[i]),P[u]))
                comparisons+=1
    return sum(len(x) for x in B),sum(map(len,kernel)),comparisons,rounds

I=((1,0),(0,1));R=((0,-4),(4,0));S=((2,0),(0,-2));H=((4,4),(0,4))
edges=[(0,1,I),(1,2,I),(2,1,R),(1,1,S),(2,3,I),(3,3,((2,0),(0,2))),(3,4,I)]
panels=[check(2,5,edges,{2:((1,0),),4:((1,1),)},[1,2,3,4],12,True)]
edges[3]=(1,1,H)
panels.append(check(2,5,edges,{2:((1,0),),4:((1,1),)},[1,2,3,4],8,False))
panels.append(check(2,3,[(0,1,I),(1,2,H)],{1:((1,0),),2:((1,1),)},[],8,True))
P=((0,2,0),(0,0,2),(2,0,0));Q=((2,0,0),(0,-2,0),(0,0,2));J=eye(3)
panels.append(check(3,4,[(0,1,J),(1,1,P),(1,1,Q),(1,2,J),(2,3,J),(3,2,P)],
                    {1:((0,1,0),(0,0,1)),3:((1,1,1),)},[1,2,3],14,True))
print("compression/actual sampled kernels/loop label identities/rounds by panel:",panels)
