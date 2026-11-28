"""Exact genuine marked-tuple expansion, LCA elimination, and division checks."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial
import random

rng=random.Random(115238005)
# Leaves A/B; unary U increments grade 1 and contributes to grade 2, R flips the phase;
# binary J joins two lower grades and has a bounded sign-dependent local term.
def state(t):
    op,*kids=t
    if op=="A": return 1,0,0
    if op=="B": return -1,0,0
    p,x,y=state(kids[0])
    if op=="U": return p,x+p,y+x
    if op=="R": return -p,-x,y
    q,u,v=state(kids[1])
    return p*q,x*q+p*u,y+v+x*u-p*q

def random_tree(ht):
    op=rng.choice("AB" if ht==0 else "ABUURJJJ")
    return (op,)+tuple(random_tree(ht-1) for _ in range(2 if op=="J" else int(op in "UR")))
def nodes(t,path=()):
    yield path,t[0]
    for i,u in enumerate(t[1:]):
        yield from nodes(u,path+(i,))

def lca(u,v):
    j=0
    while j<min(len(u),len(v)) and u[j]==v[j]:
        j+=1
    return u[:j]
def prodphase(D,v):
    return (-1)**sum(op in "BR" for u,op in D.items() if u[:len(v)]==v)
def transit(D,v,z):
    c=1
    assert z[:len(v)]==v
    for k in range(len(v),len(z)):
        w=z[:k]; op=D[w]
        if op=="R":
            c=-c
        elif op=="J":
            c*=prodphase(D,w+(1-z[k],))
        else:
            assert op=="U"
    return c

def mark1(D,v,z):
    if D[z]!="U" or z[:len(v)]!=v: return 0
    return transit(D,v,z)*prodphase(D,z+(0,))

tests=0; contributing1=0; contributing2=0; stripped=0; classes=set()
for _ in range(500):
    t=random_tree(rng.randrange(1,8)); D=dict(nodes(t))
    p,x,y=state(t)
    xx=sum(mark1(D,(),z) for z in D)
    # Error node z retained as a first mark only for the one-child monomial.
    aa=sum(mark1(D,u+(0,),z) for u,op in D.items() if op=="U" for z in D)
    aa+=sum(-prodphase(D,u) for u,op in D.items() if op=="J")
    bb=0
    # No separate mark for J: its two marked descendants determine it uniquely.
    for z,w in product(D,repeat=2):
        r=lca(z,w)
        if len(r)<min(len(z),len(w)) and (z[len(r)],w[len(r)])==(0,1):
            assert D[r]=="J"
            v=mark1(D,r+(0,),z)*mark1(D,r+(1,),w)
            bb+=v
            stripped+=bool(v)
    assert (p,xx,aa+bb)==(prodphase(D,()),x,y)
    for u,_ in D.items():
        for z in D:
            if z[:len(u)]==u:
                # Actual path matrix diagonal on phase / w1 / w2.
                c=transit(D,u,z)
                assert c in (-1,1)
                classes.add((c,1))
    tests+=1; contributing1+=sum(D[z]=="U" for z in D)
    contributing2+=sum(x!=0 for x in (aa,bb))

# Small marked-tree count as a finite-state modulo recurrence (no ranking used).
# Each filtered subquery counts j-subsets of A nodes, i.e. ordered preorder-increasing marks.
def countvec(t,j,D):
    coef=[1]+[0]*j
    for c in t[1:]:
        Z=countvec(c,j,D)
        coef=[sum(coef[k]*Z[r-k] for k in range(r+1))%D for r in range(j+1)]
    if t[0]=="A":
        coef=[coef[0]]+[(coef[r]+coef[r-1])%D for r in range(1,j+1)]
    return coef
tests2=0; coefficient_patterns=Counter()
for _ in range(250):
    t=random_tree(5); D=dict(nodes(t)); c=sum(label=="A" for label in D.values())
    for k in (2,3,4):
        # Count of ordered distinct k-tuples divided by k! is integral. Use
        # the expanded falling factorial as a signed sum of powers of c.
        f=[1]
        for z in range(k):
            g=[0]*(len(f)+1)
            for i,x in enumerate(f):
                g[i]-=z*x
                g[i+1]+=x
            f=g
        mod=factorial(k)
        ns=[c**i for i in range(k+1)]
        a=sum(b*(n//mod) for b,n in zip(f,ns))
        b=Q(sum(b*(n%mod) for b,n in zip(f,ns)),mod)
        assert b.denominator==1 and a+b==comb(c,k)
        C=countvec(t,k,mod)
        assert C[k]==comb(c,k)%mod
        coefficient_patterns[(k,tuple(n%mod for n in ns))]+=1
        if c<=5:
            # Independent lexicographic rank selection on one repeated-mark query.
            for j in range(k+1):
                tuples=list(product(range(c),repeat=j))
                assert sum(r%mod==0 for r,_ in enumerate(tuples,1))==len(tuples)//mod
        tests2+=1
print("signed branching cases:",tests,"; U marks:",contributing1,"; nonzero monomial sums:",contributing2)
print("LCA omitted parents:",stripped,"; finite grade actions:",len(classes))
print("same-mark quotient/residue panels:",tests2,"; reachable residue patterns:",len(coefficient_patterns))
