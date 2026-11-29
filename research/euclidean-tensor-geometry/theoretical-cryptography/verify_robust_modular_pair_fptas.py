#!/usr/bin/env python3
"""Exact small checks of robust modular Schur descent. No external packages.

This checks integer histograms without screening, exact finite-ring and dyadic
inequalities for screening and pruning, and the modular Weyl gauge identities.
The analytic cutoff certificates and bit complexity are in the companion note.
"""
from collections import defaultdict, Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd
from random import Random

if not __debug__:
    raise RuntimeError("Run with normal Python, not -O")

rnd = Random(985249)

def rank(a, p):
    a = [list(row) for row in a]
    if not a:
        return 0
    k = 0
    for j in range(len(a[0])):
        loc = next((i for i in range(k, len(a)) if a[i][j] % p), None)
        if loc is None:
            continue
        a[k], a[loc] = a[loc], a[k]
        z = pow(a[k][j] % p,-1,p)
        a[k] = [x*z % p for x in a[k]]
        for i in range(k+1, len(a)):
            z = a[i][j]
            a[i] = [(x-z*y) % p for x,y in zip(a[i],a[k])]
        k += 1
    return k

def inverse(a,p):
    n = len(a)
    if not n:
        return []
    a = [[x % p for x in row]+[int(i==j) for j in range(n)] for i,row in enumerate(a)]
    for k in range(n):
        loc = next(i for i in range(k,n) if a[i][k] % p)
        a[k],a[loc] = a[loc],a[k]
        z = pow(a[k][k],-1,p)
        a[k] = [z*x % p for x in a[k]]
        for i in range(n):
            if i != k:
                z = a[i][k]
                a[i] = [(x-z*y) % p for x,y in zip(a[i],a[k])]
    return [row[n:] for row in a]

def matmul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]

def prime_divisor(m):
    return next(p for p in range(2,m+1) if m%p==0)

def types(sizes, sites):
    return [(i,a) for i in sites for a in range(1,sizes[i])]

def get(B,x,y):
    return B.get((x,y),0)

def block(B,X,Y):
    return [[get(B,x,y) for y in Y] for x in X]

def add(a,b,orders):
    return tuple((x+y)%m for x,y,m in zip(a,b,orders))

def choose_lift(sizes, sites, B, p):
    I,J,used = [],[],set()
    while True:
        W = types(sizes,[i for i in sites if i not in used])
        if I:
            L = matmul(matmul(block(B,W,J),inverse(block(B,I,J),p)),block(B,I,W))
        else:
            L = [[0]*len(W) for _ in W]
        hit = next(((x,y) for i,x in enumerate(W) for j,y in enumerate(W)
                    if x[0]!=y[0] and (get(B,x,y)-L[i][j])%p),None)
        if hit is None:
            break
        x,y = hit
        I.append(x)
        J.append(y)
        used.update((x[0],y[0]))
        assert rank(block(B,I,J),p) == len(I)
    bad = set()
    for i,x in enumerate(W):
        for j,y in enumerate(W):
            if (L[i][j]-L[j][i])%p:
                assert x[0]==y[0]
                bad.add(x[0])
    assert len(bad) <= 2*len(I)
    good = [i for i,x in enumerate(W) if x[0] not in bad]
    L = [[L[i][j]%p for j in good] for i in good]
    W = [W[i] for i in good]
    cols = []
    for j in range(len(W)):
        if rank([[row[k] for k in cols+[j]] for row in L],p)>len(cols):
            cols.append(j)
    F = [[row[j] for j in cols] for row in L]
    rows = []
    for i,row in enumerate(F):
        if rank([F[k] for k in rows+[i]],p)>len(rows):
            rows.append(i)
    assert len(cols) == len(rows) <= len(I)
    if cols:
        inv = inverse([F[k] for k in rows],p)
        C = matmul(matmul(inv,[[L[i][j] for j in rows] for i in rows]),list(zip(*inv)))
        C = [[x%p for x in row] for row in C]
        assert C == list(map(list,zip(*C)))
        assert [[x%p for x in row] for row in matmul(matmul(F,C),list(zip(*F)))] == L
    else:
        C = []
    return used | bad, dict(zip(W,F)), C, len(bad)

def bil(v,C,w):
    return sum(v[i]*C[i][j]*w[j] for i in range(len(v)) for j in range(len(w)))

lifted = skew = repeated = branches = 0
def descend(sizes, sites, B, P, U, G, orders, m, m0):
    global lifted, skew, repeated, branches
    if m==1:
        h = {(tuple(0 for _ in orders),0):1}
        for i in sites:
            nxt = defaultdict(int)
            for (tag,e),a in h.items():
                for x in range(sizes[i]):
                    nxt[add(tag,G[i,x],orders),(e+U[i,x])%m0] += a*P[i,x]
            h = dict(nxt)
        return h
    p = prime_divisor(m)
    conditioned,F,C,sk = choose_lift(sizes,sites,B,p)
    lifted += int(bool(C))
    skew += sk
    repeated += int(m%(p*p)==0 and bool(C))
    remaining = [i for i in sites if i not in conditioned]
    fixed = sorted(conditioned)
    b = len(C)
    vr = lambda i,x: F.get((i,x),[0]*b)
    newB = {}
    ts = types(sizes,remaining)
    for x in ts:
        for y in ts:
            if x[0]!=y[0]:
                u = get(B,x,y)-bil(vr(*x),C,vr(*y))
                assert u%p==0
                newB[x,y] = (u//p)%(m//p)
    newG = {(i,x):G[i,x]+tuple(v% (2*m) for v in vr(i,x))+
                    (bil(vr(i,x),C,vr(i,x))%(2*m),)
            for i in remaining for x in range(sizes[i])}
    neword = orders+(2*m,)*(b+1)
    z = defaultdict(int)
    for word in product(*(range(sizes[i]) for i in fixed)):
        branches += 1
        choices = list(zip(fixed,word))
        wt,e,tag = 1,0,tuple(0 for _ in orders)
        for j,xy in enumerate(choices):
            wt *= P[xy]
            e += U[xy]+(m0//m)*sum(get(B,xy,yz) for yz in choices[:j])
            tag = add(tag,G[xy],orders)
        newU = {(i,x):(U[i,x]+(m0//m)*sum(get(B,(i,x),yz) for yz in choices))%m0
                for i in remaining for x in range(sizes[i])}
        tab = descend(sizes,remaining,newB,P,newU,newG,neword,m//p,m0)
        for (ntag,v),a in tab.items():
            h,aux,c = ntag[:len(orders)],ntag[len(orders):-1],ntag[-1]
            num = bil(aux,C,aux)-c
            assert num%2==0
            z[add(h,tag,orders),(e+v+(m0//m)*(num//2))%m0] += wt*a
    return dict(z)

def direct(sizes,B,P,U,G,orders,m0):
    out = defaultdict(int)
    for x in product(*(range(k) for k in sizes)):
        t = list(enumerate(x))
        w,g,e = 1,tuple(0 for _ in orders),0
        for i,y in enumerate(t):
            w *= P[y]
            g = add(g,G[y],orders)
            e += U[y]+sum(get(B,y,z) for z in t[:i])
        out[g,e%m0] += w
    return dict(out)

tables = words = 0
for m in (2,3,4,5,6,8,9,10,12,18):
    p = prime_divisor(m)
    for typ in range(11):
        sizes = (2,2,3,2,2,2) if typ in (0,1) else tuple(rnd.randrange(1,4) for _ in range(6))
        sites = list(range(len(sizes)))
        T = types(sizes,sites)
        if typ in (0,1):
            I,J = (0,1),(1,1)
            W = [a for a in T if a not in (I,J)]
            A = {v:1 for v in W}
            D = dict(A)
            if typ==0:
                A = {v:int(v==(2,1)) for v in W}
                D = {v:int(v==(2,2)) for v in W}
            B = {(I,J):1,(J,I):1}
            for v in W:
                B[v,J]=B[J,v]=A[v]
                B[I,v]=B[v,I]=D[v]
            for i,x in enumerate(W):
                for y in W[i+1:]:
                    if x[0]!=y[0]:
                        assert (A[x]*D[y]-A[y]*D[x])%p==0
                        B[x,y]=B[y,x]=(A[x]*D[y]+p*rnd.randrange(m//p))%m
        else:
            B = {}
            for i,x in enumerate(T):
                for y in T[i+1:]:
                    if x[0]!=y[0]:
                        B[x,y]=B[y,x]=rnd.randrange(m)
        idx = [(i,x) for i in sites for x in range(sizes[i])]
        P = {x:rnd.randrange(1,5) for x in idx}
        U = {x:rnd.randrange(m) for x in idx}
        orders = (19,12)
        G = {x:tuple(rnd.randrange(a) for a in orders) for x in idx}
        assert direct(sizes,B,P,U,G,orders,m)==descend(sizes,sites,B,P,U,G,orders,m,m)
        tables += 1
        from math import prod
        words += prod(sizes)
assert lifted >= 10 and skew >= 10 and repeated>=4

# Exact extraction of a uniform m-line from smoothed product differences.
lines = 0
for m in range(2,13):
    for p0,p1,p2 in [(1,1,1),(2,1,4),(6,3,1)]:
        pm = p0+p1+p2
        P = {(0,0):Q(p0,pm),(1,0):Q(p1,pm),(0,1):Q(p2,pm)}
        delta = min(P.values())
        D0 = defaultdict(Q)
        for x,u in P.items():
            for y,v in P.items():
                D0[((x[0]-y[0])%m,(x[1]-y[1])%m)] += u*v
        z = {(0,0):Q(1)}
        for _ in range(m-1):
            nxt = defaultdict(Q)
            for x,u in z.items():
                for y,v in D0.items():
                    nxt[((x[0]+y[0])%m,(x[1]+y[1])%m)] += u*v
            z = dict(nxt)
        assert sum(z.values())==1
        assert all(z[k,0]>=delta**(2*m-2) and z[0,k]>=delta**(2*m-2) for k in range(m))
        lines += 2

# Exact conditional affine-congruence bound, includes a nonunit pivot in Z_m.
congruences = nonunits = 0
for m,p in [(3,3),(4,2),(6,2),(6,3),(8,2),(9,3),(10,5)]:
    for _ in range(12):
        B = [[rnd.randrange(m) for _ in range(2)] for _ in range(2)]
        if rank(B,p)<2:
            continue
        nonunits += int(any(x%p and gcd(x,m)>1 for row in B for x in row))
        for I0 in product((0,1),repeat=2):
            for J0 in product((0,1),repeat=2):
                I=[i for i in range(2) if I0[i]]
                J=[i for i in range(2) if J0[i]]
                R=rank([[B[i][j] for j in J] for i in I],p)
                rhs=[rnd.randrange(m) for _ in I]
                hits=sum(all(sum(B[i][j]*z for j,z in zip(J,y))%m==b for i,b in zip(I,rhs))
                         for y in product(range(m),repeat=len(J)))
                assert hits*p**R <= m**len(J)
                congruences += 1
assert nonunits

# Dyadic, signed translation pruning against independent word enumeration.
def dp_trim(weights, labels, order, eta):
    h = {0:Q(1)}
    for w,g in zip(weights,labels):
        nxt = defaultdict(Q)
        for a,c in h.items():
            for x,b in zip(g,w):
                nxt[(a+x)%order] += b*c
        h={a:c for a,c in nxt.items() if abs(c)>=eta/(len(weights)+1)}
        assert sum(map(abs,h.values()))<=1
        assert len(h)*eta<=len(weights)+1
    return h

trims = 0
for _ in range(12):
    n,order,eta = 7,211,Q(1,11)
    weights = [[Q(rnd.randrange(-3,4),16) for _ in range(3)] for _ in range(n)]
    labels = [[rnd.randrange(order) for _ in range(3)] for _ in range(n)]
    h = dp_trim(weights,labels,order,eta)
    g = defaultdict(Q)
    for w in product(range(3),repeat=n):
        t=prod(weights[i][x] for i,x in enumerate(w))
        g[sum(labels[i][x] for i,x in enumerate(w))%order]+=t
    assert all(abs(g[a]-h.get(a,0))<=eta for a in range(order))
    trims += 1

# CRT splitting and F X^a Z^b F^* ordering phase, checked as exact exponents.
crt = 0
for d,factors in [(4,(4,)),(6,(2,3)),(10,(2,5)),(12,(4,3)),(18,(2,9)),(30,(2,3,5))]:
    ws = [(q,pow(d//q,-1,q)) for q in factors]
    for a,b,x in product(range(d),repeat=3):
        assert (a*b-sum((d//q)*w*(a%q)*(b%q) for q,w in ws))%d==0
        for q,w in ws:
            # F X^a Z^b = e_q(-a*w*b) X^(-w*b) Z^a F.
            for y in (0,1,q-1):
                eleft = w*b*x+(x+a)*y
                eright= -a*w*b+a*(y+w*b)+x*(y+w*b)
                assert (eleft-eright)%q==0
        crt += 1

gauges = chirs = 0
for d,qs in [(2,(2,)),(3,(3,)),(4,(4,)),(6,(2,3)),(9,(9,)),(12,(4,3))]:
    for _ in range(14):
        n=3
        Z = [[0]*n for _ in range(n)]
        for i in range(n):
            for j in range(i,n):
                Z[i][j]=Z[j][i]=rnd.randrange(d)
        for q in qs:
            p=prime_divisor(q)
            X = [[int(i==j) for j in range(n)] for i in range(n)]
            B = [row[:] for row in Z]
            for j in range(n):
                if rnd.randrange(2):
                    for i in range(n):
                        X[i][j],B[i][j]=-B[i][j],X[i][j]
            I=[]
            for j in range(n):
                if rank([[row[k] for k in I+[j]] for row in X],p)>len(I):
                    I.append(j)
            S=[[X[i][j] if j in I else B[i][j] for j in range(n)] for i in range(n)]
            assert rank(S,p)==n
            gauges += 1
        t=[((1-d)*Z[i][i]+2*rnd.randrange(d))%(2*d) for i in range(n)]
        for x in product(range(d),repeat=n):
            phase = sum(t[j]*x[j]+Z[j][j]*x[j]*(x[j]-1) for j in range(n))
            phase += 2*sum(Z[i][j]*x[i]*x[j] for i in range(n) for j in range(i+1,n))
            for i in range(n):
                y = list(x)
                y[i]=(y[i]+1)%d
                py = sum(t[j]*y[j]+Z[j][j]*y[j]*(y[j]-1) for j in range(n))
                py += 2*sum(Z[j][k]*y[j]*y[k] for j in range(n) for k in range(j+1,n))
                assert (py-phase-t[i]-2*sum(z*xx for z,xx in zip(Z[i],x)))%(2*d)==0
                chirs += 1

print("PASS modular Schur tables",tables,words,lifted,skew,repeated,branches)
print("PASS exact lines, affine congruences, nonunits, trims",lines,congruences,nonunits,trims)
print("PASS CRT labels, local selector instances, Weyl phase recurrences",crt,gauges,chirs)
