# Compare homogeneous tensor-module gcd coordinates through compressed automata.
from collections import defaultdict
import random

p=127
alphabet=("a","b")
def plus(X,Y,sgn=1):
    Z=defaultdict(int,X)
    for k,v in Y.items():
        Z[k]=(Z[k]+sgn*v)%p
    return {k:v for k,v in Z.items() if v}
def prod(X,Y):
    Z=defaultdict(int)
    for x,a in X.items():
        for y,b in Y.items():
            Z[x+y]=(Z[x+y]+a*b)%p
    return {k:v for k,v in Z.items() if v}
def tup(X,n):
    return tuple(X.get(i,0) for i in range(n))
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))%p
def rowmul(R,M):
    Z=defaultdict(int)
    for i,x in enumerate(R):
        for j,y in M[i].items():
            Z[j]=(Z[j]+x*y)%p
    return tup(Z,len(R))
def matcol(M,V):
    return tuple(sum(x*V[j] for j,x in R.items())%p for R in M)
def colword(M,w,v):
    for a in w[::-1]:
        v=matcol(M[a],v)
    return v
def basis(L):
    B={}
    out=[]
    for x in L:
        y=x
        while any(y):
            j=next(i for i,t in enumerate(y) if t)
            if j not in B:
                B[j]=tuple(v*pow(y[j],-1,p)%p for v in y)
                out.append(x)
                break
            y=tuple((u-y[j]*v)%p for u,v in zip(y,B[j]))
    return out
def raw(P):
    # A trie with terminal column; no table lookups in subsequent matrix operations.
    idx={"":0}
    for w in P:
        for j in range(1,len(w)+1):
            if w[:j] not in idx:
                idx[w[:j]]=len(idx)
    n=len(idx)
    M={a:[{} for i in range(n)] for a in alphabet}
    for w,i in idx.items():
        if w:
            M[w[-1]][idx[w[:-1]]][i]=1
    return ((1,)+(0,)*(n-1),M,tup({idx[w]:x for w,x in P.items()},n))
def product_rep(A,B):
    a,M,b=A
    c,N,d=B
    m,n=len(a),len(c)
    # Concatenate via the single empty bridge b*c.
    a2=a+tuple(dot(a,b)*v%p for v in c)
    db={}
    for k in alphabet:
        V=[]
        for i,row in enumerate(M[k]):
            l=sum(x*b[j] for j,x in row.items())%p
            V.append({**row,**{m+j:l*v%p for j,v in enumerate(c) if l*v%p}})
        V.extend({m+j:v for j,v in row.items()} for row in N[k])
        db[k]=V
    return (a2,db,(0,)*m+d)
def stack(L):
    offsets=[]
    n=0
    M={a:[] for a in alphabet}
    beta=()
    for a,T,b in L:
        offsets.append(n)
        beta+=b
        for j in alphabet:
            M[j].extend({n+k:v for k,v in row.items()} for row in T[j])
        n+=len(a)
    rows=[(0,)*o+a+(0,)*(n-o-len(a)) for (a,T,b),o in zip(L,offsets)]
    return rows,M,beta
def gcd(a,b):
    def trim(a):
        a=list(a)
        while a and a[-1]==0:
            a.pop()
        return a
    a,b=trim(a),trim(b)
    while b:
        while len(a)>=len(b):
            k=len(a)-len(b)
            c=a[-1]*pow(b[-1],-1,p)%p
            for j,x in enumerate(b):
                a[k+j]=(a[k+j]-c*x)%p
            a=trim(a)
        a,b=b,a
    return tuple(x*pow(a[-1],-1,p)%p for x in a) if a else ()
def allgcd(L):
    a=()
    for b in L:
        a=gcd(a,b)
    return a
def test(P,U):
    a,M,b=raw(P)
    u=min(U)
    s=len(u)
    c=U[u]
    lim=max(map(len,P))//s
    x=P
    d=a
    reps=[]
    obs=defaultdict(lambda:[0]*(lim+1))
    for j in range(lim+1):
        y={z[s:]:v*pow(c,-1,p)%p for z,v in x.items() if z.startswith(u)}
        r=plus(x,prod(U,y),-1)
        for z,v in r.items():
            assert not z.startswith(u)
            obs[z][j]=v
        x=y
        D=d
        for k in u:
            d=rowmul(d,M[k])
        d=tuple(z*pow(c,-1,p)%p for z in d)
        j2=product_rep(raw(U),(d,M,b))
        reps.extend([(D,M,b),(tuple((-z)%p for z in j2[0]),j2[1],j2[2])])
    R,M,b=stack(reps)
    def image(v):
        return tuple((dot(R[i],v)+dot(R[i+1],v))%p for i in range(0,len(R),2))
    for w,y in obs.items():
        assert image(colword(M,w,b))==tuple(y)
    B=basis([b])
    while True:
        nextB=basis(B+[matcol(M[a],v) for a in alphabet for v in B])
        if len(nextB)==len(B):
            break
        B=nextB
    G=allgcd(image(v) for v in B)
    assert G==allgcd(obs.values())
    return len(B),len(obs),len(G)>1

R=random.Random(3708573)
tally=[0,0,0]
U=({"aa":2,"bb":5},{"ab":2,"ba":3},{"a":1,"b":2},{"aab":1,"bba":3})
for j in range(108):
    A=U[j%len(U)]
    w={R.choice(("","a","b","ba","bb","ab")):R.randrange(1,20) for i in range(4)}
    w[""]=1
    if j%3==0:
        P=w
    elif j%3==1:
        P=prod(plus({"":1},A),w)
    else:
        P=prod(plus({"":1},prod(A,A)),w)
    for i,a in enumerate(test(P,A)):
        tally[i]+=a
print("tensor module panels / compressed basis vectors / sparse classes / nontrivial gcds:",108,*tally)
print("PASS exact contraction-coordinate gcd")
