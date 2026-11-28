from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial, prod

def diff(a,b):return tuple(y-x for x,y in zip(a,b))
def lin(rows):
    # Independent 0,1,2 direction tests in the two-dimensional fixtures.
    assert all(len(x)==2 for x in rows)
    return not any(x==(0,0) for x in rows) and len(rows)<=2 and (len(rows)<2 or rows[0][0]*rows[1][1]!=rows[0][1]*rows[1][0])

def exact_q(n,vec,t):
    s=0
    for row in product((0,1),repeat=n):
        if (sum(r*x for r,(x,y) in zip(row,vec)),sum(r*y for r,(x,y) in zip(row,vec)))==(0,0):
            a=sum(row);s+= t[0]**a * (t[1]-t[0])**(n-a)
    return Fraction(s,t[1]**n)

S=((0,0),(1,1),(1,-1))
cols=list(product(S,repeat=4))
rank_bound=0; sparse_bound=0
for x in cols:
    for y in cols:
        if x==y: continue
        v=[diff(a,b) for a,b in zip(x,y)]
        counts=Counter(v); counts.pop((0,0),None)
        for h in (1,2,3,4):
            f=sorted(k for k,w in counts.items() if w>=h)
            b=next((t for r in (2,1,0) for t in combinations(f,r) if lin(t)),None)
            assert b is not None
            # Check (3) by an independently determined rank of the frequent set.
            assert sum(1 for a in v if a!=(0,0) and lin(b+(a,)))<=len(counts)*h
            for p,norm in [(1,2),(1,3),(1,9),(8,9)]:
                q=exact_q(len(x),v,(p,norm))
                atom=Fraction(max(comb(h,j)*p**j*(norm-p)**(h-j) for j in range(h+1)),norm**h)
                if b:
                    assert q<=atom**len(b)
                    rank_bound+=1
                else:
                    assert q<=Fraction(max(p,norm-p),norm)
                    j=sum(counts.values())
                    tau=Fraction(min(p,norm-p),norm)
                    assert q<=1-Fraction(1,32)*min(1,Fraction(j,6)*tau)
                    sparse_bound+=1
print("exact Bernoulli multivariate atom bounds / exceptional sparse bounds:",rank_bound,sparse_bound)

# Revealed quotient with the main axis retained in the ambiguity space.
# Quotient x-y: one symbol shares a class with the origin; third is isolated.
def qt(a):return a[0]-a[1]
def obs(A,x):
    return tuple((sum(a*u[0] for a,u in zip(row,x)),sum(a*u[1] for a,u in zip(row,x))) for row in A)
strata=defaultdict(list)
for x in cols:
    hist=tuple(x.count(a) for a in S); q=tuple(map(qt,x))
    strata[(hist,q)].append(x)
panels=0; boxes=0; aineq=0
rows=list(product((0,1),repeat=4))
for (hist,q),comp in strata.items():
    count=factorial(hist[0]+hist[1])//(factorial(hist[0])*factorial(hist[1]))
    assert len(comp)==count
    panels+=1
    for a,b in combinations(rows,2):
        out=[obs((a,b),x) for x in comp]
        F=Counter(out)
        for R in (0,1,2):
            means=[tuple(Fraction(sum(z[i][j] for z in out),count) for j in range(2)) for i in range(2)]
            G={z:w for z,w in F.items() if all(abs(z[i][j]-means[i][j])<=R for i in range(2) for j in range(2))}
            if G:
                assert len({tuple(x-y for x,y in z) for z in G})==1
                assert len(G)==len({tuple(x for x,y in z) for z in G})
            B=(2*R+2)**2
            assert len(G)<=B
            for den in (1,2,3):
                assert sum(w for w in G.values() if w*B*den<=count)<=Fraction(count,den)
                aineq+=1
            boxes+=1
print("revealed-quotient type strata / concentration boxes / small-fibre counting checks:",panels,boxes,aineq)
