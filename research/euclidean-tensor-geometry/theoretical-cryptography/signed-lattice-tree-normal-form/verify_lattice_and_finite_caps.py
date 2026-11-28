"""Exact lattice closure and finite-semisimple-cap pressure checks."""
from fractions import Fraction as Q
from itertools import product
from math import gcd
import random

# Independent scalar answer: for seeds in Z and product xy/q,
# each prime valuation at the least seed valuation below v(q) drifts down.
def lattice_closure(q,seeds):
    g=next((abs(x) for x in seeds if x),0)
    steps=0
    while True:
        y=Q(g*g,q)
        if y.denominator!=1:
            return False,steps
        g2=gcd(g,y.numerator,*seeds)
        if g2==g:
            return True,steps
        assert g2==0 or g%g2==0 and 2*g2<=g
        g=g2
        steps+=1
scalar=0; lower_chain=0
for q in range(1,65):
    for a,b in product(range(-11,12),repeat=2):
        good,steps=lattice_closure(q,[a,b])
        assert good==(gcd(a,b)%q==0)
        scalar+=1
        lower_chain+=int(steps>0)

# Finite coordinate box for trace against two actual context classes;
# keep top type constant, so the monoid stage must catch bad b.
def capped_monoid(b):
    current={1}
    while True:
        reached={x*b for x in current}|current
        if b==1:
            if any(abs(1+x)>2 for x in reached): return False
        elif any(max(abs(1+x),abs(1+b*x))>2 for x in reached):
            return False
        if reached==current: return True
        current=reached
for b in range(-97,98):
    assert capped_monoid(b)==(-1<=b<=1)

# In Q(sqrt(2)), Minkowski max for a+b*sqrt(2) is |a|+sqrt(2)*|b|.
def mul(x,y):
    a,b=x; c,d=y
    return a*c+2*b*d,a*d+b*c
def cap(x,n):
    a,b=map(abs,x)
    return a<=n and 2*b*b<=(n-a)**2
def embeddings_caps(x,n):
    # Exact comparison of a + b sqrt(2) to an integer, compared independently
    # at the two choices of sign for b and for the overall expression.
    a,b=x
    def leq(c,d):
        if d==0: return c<=n
        if d>0: return n>=c and 2*d*d<=(n-c)**2
        return n>=c or (c-n)**2<=2*d*d
    return all(leq(u*a,v*b) for u,v in product((-1,1),repeat=2))
minkowskis=0
for n in range(1,29):
    for a,b in product(range(-30,31),repeat=2):
        assert cap((a,b),n)==embeddings_caps((a,b),n)
        minkowskis+=1
assert [x for x in product(range(-3,4),repeat=2) if cap(x,1)]==[(-1,0),(0,0),(1,0)]
beta=(-1,1); z=(1,0)
for _ in range(10):
    z=mul(z,beta)
    assert not cap(z,1)

# Genuine three-coordinate integer evaluation, with a nontrivial bounded radical
# coordinate b that the derivative row must retain. Input is additionally
# represented in a rational triangular conjugate to pressure denominators.
def plain(op,children):
    if op=="A": return (1,0,0)
    if op=="B": return (1,1,0)
    c,b,m=children[0]
    if op=="U": return c,b,m+c
    if op=="R": return c,c,m
    if op=="S": return c,0,m
    d,e,n=children[1]
    return c*d,b*e,m*d+c*n-b*e
def trans(x):
    c,b,m=x
    return c+Q(b,3),Q(b,5),m+Q(c,7)
def inv(v):
    s,t,u=v
    b=5*t
    c=s-Q(b,3)
    return c,b,u-Q(c,7)
def conjugate(op,children):
    vals=tuple(inv(x) for x in children)
    return trans(plain(op,vals))
rng=random.Random(500003)
def tree(depth):
    op=rng.choice("AB" if not depth else "ABUURSJJJ")
    return op,tuple(tree(depth-1) for _ in range(2 if op=="J" else int(op in "URS")))
def eval_plain(t):
    return plain(t[0],tuple(eval_plain(u) for u in t[1]))
def eval_conjugate(t):
    return conjugate(t[0],tuple(eval_conjugate(u) for u in t[1]))
trees=0; derivatives=set()
for _ in range(360):
    t=tree(6)
    v=eval_plain(t)
    assert inv(eval_conjugate(t))==v
    c,b,m=v
    assert c==1 and b in (0,1) and isinstance(m,int)
    cols=[plain("J",(tuple(int(j==i) for j in range(3)),v)) for i in range(3)]
    graded=tuple(cols[i][i] for i in range(3))
    assert graded==(1,b,1)
    derivatives.add(graded)
    trees+=1
assert derivatives=={(1,0,1),(1,1,1)}
print("scalar lattice closures:",scalar,"; strict inclusion chains:",lower_chain)
print("finite trace-monoid tests:",195,"; exact quadratic Minkowski tests:",minkowskis)
print("rational-coordinate integer trees:",trees,"; distinct same-top derivative actions:",len(derivatives))
