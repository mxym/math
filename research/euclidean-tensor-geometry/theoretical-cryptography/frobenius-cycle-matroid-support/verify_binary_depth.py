"""Independent Frobenius expansion, two-digit parity and 3D matching checks."""
from itertools import product, permutations
from math import comb
from random import Random

def coeff(A,s,q):
    # Start with the true linear forms and use the Frobenius product identity.
    m,r=len(A),len(A[0])
    C={(0,)*m:1}
    for j in range(r):
        t=1
        while t<q:
            D={}
            for z,c in C.items():
                for i,row in enumerate(A):
                    if row[j] and z[i]+t<=s[i]:
                        w=z[:i]+(z[i]+t,)+z[i+1:]
                        D[w]=D.get(w,0)^c
            C={w:c for w,c in D.items() if c}
            t*=2
    return C.get(s,0)

def grid(A,s,q):
    r=len(A[0])
    val=0
    for x in product(range(q),repeat=r):
        if all(comb(sum(t*u for t,u in zip(row,x))%q,e)%2 for row,e in zip(A,s)):
            val^=1
    return val

def parity_3dm(T,n):
    return sum(all((i,j,h) in T for h,(i,j) in enumerate(zip(f,g)))
               for f in permutations(range(n)) for g in permutations(range(n)))%2

def make(T,n):
    # The first 2*n columns are free and each listed triple gets three dummies.
    TL=sorted(T)
    r=2*n+3*len(TL)
    L=[]; constraints=[]
    groups=[[] for _ in range(n)]
    for k,(i,j,h) in enumerate(TL):
        for l,inds in enumerate(((i,),(n+j,),(i,n+j))):
            slot=2*n+3*k+l
            L.append((slot,)+inds)
            constraints.append(inds)
            groups[h].append(slot)
    def bitrow(Z):
        return [int(i in Z) for i in range(r)]
    A=[bitrow((j,)) for j in range(r)]+[bitrow(q) for q in L]+[bitrow(u) for u in groups]
    s=(2,)*r+(1,)*len(L)+(2,)*n
    assert sum(s)==3*r
    return A,s,constraints,groups

def two_digit(T,n):
    A,s,instructions,groups=make(T,n)
    out=0
    # Solve just the explicit lower affine equations and upper identity equations.
    # Evaluate each remaining upper bit directly in Z/4, not via the quadratic formula.
    for x in product((0,1),repeat=2*n):
        a=x+tuple((1+sum(x[j] for j in I))%2 for I in instructions)
        u=tuple(c+2 for c in a)
        if all((sum(u[j] for j in S)%4)>=2 for S in groups):
            out^=1
    return out

rng=Random(4149)
general=lifted=0
for r in (1,2,3,4):
    for _ in range(24):
        m=rng.randint(r,r+5)
        A=[[int(i==j) for j in range(r)] for i in range(r)]
        A += [[rng.randrange(2) for j in range(r)] for i in range(m-r)]
        s=[0]*m
        for j in range(3*r):
            z=rng.choice([i for i in range(m) if s[i]<3]);s[z]+=1
        s=tuple(s)
        a=coeff(A,s,4)
        assert grid(A,s,4)==a
        general+=1
        if r<=3:
            B=A+[[int(i==j) for j in range(r)] for i in range(r)]
            for q in (8,16):
                t=s+(q-4,)*r
                assert coeff(B,t,q)==a
                if r<=2: assert grid(B,t,q)==a
                lifted+=1
print(f"binary group algebra transfer: {general} direct quartic coefficients; {lifted} deeper private-variable lifts")

instances=odd=full=0
for n in range(1,5):
    E=list(product(range(n),repeat=3))
    tests=([{E[j] for j in range(len(E)) if mask>>j&1} for mask in range(1<<len(E))]
           if n<=2 else [set(rng.sample(E,rng.randrange(len(E)+1))) for _ in range(31)])
    for T in tests:
        b=parity_3dm(T,n)
        assert two_digit(T,n)==b,(T,n,b)
        instances+=1; odd+=b
        if n==1 or (n==2 and len(T)<=1):
            A,s,_,_=make(T,n)
            assert grid(A,s,4)==coeff(A,s,4)==b
            full+=1
assert coeff([[1],[1],[1]],(1,1,1),4)==0
print(f"binary parity reduction: {instances} matching instances, {odd} odd; {full} full unsimplified coefficient/grid replays")
