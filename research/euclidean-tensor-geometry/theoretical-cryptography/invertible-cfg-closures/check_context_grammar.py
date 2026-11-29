from itertools import product
from random import Random

def mm(a,b,n=2):
    return tuple(sum(a[i*n+k]*b[k*n+j] for k in range(n)) for i in range(n) for j in range(n))

I=(1,0,0,1)
R=(0,-1,1,0)
J=(1,0,0,-1)
P=[I]
for _ in range(3): P.append(mm(P[-1],R))
GROUP=tuple(P+[mm(x,J) for x in P])
M={(i,j): GROUP.index(mm(a,b)) for i,a in enumerate(GROUP) for j,b in enumerate(GROUP)}
act=lambda c,x:M[M[c[0],x],c[1]]
comp=lambda c,d:(M[c[0],d[0]],M[d[1],c[1]])

# Rules are (head, RHS): integers are variables; a terminal is ('a',group index).
def close(G,N,one,tval,mul,marker=None):
    sets=[set() for i in range(N)]
    if marker is not None:
        head,seed=marker
        sets[head].add(seed)
    change=True
    while change:
        change=False
        for j,rhs in G:
            old=len(sets[j]); temp={one}
            for a in rhs:
                aset=sets[a] if isinstance(a,int) else {tval(a[1])}
                temp={c for u,v in product(temp,aset) if (c:=mul(u,v)) is not None}
            sets[j].update(temp)
            change|=len(sets[j])!=old
    return sets

def tagged_mul(a,b):
    (u,v),(x,y)=a,b
    if v is None:
        return (M[u,x],y)
    if y is None:
        return (u,M[v,x])
    return None

def direct_contexts(G,N,start,ordinary):
    contexts=[set() for i in range(N)]
    contexts[start].add((0,0))
    change=True
    while change:
        change=False
        for A,rhs in G:
            for i,B in enumerate(rhs):
                if not isinstance(B,int): continue
                left,right={0},{0}
                for a in rhs[:i]:
                    left={M[x,y] for x,y in product(left,ordinary[a] if isinstance(a,int) else {a[1]})}
                for a in rhs[i+1:]:
                    right={M[x,y] for x,y in product(right,ordinary[a] if isinstance(a,int) else {a[1]})}
                new={comp(c,(u,v)) for c,u,v in product(contexts[A],left,right)}
                old=len(contexts[B]); contexts[B].update(new)
                change|=len(contexts[B])!=old
    return contexts[start]

def seed(G,N,start):
    sub=[(v,r) for v,r in G if v!=start and start not in r]
    small=close(sub,N,0,lambda x:x,lambda x,y:M[x,y])
    check=close(sub+[(v,r) for v,r in G if v==start and start not in r],
                N,0,lambda x:x,lambda x,y:M[x,y])
    assert all(small[v]==check[v] for v in range(N) if v!=start)
    return check[start]

def grow(contexts):
    sample=[(0,0)]
    H={(0,0)}
    updates=0
    while (outside:=sorted(contexts-H)):
        sample.append(outside[0])
        while True:
            bigger=H|{comp(h,c) for h,c in product(H,sample)}
            if bigger==H: break
            H=bigger
        assert H<=contexts and outside[0] in H
        # Every pair in a finite closed monoid of invertibles has inverse in it.
        assert all(any(comp(x,y)==(0,0)==comp(y,x) for y in H) for x in H)
        updates+=1
    assert H==contexts
    return updates

def cap(G,N,b):
    return close(G,N,(0,0),lambda x:(x,1),
                 lambda x,y:(M[x[0],y[0]],min(b,x[1]+y[1])))

def rand_rule(r,N):
    j=r.randrange(N)
    n=r.randrange(4)
    return j,tuple(r.choice([r.randrange(N),("a",r.randrange(8))]) for _ in range(n))

r=Random(734751)
cases=[
    (1,[(0,(("a",1),0,("a",4))),(0,(0,0)),(0,())]),
    (2,[(0,(("a",2),1,("a",7))),(1,(("a",4),1,("a",2))),(1,(("a",3),))]),
    (2,[(0,(1,1)),(1,(("a",5),))]),
    (1,[(0,(0,0))]),
]
for N in [1,2,3,4]:
    for _ in range(25):
        cases.append((N,[rand_rule(r,N) for _ in range(r.randrange(2,4+4*N))]))
contexts_total=updates=comparisons=0
for N,G in cases:
    ordinary=close(G,N,0,lambda x:x,lambda x,y:M[x,y])
    for A in range(N):
        marked=close(G,N,(0,None),lambda x:(x,None),tagged_mul,marker=(A,(0,0)))
        C={(u,v) for u,v in marked[A] if v is not None}
        assert C==direct_contexts(G,N,A,ordinary)
        assert {act(c,x) for c,x in product(C,seed(G,N,A))}==ordinary[A]
        updates+=grow(C)
        contexts_total+=len(C)
        for c,d in product(C,repeat=2):
            assert comp(c,d) in C
            l,t=GROUP[c[0]],GROUP[c[1]]
            L,T=GROUP[d[0]],GROUP[d[1]]
            # Probe every entry of the contextual operator, not just reachable matrices.
            for i in range(4):
                a=tuple(int(j==i) for j in range(4))
                assert mm(mm(l,mm(mm(L,a),T)),t)==mm(mm(mm(l,L),a),mm(T,t))
                comparisons+=1

# CNF pump tests compare exact saturated-length grammars at distinct lengths.
pump_cases=[
 (1,[(0,(0,0)),(0,(("a",1),))]),
 (3,[(0,(1,2)),(1,(("a",1),)),(2,(1,2)),(2,(("a",4),))]),
 (2,[(0,(1,1)),(1,(("a",2),))]),
 (3,[(0,(1,2)),(1,(("a",1),)),(2,(2,2)),(2,(("a",5),))]),
]
for N in [1,2,3]:
    for _ in range(20):
        G=[(j,(("a",r.randrange(8)),)) for j in range(N) if r.randrange(3)]
        G += [(r.randrange(N),(r.randrange(N),r.randrange(N))) for _ in range(2*N)]
        pump_cases.append((N,G))
nonempty=0
for N,G in pump_cases:
    b=2**N
    low={x for x,k in cap(G,N,b)[0] if k==b}
    high={x for x,k in cap(G,N,3*b+1)[0] if k==3*b+1}
    assert low==high
    nonempty+=bool(high)
print("Grammar panels / context pairs / exact closure increases / matrix-unit checks:",len(cases),contexts_total,updates,comparisons)
print("Tail pumping panels / nonempty tail panels:",len(pump_cases),nonempty)
