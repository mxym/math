#!/usr/bin/env python3
"""Exact finite checks for the flow/Steiner and rooted-ball criteria."""
from collections import deque
from itertools import combinations, product
from math import gcd
from fractions import Fraction

def add(x,y):
    return tuple(a+b for a,b in zip(x,y))

def scale(s,x):
    return tuple(s*a for a in x)

def rank_mod(A,p,b):
    A=[list(x) for x in A]; r=0
    for j in range(b):
        inds=[i for i in range(r,len(A)) if A[i][j]%p]
        if not inds:
            continue
        h=inds[0]; A[r],A[h]=A[h],A[r]
        inv=pow(A[r][j]%p,-1,p)
        A[r]=[(a*inv)%p for a in A[r]]
        for h in range(r+1,len(A)):
            c=A[h][j]
            A[h]=[(a-c*z)%p for a,z in zip(A[h],A[r])]
        r+=1
    return r

def component(root,edges):
    cc={root}
    while True:
        nxt=cc|{v for u,v in edges if u in cc}|{u for u,v in edges if v in cc}
        if nxt==cc:
            return cc
        cc=nxt

def prepare(V,edges):
    tree=[]; chord=[]
    for e,(u,v) in enumerate(edges):
        if v in component(u,[edges[h] for h in tree]):
            chord.append(e)
        else:
            tree.append(e)
    b=len(chord); ZERO=(0,)*b
    adj=[[] for _ in range(V)]
    for e,(u,v) in enumerate(edges):
        dv=tuple(int(c==e) for c in chord)
        adj[u].append((2*e,v,dv))
        adj[v].append((2*e+1,u,scale(-1,dv)))
    cycles=[]
    for e in chord:
        u,v=edges[e]
        prev={v:None}; todo=[v]
        for w in todo:
            for a,(h,l) in enumerate(edges):
                if a in tree and w in (h,l):
                    x=l if w==h else h
                    if x not in prev:
                        prev[x]=(w,a,1 if w==h else -1)
                        todo.append(x)
        vec=[0]*len(edges); vec[e]=1
        while u!=v:
            w,a,s=prev[u]; vec[a]=s; u=w
        cycles.append(tuple(vec))
    return b,ZERO,adj,cycles

def steiner_cost(root,flow,edges):
    S=[i for i,f in enumerate(flow) if f]
    T=[i for i,f in enumerate(flow) if not f]
    wanted={v for i in S for v in edges[i]}
    for k in range(len(T)+1):
        for I in combinations(T,k):
            if wanted <= component(root,[edges[i] for i in tuple(S)+I]):
                return k
    raise AssertionError('connected fixture required')

def bfs(root,ZERO,adj,r,A=None,p=None):
    start=(root,ZERO) if A is None else (root,(0,)*len(A))
    def transform(dv):
        return dv if A is None else tuple(sum(a*x for a,x in zip(row,dv))%p for row in A)
    links=[[(edge,v,transform(dv)) for edge,v,dv in row] for row in adj]
    def shift(z,u):
        return add(z,u) if A is None else tuple((x+y)%p for x,y in zip(z,u))
    dist={start:0}; todo=deque([start])
    while todo:
        x=todo.popleft(); v,z=x
        if dist[x]==r:
            continue
        for _,w,u in links[v]:
            y=(w,shift(z,u))
            if y not in dist:
                dist[y]=dist[x]+1
                todo.append(y)
    return dist,links,shift

def vertices_edges(dist,links,shift,r):
    S={x for x,d_ in dist.items() if d_<=r}
    nr=sum((w,shift(z,dv)) in S for v,z in S for _,w,dv in links[v])
    return len(S),nr   # oriented incidences distinguish all labeled parallel edges

def bezout_rank_tests(b,s,p,S):
    Aseq=[A for rows in product(range(p),repeat=b*s) if rank_mod(A:=tuple(rows[i*b:(i+1)*b] for i in range(s)),p,b)==s]
    total=len(Aseq)
    m=len(S)
    nums=[sum(all(all(sum(x*y for x,y in zip(v,row))%p==0 for row in A) for v in subset) for A in Aseq)
          for subset in (tuple(S[i] for i in range(m) if mask>>i&1) for mask in range(1,1<<m))]
    dists=[rank_mod(tuple(S[i] for i in range(m) if mask>>i&1),p,b) for mask in range(1,1<<m)]
    def qbin(n,k):
        if not 0<=k<=n:
            return 0
        a=b=1
        for j in range(k):
            a*=p**n-p**j; b*=p**k-p**j
        return a//b
    for u,d in zip(nums,dists):
        assert Fraction(u,total)==Fraction(qbin(b-d,b-s-d),qbin(b,b-s))
    incl=sum((-1)**(mask.bit_count()+1)*nums[mask-1] for mask in range(1,1<<m))
    brute=sum(any(all(sum(x*y for x,y in zip(v,row))%p==0 for row in A) for v in S) for A in Aseq)
    assert incl==brute
    return len(nums)

def run_fixture(V,edges,roots,mods):
    b,ZERO,adj,cycles=prepare(V,edges)
    equal=total=arr=0
    rrmax=4
    for root in roots:
        candidates={}
        maxlen=2*rrmax+1
        for z in product(range(-maxlen,maxlen+1),repeat=b):
            if not any(z):
                continue
            f=tuple(sum(a*C[e] for a,C in zip(z,cycles)) for e in range(len(edges)))
            N=sum(abs(x) for x in f)
            if N<=maxlen:
                candidates[z]=N+2*steiner_cost(root,f,edges)
        # Independent distances on the maximal Abelian cover, with a few extra lengths.
        cutoff=max(candidates.values(),default=maxlen)
        raw,links,shift=bfs(root,ZERO,adj,cutoff)
        for z,d in candidates.items():
            assert raw[(root,z)]==d
            equal+=1
        B=[vertices_edges(raw,links,shift,r) for r in range(rrmax+1)]
        for s,p in mods:
            for rows in product(range(p),repeat=b*s):
                A=tuple(rows[i*b:(i+1)*b] for i in range(s))
                if rank_mod(A,p,b)!=s:
                    continue
                first=min((d for z,d in candidates.items() if all(sum(x*y for x,y in zip(z,row))%p==0 for row in A)),
                          default=maxlen+1)
                W,links2,shift2=bfs(root,ZERO,adj,rrmax,A=A,p=p)
                for r in range(rrmax+1):
                    exp=first>2*r+1
                    got=vertices_edges(W,links2,shift2,r)==B[r]
                    assert exp==got,(V,edges,root,s,p,first,r,A)
                    total+=1
            S=[z for z,d in candidates.items() if d<=5 and gcd(*z)==1 and next(a for a in z if a)!=abs(next(a for a in z if a))]
            arr+=bezout_rank_tests(b,s,p,S[:5])
    return equal,total,arr

if __name__=='__main__':
    # Three internally disjoint paths of lengths 1,2,3; Betti 2.
    a=(5,((0,1),(0,2),(2,1),(0,3),(3,4),(4,1)),(0,3),((1,3),(1,5)))
    # Two triangles connected by a length-2 bridge; Betti 2 with Steiner surcharges.
    b=(7,((0,1),(1,2),(2,0),(2,3),(3,4),(4,5),(5,6),(6,4)),(0,3,5),((1,3),(1,5)))
    # Bridge and loops + parallel edges, Betti 3; both cyclic and rank-2 deck targets.
    c=(3,((0,1),(1,2),(0,0),(2,2),(0,1)),(0,1,2),((1,3),(2,3)))
    print('PASS exact Steiner distance / labeled ball radii / fixed-subspace terms:',
          [run_fixture(*x) for x in (a,b,c)],flush=True)
