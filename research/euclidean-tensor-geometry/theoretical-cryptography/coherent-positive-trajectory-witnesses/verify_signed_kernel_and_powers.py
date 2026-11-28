"""Independent signed-kernel and cyclotomic arithmetic checks."""
from itertools import product, combinations
from math import gcd,lcm
from fractions import Fraction

def gcdx(a,b):
    if not b:return a,1,0
    g,x,y=gcdx(b,a%b);return g,y,x-(a//b)*y
def mm(g,h):
    t,x,y=g;u,a,b=h
    return t+u,x+a,y+b+t*a
def inv(g):
    t,x,y=g;return -t,-x,t*x-y
def gp(g,k):
    t,x,y=g;return k*t,k*x,k*y+t*x*k*(k-1)//2
def signed(gens,cs):
    H=(0,0,0)
    for g,c in zip(gens,cs): H=mm(H,gp(g,c))
    return H
def normcols(a,b):
    G,H=(a,0,0),(b,1,0)
    g,u,v=gcdx(a,b);star=signed([G,H],[u,v])
    c1=(1-a//g*u,-a//g*v);c2=(-b//g*u,1-b//g*v)
    K=[signed([G,H],c1),signed([G,H],c2),mm(mm(mm(G,H),inv(G)),inv(H))]
    assert all(t==0 for t,x,y in K)
    K+= [mm(mm(star,z),inv(star)) for z in K[:]]
    return g,[(x,y) for _,x,y in K]

cnt=0; compressed=0
for a,b in list(product(range(1,10),repeat=2))+[(2**123-3,2**119+35),(2**102,2**102+1),(12*2**81,35*2**82)]:
    g,cols=normcols(a,b);u=a//g;z=b*u*(u-1)//2
    assert all(x%u==0 and (y-(x//u)*z)%a==0 for x,y in cols)
    assert gcd(*(x for x,y in cols))==u
    det=gcd(*(x*v-y*w for (x,y),(w,v) in combinations(cols,2)))
    assert det==a*u
    if max(a,b)>100: compressed+=1;continue
    # Definition side: direct duration DP of observations with unit-time-step lookup.
    # DP appends edge at the current total duration, never uses group fractions.
    D=[set() for _ in range(1+2*lcm(a,b)+a+b)]
    D[0].add((0,0))
    for t,S in enumerate(D):
        for x,y in tuple(S):
            if t+a<len(D): D[t+a].add((x,y))
            if t+b<len(D): D[t+b].add((x+1,y+t))
    full=False
    for S in D:
        if not S: continue
        x0,y0=min(S)
        for x,y in S:
            assert (x-x0)%u==0 and (y-y0-(x-x0)//u*z)%a==0
        full |= (x0+u,y0+z) in S
    L=lcm(a,b)
    assert (0,0) in D[L] and (u,z) in D[L]
    assert full
    cnt+=1

def trim(x):
    x=list(x)
    while x and not x[-1]:x.pop()
    return x
def padd(a,b):
    c=[0]*max(len(a),len(b))
    for i,x in enumerate(a):c[i]+=x
    for i,x in enumerate(b):c[i]+=x
    return trim(c)
def pmul(a,b):
    if not a or not b:return []
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return trim(c)
def mod(a,b):
    a=trim(a);assert b[-1]==1
    while len(a)>=len(b):
        c=a[-1];k=len(a)-len(b)
        for i,x in enumerate(b):a[k+i]-=c*x
        a=trim(a)
    return a
def powmod(a,n,m):
    assert n>=0
    a=mod(a,m);b=[1]
    while n:
        if n&1:b=mod(pmul(a,b),m)
        n>>=1
        if n:a=mod(pmul(a,a),m)
    return b
def binom(n,j):
    a=1
    for i in range(j):a=a*(n-i)//(i+1)
    return a
def solve(A,b):
    A=[[Fraction(x) for x in row]+[Fraction(y)] for row,y in zip(A,b)];d=len(A)
    for j in range(d):
        i=next(i for i in range(j,d) if A[i][j])
        A[i],A[j]=A[j],A[i];div=A[j][j];A[j]=[x/div for x in A[j]]
        for i in range(d):
            if i!=j:
                h=A[i][j];A[i]=[x-h*y for x,y in zip(A[i],A[j])]
    return trim([row[-1] for row in A])
def residue_power(factors,n):
    q=[1]
    for m,e,f in factors:q=pmul(q,f)
    d=len(q)-1;rows=[];rhs=[]
    for m,e,f in factors:
        u,r=divmod(n,m);Z=[-1]+[0]*(m-1)+[1]
        S=[];P=[1]
        for j in range(e):
            S=padd(S,[binom(u,j)*x for x in P])
            P=mod(pmul(P,Z),f)
        S=mod([0]*r+S,f)
        powers=[mod([0]*k+[1],f) for k in range(d)]
        for l in range(len(f)-1):
            rows.append([p[l] if len(p)>l else 0 for p in powers]);rhs.append(S[l] if len(S)>l else 0)
    F=solve(rows,rhs)
    assert all(x.denominator==1 for x in F)
    return q,F
cyclo={1:[-1,1],2:[1,1],3:[1,1,1],4:[1,0,1],6:[1,-1,1],8:[1,0,0,0,1],10:[1,-1,1,-1,1]}
sets=[[(1,4)],[(3,3),(4,2)],[(1,2),(2,1),(6,3)],[(2,3),(8,2)],[(1,2),(3,2),(8,1),(10,2)]]
checks=0
for specs in sets:
    factors=[]
    for m,e in specs:
        f=[1]
        for _ in range(e):f=pmul(f,cyclo[m])
        factors.append((m,e,f))
    for n in list(range(-24,25))+[2**141+13,-(2**160)+17,2**233-1,-2**255]:
        q,F=residue_power(factors,n)
        invx=[-x//q[0] for x in q[1:]]  # X invx=1 mod q.
        assert F==powmod([0,1] if n>=0 else invx,abs(n),q)
        checks+=1
print('independent exact duration DP fixtures:',cnt,'; binary signed-kernel fixtures:',compressed)
print('cyclotomic CRT vs direct signed repeated squaring:',checks)
