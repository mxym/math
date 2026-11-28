"""Direct quaternion direction enumeration, independent of generator closure."""
from fractions import Fraction
from itertools import combinations, product
from math import gcd

basis = tuple(tuple(int(i==j) for i in range(4)) for j in range(4))

def canonical(x):
    x = tuple(x)
    g = gcd(*x)
    if next(a for a in x if a) < 0:
        g = -g
    return tuple(a//g for a in x)

def mult(x,y):
    a,u = x[0],x[1:]
    b,v = y[0],y[1:]
    cross = tuple(u[(i+1)%3]*v[(i+2)%3]-u[(i+2)%3]*v[(i+1)%3]
                  for i in range(3))
    return (a*b-sum(c*d for c,d in zip(u,v)),) + tuple(
        a*v[i]+b*u[i]+cross[i] for i in range(3))

def star(x):
    return (x[0],)+tuple(-a for a in x[1:])

D=set()
for weight in (1,2,4):
    for nz in combinations(range(4),weight):
        for signs in product((1,-1),repeat=weight-1):
            x=[0]*4
            for i,e in zip(nz,(1,)+signs):
                x[i]=e
            D.add(tuple(x))
assert len(D)==24
assert all(canonical(mult(q,r)) in D for q,r in product(D,repeat=2))
rotations=set()
for q in D:
    conj=tuple(mult(mult(q,e),star(q)) for e in basis[1:])
    n2=sum(x*x for x in q)
    assert all(v[0]==0 and sum(abs(x) for x in v[1:])==n2 for v in conj)
    assert len({next(i for i,x in enumerate(v) if x) for v in conj})==3
    rotations.add(tuple(x//n2 for v in conj for x in v[1:]))
assert len(rotations)==24
print("quaternion directions: 24; products checked: 576; axis rotations: 24")

def apply(left,right,reverse,x):
    return mult(mult(left,star(x) if reverse else x),star(right))

def rref(words):
    M=[list(map(Fraction,w)) for w in words]
    k=0
    for j in range(4):
        i=next((i for i in range(k,len(M)) if M[i][j]),None)
        if i is None:
            continue
        M[k],M[i]=M[i],M[k]
        M[k]=[x/M[k][j] for x in M[k]]
        for i, row in enumerate(M):
            if i!=k:
                M[i]=[x-row[j]*y for x,y in zip(row,M[k])]
        k+=1
        if k==len(M): break
    assert k==len(M)
    return tuple(tuple(r) for r in M)

tests=(((1,2,3,5),),((1,0,1,2),(0,1,3,7)),((-2,1,0,0),(-3,0,1,0),(-5,0,0,1)))
whole=[set() for _ in tests]
positive=[set() for _ in tests]
operators=set()
for q,r,reverse in product(D,D,(False,True)):
    cols=tuple(apply(q,r,reverse,e) for e in basis)
    key=canonical(c for col in cols for c in col)
    assert key not in operators
    operators.add(key)
    for j,T in enumerate(tests):
        obj=rref([apply(q,r,reverse,e) for e in T])
        whole[j].add(obj)
        if not reverse: positive[j].add(obj)
assert len(operators)==1152
assert list(map(len,whole))==[1152]*3
assert list(map(len,positive))==[576]*3
print("quaternion projective operators: 1152; RREF orbits: 1152/1152/1152 and 576/576/576")

def phi(n):
    return sum(gcd(j,n)==1 for j in range(1,n+1))
small2=tuple(n for n in range(1,2*2**2+1) if phi(n)<=2)
small4=tuple(n for n in range(1,2*4**2+1) if phi(n)<=4)
assert small2==(1,2,3,4,6)
assert small4==(1,2,3,4,5,6,8,10,12)
squared=tuple(n for n in range(1,13) if n//gcd(2,n) in small2)
assert squared==(1,2,3,4,6,8,12)
class_sums={1+sum(C[i] for i in range(4) if mask>>i&1)
            for C in [(15,20,12,12)] for mask in range(16)}
assert {s for s in class_sums if 60%s==0}=={1,60}
print("rotation degree filters: 5 pure, 9 quartic, 7 squared; icosahedral normal sizes: 1/60")

# D_8 index-two character choices with odd generator rotation.
# (a,b) denotes r^a s^b. The sign character is (-1)^(a+eps*b).
def dmul(x,y):
    return ((x[0]+(-1)**x[1]*y[0])%8,(x[1]+y[1])%2)
d8=list(product(range(8),range(2)))
count=0
for eps1,eps2 in product(range(2),repeat=2):
    def inH(x,y):
        return (x[0]+eps1*x[1]-y[0]-eps2*y[1])%2==0
    assert sum(inH(x,y) for x,y in product(d8,repeat=2))==128
    rot=(1,0)
    ref=(1-eps2,1)
    ref_times_inverse_rot=dmul(ref,(7,0))
    assert inH(rot,rot) and inH((0,0),ref_times_inverse_rot)
    assert inH(rot,ref) and dmul(ref_times_inverse_rot,rot)==ref
    assert dmul(ref_times_inverse_rot,ref_times_inverse_rot)==(0,0)
    count+=1
print("dihedral coupling tables: 4 index-two characters, 128 pairs each")
