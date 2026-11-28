from fractions import Fraction as F
from math import comb
from itertools import product

def add(p,q):
    return tuple((p[i] if i<len(p) else 0)+(q[i] if i<len(q) else 0) for i in range(max(len(p),len(q))))
def smul(p,c):return tuple(c*x for x in p)
def mul(p,q):
    if not p or not q:return ()
    g=[0]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):g[i+j]+=a*b
    return tuple(g)
def pwr(p,k):
    y=(1,)
    for _ in range(k):y=mul(y,p)
    return y
def norm(p):
    return max(map(abs,p),default=0)
def eq(p,q):
    return norm(add(p,smul(q,-1)))==0
def mm(A,B):
    return tuple(tuple(sum_polys(mul(a,b) for a,b in zip(row,col)) for col in zip(*B)) for row in A)
def sum_polys(ps):
    s=()
    for p in ps:s=add(s,p)
    return s

# Exact polynomial families. q=(1+...+z^{N-1})^{R+1} and its
# (1-z)^R image are checked through independent coefficient routes.
panels=0; matrix_panels=0; rank=0
for R,N,sign in product(range(1,6),range(2,21),(1,-1)):
    q=pwr(tuple(sign**i for i in range(N)),R+1)
    p=pwr((1,-sign),R)
    y=mul(p,q)
    assert norm(q)>=F(N**(R+1),1+(N-1)*(R+1))
    expected=tuple(((-1)**(j//N))*comb(R,j//N)*sign**j for j in range((R+1)*N))
    assert y==expected and norm(y)==comb(R,R//2)
    panels+=1
    if R>=2:
        O=();I=(1,);z=(0,1);z2=(0,0,1)
        V=((I,z),(z2,add(I,mul(z,z2))))
        Vi=((add(I,mul(z,z2)),smul(z,-1)),(smul(z2,-1),I))
        U=((I,(1,1)),(O,I));Ui=((I,(-1,-1)),(O,I))
        B=((p,O),(O,pwr((1,-sign),R-1)))
        A=mm(mm(Ui,B),Vi)
        x=mm(V,((q,),(O,)))
        Y=mm(A,x)
        ref=mm(Ui,((expected,),(O,)))
        assert all(eq(v[0],w[0]) for v,w in zip(Y,ref))
        assert norm(x[0][0])==norm(q) and max(norm(v[0]) for v in Y)==norm(y)
        # Smith multiplicities: transform back to the diagonal, but
        # determinant exponent 2R-1 is strictly larger than max R.
        actual=mm(mm(U,A),V)
        assert all(eq(a,b) for row,brow in zip(actual,B) for a,b in zip(row,brow))
        assert eq(add(mul(A[0][0],A[1][1]),smul(mul(A[0][1],A[1][0]),-1)),pwr((1,-sign),2*R-1))
        matrix_panels+=1
        rank+=2*R-1>R

print("integer drift panels / mixed Smith panels / Gram-order-distinguishing panels:",panels,matrix_panels,rank)

# Fixed circular-gap scaling witness and omitted-tail boundary.
qtests=0
for k in range(1,61):
    x=tuple(range(1,k+1))+tuple(range(k-1,0,-1))
    assert norm(mul((k+1,-k),x))<=2*k and norm(x)==k
    omit=mul((1,-2),tuple(2**t for t in range(k)))
    assert omit[:-1]==(1,)+(0,)*(k-1) and omit[-1]==-(2**k)
    qtests+=1
print("inverse-gap near-singular tents / omitted-tail boundary checks:",qtests,qtests)

# Blaschke Wiener norm exact tail sum, including interior pole zero.
btests=0
for a,b in product(range(-20,21),range(1,24)):
    if abs(a)>=b:continue
    rho=F(a,b);u=abs(rho)
    c=[-rho]+[(1-u*u)*rho**k for k in range(7)]
    remaining=(1-u*u)*u**7/(1-u)
    assert sum(map(abs,c))+remaining==1+2*u<=3
    btests+=1
print("exact one-factor Blaschke norm formulas:",btests)
