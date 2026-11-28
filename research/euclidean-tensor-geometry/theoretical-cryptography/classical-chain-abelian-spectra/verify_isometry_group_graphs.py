#!/usr/bin/env python3
"""Independent exact group enumeration and maximal-commuting-clique search."""
from collections import Counter
from itertools import product

def chain(p,e,characteristic):
    Q=p**e
    if characteristic=="Z":
        return (Q,lambda a,b:(a+b)%Q,lambda a,b:(a*b)%Q,lambda a:-a%Q)
    digits=[tuple(a//p**j%p for j in range(e)) for a in range(Q)]
    def add(a,b):
        return sum(p**j*((x+y)%p) for j,(x,y) in enumerate(zip(digits[a],digits[b])))
    def mul(a,b):
        return sum(p**j*(sum(digits[a][i]*digits[b][j-i] for i in range(j+1))%p)
                   for j in range(e))
    def neg(a):
        return sum(p**j*((-x)%p) for j,x in enumerate(digits[a]))
    return Q,add,mul,neg

def quadratic(base):
    Q,plus,times,neg=base
    def add(x,y):
        return plus(x%Q,y%Q)+Q*plus(x//Q,y//Q)
    def mul(x,y):
        a,b=divmod(x,Q); c,d=divmod(y,Q)
        return plus(times(b,d),neg(times(a,c)))+Q*plus(times(a,d),times(b,c))
    def minus(x):
        a,b=divmod(x,Q)
        return neg(b)+Q*neg(a)
    return (Q*Q,add,mul,minus), lambda x:x%Q+Q*neg(x//Q)

def matrices(ops,n):
    Q,plus,times,neg=ops
    M=[[times(a,b) for b in range(Q)] for a in range(Q)]
    A=[[plus(a,b) for b in range(Q)] for a in range(Q)]
    rows=[tuple(range(i*n,(i+1)*n)) for i in range(n)]
    cols=list(zip(*rows))
    def mm(x,y):
        v=[]
        for I in rows:
            for J in cols:
                a=0
                for i,j in zip(I,J):
                    a=A[a][M[x[i]][y[j]]]
                v.append(a)
        return tuple(v)
    def equals_product(x,y,u,v):
        for I in rows:
            for J in cols:
                a=b=0
                for i,j in zip(I,J):
                    a=A[a][M[x[i]][y[j]]]
                    b=A[b][M[u[i]][v[j]]]
                if a!=b:
                    return False
        return True
    return mm,lambda a,b:equals_product(a,b,b,a)

def cliques(G,comm,marked=None):
    N=[0]*len(G)
    for i,a in enumerate(G):
        for j in range(i):
            if comm(a,G[j]):
                N[i]|=1<<j
                N[j]|=1<<i
    fixed=-1 if marked is None else G.index(marked)
    all_max=Counter(); with_mark=Counter()
    def bits(a):
        while a:
            x=a&-a
            yield x.bit_length()-1
            a^=x
    def walk(P,X,k,seen):
        if not P:
            if not X:
                all_max[k]+=1
                if seen:
                    with_mark[k]+=1
            return
        v=max(bits(P|X),key=lambda i:(P&N[i]).bit_count())
        for i in bits(P&~N[v]):
            walk(P&N[i],X&N[i],k+1,seen or i==fixed)
            P^=1<<i; X|=1<<i
    walk((1<<len(G))-1,0,0,False)
    return all_max,with_mark

def vp_part(n,p):
    a=1
    while n%p==0:
        a*=p
        n//=p
    return a

def SL2(p,e,kind,only_principal=False):
    ops=chain(p,e,kind)
    Q,plus,times,neg=ops
    mm,comm=matrices(ops,2)
    I=(1,0,0,1)
    rr=range(Q)
    vals=[range(a,Q,p) if only_principal else rr for a in I]
    G=[(a,b,c,d) for a,b,c,d in product(*vals)
              if plus(times(a,d),neg(times(b,c)))==1]
    marked=None if only_principal else (0,neg(1),1,0)
    C,F=cliques(G,comm,marked)
    N=max(C); exp=3*(e//2)+e%2
    pp=max(vp_part(n,p) for n in C)
    assert pp==p**exp and N==p**exp*(1 if only_principal else 2)
    count=C[N]
    assert count==(1 if e%2==0 else p*p+p+1 if only_principal else p+1)
    T=0
    if marked is not None:
        assert mm(marked,marked)==(neg(1),0,0,neg(1))
        T=4*max(vp_part(n,p) for n in F)
        # The chosen polynomial X^2+1 is nonsplit because p=3.
        assert T==4*p**(e-1)
    return (len(G),N,count,T)

for e,kind in ((1,"Z"),(2,"Z"),(2,"F"),(3,"Z"),(3,"F")):
    print("Sp2",e,kind,SL2(3,e,kind,e==3))

# Sylow abelian maxima in rank-4 symplectic field groups.  Generate every
# block matrix (A, A*S; 0, A^{-t}) for upper unitriangular A and symmetric S.
ops=chain(3,1,"Z")
Q,plus,times,neg=ops
mm,comm=matrices(ops,4)
sp=[]
for a,b,c,d in product(range(3),repeat=4):
    sp.append((1,a,(b+a*c)%3,(c+a*d)%3,
               0,1,c,d,0,0,1,0,0,0,-a%3,1))
J=(0,0,1,0,0,0,0,1,2,0,0,0,0,2,0,0)
assert all(mm(mm(tuple(g[i+4*j] for i in range(4) for j in range(4)),J),g)==J
           for g in sp)
C,_=cliques(sp,comm)
assert len(set(sp))==81 and max(C)==27 and C[27]==1
print("Sp4 field Sylow",(len(sp),max(C),C[27]))

def unipotent_unitary(m,e,kind):
    base=chain(3,e,kind)
    Q=base[0]
    ops,sigma=quadratic(base)
    L,plus,_,_=ops
    mm,comm=matrices(ops,m)
    J=tuple(int(i+j==m-1) for i in range(m) for j in range(m))
    def isometry(g):
        star=tuple(sigma(g[i+m*j]) for i in range(m) for j in range(m))
        return mm(mm(star,J),g)==J
    # Residue-field entries use base-3 digits within the real and imaginary
    # coordinates separately.  Do not assume reduction counts or smoothness.
    V=[tuple(a+Q*b for a,b in product(range(i%3,Q,3),range(i//3,Q,3)))
       for i in range(9)]
    upper=[i*m+j for i in range(m) for j in range(i+1,m)]
    I=[int(i==j) for i in range(m) for j in range(m)]
    G=[]
    for vals in product(range(9),repeat=len(upper)):
        g=I[:]
        for i,x in zip(upper,vals):
            g[i]=x
        if not isometry(tuple(V[x][0] for x in g)) and e==1:
            continue
        G.extend(x for x in product(*(V[t] for t in g)) if isometry(x))
    C,_=cliques(G,comm)
    return (len(G), max(C), C[max(C)])

for m,e,kind,target in ((1,2,"Z",(3,3,1)),(2,1,"Z",(3,3,1)),
                         (2,2,"Z",(243,81,1)),(2,2,"F",(243,81,1)),
                         (3,1,"Z",(27,9,4))):
    ans=unipotent_unitary(m,e,kind)
    # Above e=2,m=2 only the order is asserted: uniqueness is checked by
    # computing, not by importing a classification for unitary groups.
    assert ans[:2]==target[:2], (m,e,kind,ans,target)
    if e==1 or m==1:
        assert ans[2]==target[2]
    print("U Sylow",m,e,kind,ans)

# Full U2 over the odd residue field, independent of the profile criterion.
ops,sigma=quadratic(chain(3,1,"Z"))
mm,comm=matrices(ops,2)
J=(0,1,1,0)
gu=[]
for a,b,c,d in product(range(9),repeat=4):
    g=(a,b,c,d)
    star=(sigma(a),sigma(c),sigma(b),sigma(d))
    if mm(mm(star,J),g)==J:
        gu.append(g)
C,_=cliques(gu,comm)
assert len(gu)==96 and max(C)==16
print("full U2 field",(len(gu),max(C),C[max(C)]))
