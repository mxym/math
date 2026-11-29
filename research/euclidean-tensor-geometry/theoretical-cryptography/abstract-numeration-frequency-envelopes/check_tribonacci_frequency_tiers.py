#!/usr/bin/env python3
"""Exact direct variable-length substitution frequencies in Q(Tribonacci root)."""
from fractions import Fraction as F
from collections import Counter
from functools import lru_cache
from itertools import product

Z=(F(0),)*3
ONE=(F(1),F(0),F(0))
B=(F(0),F(1),F(0))
BI=(F(-1),F(-1),F(1))
def K(n): return (F(n),F(0),F(0))
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def mul(a,b):
    c=[F(0)]*5
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    for i in (4,3):
        for j in (1,2,3): c[i-j]+=c[i]
    return tuple(c[:3])
def gauss(A,b,ops,cols,zero):
    A=[row+[rhs] for row,rhs in zip(A,b)];h=0
    add,sub,prod,div=ops
    for j in range(cols):
        rr=next(r for r in range(h,len(A)) if A[r][j]!=zero)
        A[h],A[rr]=A[rr],A[h];t=A[h][j]
        A[h]=[div(x,t) for x in A[h]]
        for r in range(len(A)):
            if r!=h and A[r][j]!=zero:
                t=A[r][j];A[r]=[sub(x,prod(t,y)) for x,y in zip(A[r],A[h])]
        h+=1
    for row in A[h:]:assert all(v==zero for v in row)
    return [A[q][-1] for q in range(cols)]
@lru_cache(None)
def inv(x):
    cols=[mul(x,t) for t in (ONE,B,(F(0),F(0),F(1)))]
    return tuple(gauss([list(t) for t in zip(*cols)],list(ONE),
                       (F.__add__,F.__sub__,F.__mul__,F.__truediv__),3,F(0)))
def minus(a,b):return plus(a,neg(b))
def div(a,b):return mul(a,inv(b))
assert mul(B,BI)==ONE

sigma=('01','02','0')
def subst(w):return ''.join(sigma[int(x)] for x in w)
Q=[''.join(w) for w in product("012",repeat=2)]
def C(pair):
    w=subst(pair)
    return Counter(w[i:i+2] for i in range(len(sigma[int(pair[0])])))
C=[C(w) for w in Q]
d=len(Q)
sys=[[minus(K(C[i][w]),B if i==j else Z) for i in range(d)] for j,w in enumerate(Q)]
p=gauss(sys+[[ONE]*d],[Z]*d+[ONE],(plus,minus,mul,div),d,Z)
by_letters=[Z]*3
for pair,mass in zip(Q,p):
    by_letters[int(pair[0])]=plus(by_letters[int(pair[0])],mass)
assert by_letters==[BI,mul(BI,BI),mul(mul(BI,BI),BI)]

@lru_cache(None)
def power(a):
    if a==0:return ONE
    if a<0:return mul(BI,power(a+1))
    return mul(B,power(a-1))

w=('0','1','2'); k=0; table={}
for j in range(1,201):
    while min(map(len,w))<j: w=tuple(subst(x) for x in w); k+=1
    total={}
    for pair,mu in zip(Q,p):
        if mu==Z:continue
        a,b=map(int,pair);z=w[a]+w[b]
        for u,c in Counter(z[i:i+j] for i in range(len(w[a]))).items():
            total[u]=plus(total.get(u,Z),mul(K(c),mu))
    check=Z
    for c in total.values():check=plus(check,c)
    assert check==power(k) and len(total)==2*j+1
    table[j]={mul(c,power(-k)) for c in total.values()}

T=[1,2,4]; j0=[1]; s=[1,1,1]
for n in range(1,60):
    i=(n-1)%3
    if len(T)<n:T.append(sum(T[-3:]))
    assert s[i]==T[n-1]
    j0.append(j0[-1]+s[i])
    s=[u+(s[i] if k!=i else 0) for k,u in enumerate(s)]
panels=0
for j,D in table.items():
    n=max(i for i,k in enumerate(j0) if k<=j)
    S={power(-n-i) for i in (1,2,3)}
    if j>j0[n]:S.add(power(-n-4))
    assert S==D,(j,n,D,S)
    panels+=1
for n,j in enumerate(j0):assert j%2==(n%4==0)
assert all(t%2==b for i,t in enumerate(T) for b in [int(i%4 in (0,3))])

C=div(power(4),plus(plus(power(2),mul(K(2),B)),K(3)))
D=div(C,minus(B,ONE))
H=div(K(2),D)
P=mul(H,power(4))
# Independent simple coefficient forms from polynomial reduction.
assert H==(F(20),F(12),F(-12)),H
assert P==(F(-4),F(4),F(4)),P
print("Tribonacci exact frequency tiers / pair eigenvectors / endpoint parity panels:",panels,len(p),len(j0))
print("Hausdorff and radius packing coefficients, ascending basis 1,beta,beta^2:",H,P)
