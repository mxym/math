# Compare compressed suffix-span gcds with actual sparse gcds over a prime field.
import random
from collections import defaultdict

p=101
def add(x,y):
    return tuple((a+b)%p for a,b in zip(x,y))
def sub(x,y):
    return tuple((a-b)%p for a,b in zip(x,y))
def norm(x,y):
    return tuple(a*y%p for a in x)
def matvec(A,x):
    return tuple(sum(a*b for a,b in zip(row,x))%p for row in A)
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))%p
def ident(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]
def mm(A,B):
    return [[dot(row,col) for col in zip(*B)] for row in A]
def basis(V):
    src=[]
    piv={}
    for v in V:
        u=v
        while any(u):
            j=next(i for i,a in enumerate(u) if a)
            if j not in piv:
                src.append(v)
                piv[j]=norm(u,pow(u[j],-1,p))
                break
            u=sub(u,norm(piv[j],u[j]))
    return src
def comp(M,z,x):
    for a in reversed(z):
        x=matvec(M[a],x)
    return x
def pgcd(P,Q):
    def trim(P):
        P=list(P)
        while P and not P[-1]:
            P.pop()
        return P
    P,Q=trim(P),trim(Q)
    while Q:
        while len(P)>=len(Q):
            c=P[-1]*pow(Q[-1],-1,p)
            s=len(P)-len(Q)
            for j,q in enumerate(Q):
                P[s+j]=(P[s+j]-c*q)%p
            P=trim(P)
        P,Q=Q,P
    return norm(P,pow(P[-1],-1,p)) if P else ()
def gcd(seq):
    x=()
    for z in seq:
        x=pgcd(x,z)
    return x
def matrices(edges,n):
    A={a:[[0]*n for _ in range(n)] for a in ("","a","b")}
    for i,j,a,c in edges:
        A[a][i][j]=(A[a][i][j]+c)%p
    C=ident(n)
    for i in range(n-1,-1,-1):
        for j in range(i+1,n):
            for k in range(n):
                C[i][k]=(C[i][k]+A[""][i][j]*C[j][k])%p
    return C[0],{a:mm(A[a],C) for a in "ab"},[0]*(n-1)+[1]
def sparse(edges,n):
    X=[defaultdict(int) for _ in range(n)]
    X[0][""]=1
    for i,j,a,c in sorted(edges):
        for w,z in X[i].items():
            X[j][w+a]=(X[j][w+a]+c*z)%p
    return {w:x for w,x in X[-1].items() if x}
def random_graph(R):
    n=R.randint(3,8)
    edges=[(0,n-1,"",1)]
    for i in range(n):
        for j in range(i+1,n):
            if R.randrange(4)<2:
                edges.append((i,j,R.choice(("","a","b")),R.randrange(-3,4)))
    return edges,n
def product_graph(F):
    edges=[]
    t=0
    for w,c in F:
        m=len(w)
        edges.append((t,t+m,"",1))
        edges.extend((t+j,t+j+1,a,c if j==0 else 1) for j,a in enumerate(w))
        t+=m
    return edges,t+1
R=random.Random(1117293)
panels=cases=nontrivial=rows=words=0
for t in range(180):
    if t%3:
        edges,n=random_graph(R)
    else:
        F=[(R.choice(("a","aa","ab","b","ba","bab")),R.randrange(1,101))
           for _ in range(R.randrange(1,5))]
        edges,n=product_graph(F)
    P=sparse(edges,n)
    if not P.get(""):
        continue
    alpha,M,b=matrices(edges,n)
    for z,c in P.items():
        assert dot(alpha,comp(M,z,b))==c
    S=[basis([b])]
    for j in range(n):
        S.append(basis([matvec(M[a],v) for a in "ab" for v in S[-1]]))
    d=max(j for j,B in enumerate(S) if any(dot(alpha,v) for v in B))
    assert d==max(map(len,P))
    w=""
    while len(w)<d:
        w=next(w+a for a in "ab"
               if any(dot(alpha,comp(M,w+a,v)) for v in S[d-len(w)-1]))
    assert P[w]
    A=[tuple(b)]
    while True:
        B=basis(A+[matvec(M[a],x) for a in "ab" for x in A])
        if len(B)==len(A):
            break
        A=B
    for u in ("a","b","ab","ba","aab","baba"):
        D=d//len(u)
        T=defaultdict(lambda:[0]*(D+1))
        for z,c in P.items():
            j=0
            while z.startswith(u):
                z=z[len(u):]
                j+=1
            T[z][j]=c
        W=[]
        for j,a in enumerate(u):
            W.append(comp(M,u[:j],b))
            for a2 in "ab":
                if a2!=a:
                    W.extend(comp(M,u[:j]+a2,v) for v in A)
        W=basis(W)
        G=gcd([tuple(dot(alpha,comp(M,u*j,v)) for j in range(D+1)) for v in W])
        assert G==gcd(T.values())
        cases+=1
        nontrivial+=len(G)>1
        rows+=len(W)
    panels+=1
    words+=len(P)
print("acyclic panels / primitive-prefix span tests / nontrivial gcds:",panels,cases,nontrivial)
print("small span basis vectors / enumerated support terms:",rows,words)
print("PASS exact compressed basis and gcd comparisons")
