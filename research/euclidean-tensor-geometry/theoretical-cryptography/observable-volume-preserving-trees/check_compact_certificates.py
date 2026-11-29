from fractions import Fraction as F
from random import Random
from itertools import product

def norm(x):return sum(a*a for a in x)
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def minus(x,y):return tuple(a-b for a,b in zip(x,y))
def neg(x):return tuple(-a for a in x)
def conjugate(x):return (x[0],)+neg(x[1:])
def cd(x,y):
    n=len(x)//2
    if n==0:return (x[0]*y[0],)
    a,b=x[:n],x[n:];c,d=y[:n],y[n:]
    return minus(cd(a,c),cd(conjugate(d),b))+add(cd(d,a),cd(b,conjugate(c)))
def units(n):
    return [tuple(int(i==j) for i in range(n)) for j in range(n)]

U=units(8)
nonassoc=0
for a,b,c in product(U,repeat=3):
    u=cd(cd(a,b),c);v=cd(a,cd(b,c))
    assert norm(u)==1==norm(v)
    nonassoc+=u!=v
assert nonassoc>0
rng=Random(720802)
for _ in range(210):
    a,b=[tuple(F(rng.randrange(-4,5),rng.randrange(1,7)) for i in range(8)) for j in range(2)]
    assert norm(cd(a,b))==norm(a)*norm(b)
unit_family=U+[(F(3,5),F(4,5))+((0,)*6),(0,0,F(5,13),0,0,F(12,13),0,0)]
norm_maps=0
for u in unit_family:
    for left in (False,True):
        M=[cd(u,a) if left else cd(a,u) for a in U]
        assert [[sum(a*b for a,b in zip(x,y)) for y in M] for x in M]==[[int(i==j) for j in range(8)] for i in range(8)]
        norm_maps+=1
x=1;u=unit_family[-1]
for j in range(10):
    x=x*x+1;u=cd(u,u)
    assert norm(u)==1
assert x.bit_length()>500
hidden_bits=x.bit_length()

def mat(A,B):
    return tuple(tuple(sum(x*y for x,y in zip(u,v)) for v in zip(*B)) for u in A)
def trans(A):return tuple(zip(*A))
def vec(A,x):return tuple(sum(a*b for a,b in zip(u,x)) for u in A)
def inv(A):
    (a,b),(c,d)=A; det=a*d-b*c
    return ((F(d,det),F(-b,det)),(F(-c,det),F(a,det)))
def compose(g,h):
    A,b=g;B,c=h
    return (mat(A,B),add(vec(A,c),b))
I=((1,0),(0,1))
E=[I,((0,-1),(1,0)),((F(3,5),-F(4,5)),(F(4,5),F(3,5))),((1,0),(0,-1))]
aff_tests=0
for _ in range(55):
    P=((1,rng.randrange(-4,5)),(0,rng.randrange(1,6)))
    Pi=inv(P);Q=mat(trans(P),P)
    c=tuple(F(rng.randrange(-5,6),rng.randrange(1,7)) for _ in range(2))
    gs=[]
    for R in E:
        A=mat(mat(Pi,R),P);t=minus(c,vec(A,c));gs.append((A,t))
    gs+=[compose(g,h) for g,h in product(gs,repeat=2)]
    for A,t in gs:
        assert vec(A,c)==minus(c,t)
        assert mat(mat(trans(A),Q),A)==Q
        assert abs(A[0][0]*A[1][1]-A[0][1]*A[1][0])==1
        aff_tests+=1
# The nonzero translation has no center, even though L preserves every Q.
for c in product(range(-3,4),repeat=2):assert add(c,(1,0))!=c
# A shear preserves no positive-definite form, despite sharing a fixed line.
A=((1,1),(0,1))
for a,b,c in product(range(-6,7),repeat=3):
    Q=((a,b),(b,c))
    if mat(mat(trans(A),Q),A)==Q:assert a==0

# Polynomial edges with degree 3, respectively 2, pass from a root
# to child slots with degree 3, respectively 2 feature records.
degree_tests=0
for x,y in product(range(-20,21),repeat=2):
    X=[x**k for k in range(4)];Y=[y**k for k in range(3)]
    assert 2*X[3]*Y[2]+X[2]*Y[0]+X[0]*Y[1] == 2*x**3*y*y+x*x+y
    degree_tests+=1
print("Octonion unit triples / unequal bracketings / rational norm products / unit context matrices:",512,nonassoc,210,norm_maps)
print("Hidden final bit length / affine center-and-form tests / acyclic degree lifts:",hidden_bits,aff_tests,degree_tests)
