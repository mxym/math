#!/usr/bin/env python3
"""Exact cubic lift, girth, and Fourier-sector moment tests."""
from collections import defaultdict, deque
from fractions import Fraction as F
from itertools import permutations
from math import ceil, cos, fsum, pi, sqrt
from random import Random
if not __debug__:
    raise RuntimeError("Run without -O")
R=Random(32017)

def wire(g):return g[0]
def h(j,N):return j,False,(1,)*N
def inverse(g):j,s,d=g;return j,not s,d

def pad(seq,spares,N):
    new=[]
    for j,g in enumerate(seq):
        new.append(g)
        z=wire(g)
        if z==wire(seq[(j+1)%len(seq)]):
            a,b=[u for u in spares if u!=z][:2]
            new.extend(h(x,N) for x in (a,b,a,b))
    assert all(wire(new[j])!=wire(new[(j+1)%len(new)]) for j in range(len(new)))
    x,y=wire(new[-1]),wire(new[0])
    if len(new)%4==2:
        a,b,c=next((a,b,c) for a,b,c in permutations(spares) if a!=x and c!=y)
        new.extend(h(z,N) for z in (a,b,c,a,b,c))
    t=max(8,1<<(len(new)-1).bit_length())
    assert (t-len(new))%4==0
    if len(new)<t:
        x=wire(new[-1])
        a,b=next((a,b) for a,b in permutations(spares,2) if a!=x and b!=y)
        new.extend(h(z,N) for z in (a,b,a,b)*((t-len(new))//4))
    assert len(new)==t and all(wire(new[j])!=wire(new[(j+1)%t]) for j in range(t))
    return new

def outs(g,x):
    j,after,d=g
    for y in (x,x^(1<<j)):
        s=(-1 if (x>>j&1) and (y>>j&1) else 1)*d[y if after else x]
        yield y,s

def centered(a,N):
    x=[1]+[0]*(N-1)
    for g in a:
        y=[0]*N
        for i,u in enumerate(x):
            for j,s in outs(g,i):
                y[j]+=s*u
        x=y
    assert sum(u*u for u in x)==2**len(a)
    return x

def graphs(gates,N):
    T=len(gates)
    J=[{} for _ in range(2*T*N)]
    K=[{} for _ in range(4*T*N)]
    def edge(a,b,w):
        assert a!=b and b not in J[a]
        J[a][b]=J[b][a]=w
        for bit in (0,1):
            A=2*a+bit;B=2*b+(bit^(w<0))
            assert A!=B and B not in K[A]
            K[A][B]=K[B][A]=1
    def lab(t,x,d):return 2*(t*N+x)+d
    for t,G in enumerate(gates):
        for z in range(N):
            a=lab(t,z,1)
            edge(a,lab(t,z,0),1)
            for y,w in outs(G,z):
                edge(a,lab((t+1)%T,y,0),w)
    assert all(len(a)==3 for a in J+K)
    assert all((a//2%2)!=(b//2%2) for a,row in enumerate(K) for b in row)
    visit={0};q=[0]
    while q:
        a=q.pop()
        for b in K[a]:
            if b not in visit:
                visit.add(b);q.append(b)
    assert len(visit)==len(K)
    # Every cycle of length 4 or 6 would show a non-tree edge within
    # distance three when searching from one of its vertices.
    for root in range(len(K)):
        pred={root:-1};dist={root:0};q=deque([root])
        while q:
            a=q.popleft()
            for b in K[a]:
                if b not in pred:
                    if dist[a]<3:
                        pred[b]=a;dist[b]=dist[a]+1;q.append(b)
                elif pred[a]!=b and pred[b]!=a:
                    assert dist[a]+dist[b]+1>=8
    return J,K

def walk(J,m):
    v={0:1};ans=[1]
    for i in range(m):
        w=defaultdict(int)
        for a,x in v.items():
            if x:
                for b,s in J[a].items():w[b]+=s*x
        v=w;ans.append(v[0])
    return ans
def line(active):
    T=len(active);J=[{} for _ in range(2*T)]
    for j,on in enumerate(active):
        J[2*j][2*j+1]=J[2*j+1][2*j]=1
        if on:
            u=2*j+1;v=2*((j+1)%T)
            J[u][v]=J[v][u]=2
    return J

def patterns(wires):
    T=len(wires)
    # All present, then ordered cuts delimiting the source component.
    yield F(1,2**len(set(wires))),[1]*T
    for a in range(T):
        for b in range(T):
            ln=(b-a)%T or T
            arc={(a+1+i)%T for i in range(ln)}
            if 0 not in arc:continue
            mid=arc-{b}
            on={wires[j] for j in mid}
            off={wires[a],wires[b]}
            if on&off:continue
            yield F(1,2**len(on|off)),[int(j in mid) for j in range(T)]

def even_enum(wires,q,m):
    T=len(wires)
    accum=[F(0)]*(m+1)
    for state in range(1<<q):
        a=[1-((state>>j)&1) for j in wires]
        for j,x in enumerate(walk(line(a),m)):
            accum[j]+=F(x,1<<q)
    ans=[F(0)]*(m+1);weight=0
    for w,a in patterns(wires):
        weight+=w
        for j,x in enumerate(walk(line(a),m)):
            ans[j]+=x*w
    assert weight==1 and ans==accum
    return ans

def oddmom(T,chi,m):
    C={0:(1,0)};ans=[F(1)]
    for j in range(1,m//2+1):
        D=defaultdict(lambda:(0,0))
        for k,(a,b) in C.items():
            for l,x,y in ((k,3*a,3*b),(k-1,2*b,a),(k+1,2*b,a)):
                u,v=D[l];D[l]=(u+x,v+y)
        C=D;total=0
        for k,(a,b) in C.items():
            if not k%T:
                assert b==0
                total+=a*(chi if (k//T)%2 else 1)
        ans.extend((F(0),total))
    return ans

graphs_n=cont=moment=0
for _ in range(7):
    q=R.choice((4,5));N=1<<q
    sp=tuple(range(q-3,q))
    B=[h(w,N) for w in tuple(range(q))*2]
    if _%3==0:B.extend((h(0,N),h(0,N)))
    for j in range(R.randint(1,4)):
        B.append((R.randrange(q),bool(R.randrange(2)),tuple(R.choice((-1,1)) for v in range(N))))
    yy=centered(B,N)
    out=R.randrange(q-3)
    ref=tuple(1 if (v>>out)&1 else -1 for v in range(N))
    chi=F(sum(r*u*u for r,u in zip(ref,yy)),2**len(B))
    base=[]
    for f in (1,-1):
        C=B+[(sp[0],False,tuple(f*x for x in ref)),h(sp[0],N)]+[inverse(g) for g in B[::-1]]
        base.append(pad(C,sp,N))
    assert [wire(g) for g in base[0]]==[wire(g) for g in base[1]]
    T=len(base[0]);M=2*T+8
    U=even_enum([wire(g) for g in base[0]],q,M)
    for f,C in zip((1,-1),base):
        J,K=graphs(C,N)
        W=walk(J,M)
        E=walk([{i:abs(j) for i,j in row.items()} for row in J],M)
        assert U==E
        assert W==oddmom(T,f*chi,M)
        assert walk(K,M)==[(a+b)//2 for a,b in zip(W,E)]
        assert all((a+b)%2==0 for a,b in zip(W,E))
        graphs_n+=1
        moment+=M+1
        cont+=sum(1 for _ in patterns([wire(g) for g in C]))

samples=[]
for T in (32,64,128,256,512,1024,2048,4096,8192,16384):
    t=2*pi*round(T/(2*pi))
    g=[]
    for b in (0,1):
        g.append(fsum(cos(t*sqrt(3+2*sqrt(2)*cos((2*k+b)*pi/T))) for k in range(T))/T)
    d,m=g[0]-g[1],(g[0]+g[1])/2
    samples.append((round(T**(1/3)*d,6),round(sqrt(T)*m,6)))
    assert d>0 and abs(t-T)<=pi
print("PASS",graphs_n,"cubic girth-eight lifts;",moment,"exact moments;",
      cont,"classical cut components; turning-point diagnostics",samples)
