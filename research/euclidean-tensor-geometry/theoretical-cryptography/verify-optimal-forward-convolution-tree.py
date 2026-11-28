"""Small exact checks for cut ranks, leaf overlaps, and integer width encoding."""
from itertools import product,combinations
from fractions import Fraction as F
from math import prod
from random import Random

def pp(n):
    p=2
    out={}
    while p*p<=n:
        while n%p==0:
            out[p]=out.get(p,0)+1;n//=p
        p+=1
    if n>1:out[n]=1
    return out

enc=0
cache={h:pp(h) for h in range(1,211)}
for B in range(2,75):
    L=4*(B+1)*B.bit_length()
    for M in (2,3,6,11,L):
        K=(B**M).bit_length()-1
        flags={}
        for h in cache:
            tot=sum(((p**M).bit_length()-1)*k for p,k in cache[h].items())
            if h<=B:assert tot<=K
            if M==L:assert (tot<=K)==(h<=B)
            if tot<=K:assert h**(M-1)<=B**M
            enc+=1

def zero(ms):
    return (0,)*len(ms)

def add(ms,a,b):
    return tuple((x+y)%m for x,y,m in zip(a,b,ms))

def negate(ms,a):
    return tuple(-x%m for x,m in zip(a,ms))

def powerset(n):
    return range(1<<n)

def sumsets(ms,A,B):
    return {add(ms,a,b) for a in A for b in B}

def span(ms,vs):
    H={zero(ms)}
    for a in vs:
        Q={zero(ms)}
        t=a
        while t!=zero(ms):
            Q.add(t);t=add(ms,t,a)
        H=sumsets(ms,H,Q)
    return H

def alls(ms,gs):
    n=len(gs)
    D={0:{zero(ms)}}
    for s in range(1,1<<n):
        p=s&-s
        D[s]=sumsets(ms,D[s^p],gs[p.bit_length()-1])
    return D

def rank(A,p):
    A=[list(r) for r in A]
    k=0
    if not A:return 0
    for j in range(len(A[0])):
        i=next((i for i in range(k,len(A))if A[i][j]%p),None)
        if i is None:continue
        A[k],A[i]=A[i],A[k]
        u=pow(A[k][j],-1,p)
        for i in range(k+1,len(A)):
            a=A[i][j]*u%p
            if a:A[i]=[(x-a*y)%p for x,y in zip(A[i],A[k])]
        k+=1
    return k

def pmass(ms,T):
    D={zero(ms):F(1)}
    for U in T:
        nu={}
        for x,u in D.items():
            for y,v in U.items():
                z=add(ms,x,y);nu[z]=nu.get(z,F(0))+u*v
        D=nu
    return D

rng=Random(360209)
rank_rows=sub_rows=mass_rows=interfaces=0
for z in range(30):
    ms=((4,),(6,),(9,),(4,3),(6,3),(4,4),(2,5))[z%7]
    n=4 if z%2 else 5
    gen=[[tuple(rng.randrange(m)for m in ms)] for i in range(n)]
    U=[span(ms,a)for a in gen]
    A=alls(ms,U);E=(1<<n)-1
    cuts={s:A[s]&A[E^s]for s in A}
    L=[cuts[1<<i]for i in range(n)]
    C=alls(ms,L)
    primes=set().union(*(pp(len(a)).keys()for a in L))
    vals={s:pp(len(a))for s,a in cuts.items()}
    for s,I in cuts.items():
        assert I==C[s]&C[E^s]
        assert len(I)*len(A[E])==len(A[s])*len(A[E^s])
        assert vals[s].keys()<=primes
        interfaces+=1
        c0=rng.choice(sorted(A[E]))
        M=[[int(add(ms,x,y)==c0)for y in sorted(A[E^s])]for x in sorted(A[s])]
        for p in (2,3):
            assert rank(M,p)==len(I)
            rank_rows+=1
    for s,t in product(powerset(n),repeat=2):
        for p in primes:
            v=lambda a:vals[a].get(p,0)
            assert v(s)+v(t)>=v(s&t)+v(s|t)
            sub_rows+=1
    W=[]
    offsets=[]
    for i,V in enumerate(U):
        counts={v:rng.randrange(1,6)for v in V};total=sum(counts.values())
        W.append({v:F(y,total) for v,y in counts.items()})
        offsets.append(rng.choice(sorted(V)))
    c=zero(ms)
    W1=[]
    for i,V in enumerate(U):
        c=add(ms,c,offsets[i])
        W1.append({g:W[i][add(ms,g,offsets[i])]for g in L[i]})
    p0=pmass(ms,W).get(c,0)
    assert p0==pmass(ms,W1).get(zero(ms),0)
    # Independently contract balanced two-versus-rest through the cut labels.
    a,b=pmass(ms,W1[:2]),pmass(ms,W1[2:])
    assert p0==sum(a.get(y,0)*b.get(negate(ms,y),0)for y in cuts[3])
    mass_rows+=1

# A leaf/private quotient can contain a much larger prime than any cut.
ms=(606,)*2
left=span(ms,[(303,202)])
right=span(ms,[(303,0),(2,0)])
I=left&right
assert len(left)==6 and len(right)==606 and len(I)==2
assert pp(len(I))=={2:1} and pp(prod(ms))!={2:1}

print("PASS cut-label identities, finite-field ranks, submodularity, mass, width encoding:",
      interfaces,rank_rows,sub_rows,mass_rows,enc)
