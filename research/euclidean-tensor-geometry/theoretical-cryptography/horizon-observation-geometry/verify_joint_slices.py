"""Independent exact joint observation slices and primitive wedge heights."""
from fractions import Fraction as Q
from math import isqrt,gcd
from itertools import combinations

def mov(A,x):
    return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def adj2(A):
    a,b=A[0];c,d=A[1]
    return ((d,-b),(-c,a)),a*d-b*c
def solve_word(A,z,j,check=True):
    # Canonical representative for the Jordan matrix modulo its image.
    assert A==((2,1),(0,2))
    target=z;p=[]
    for _ in range(j-1):
        x,y=z
        dy=y%2;yy=(y-dy)//2
        dx=(x-yy)%2;xx=(x-yy-dx)//2
        z=xx,yy;p.append((dx,dy))
    assert max(abs(a) for a in z)<=8
    p=[z]+p[::-1]
    if check:
        w=(0,0)
        for x,y in p:w=(2*w[0]+w[1]+x,2*w[1]+y)
        assert w==target
    return p
def row(j):
    return 2**j,j*2**(j-1)
def nearest(q):return (2*q.numerator+q.denominator)//(2*q.denominator)
def accepted_suffix(x,j):
    a,b=row(j);out=a*x[0]+b*x[1];den=a*a+b*b
    y0=-out; y1=nearest(Q(-out*b*2**j,den))
    w=solve_word(((2,1),(0,2)),(y0,y1),j)
    p,q=x
    for u,v in w:p,q=2*p+q+u,2*q+v
    assert p==0
    return w
joints=prod_count=outputs=0
for j in range(1,30):
    m=isqrt(4+j*j);k=isqrt(4+(j+1)**2)
    tuples=set()
    for u in range(-m,m+1):
        for v in range(-k,k+1):
            y=v-u;t=u-j*y
            if t%2:continue
            x=(t//2,y)
            p=solve_word(((2,1),(0,2)),x,4*j+8)
            assert len(p)==4*j+8
            accepted_suffix(x,j);accepted_suffix(x,j+1)
            assert (2*x[0]+j*x[1],2*x[0]+(j+1)*x[1])==(u,v)
            tuples.add((u,v));outputs+=2
    # The joint lattice is index 2 and meets both alternating rows.
    expected=((2*(m//2)+1)*(2*k+1) if j%2==0
              else (2*m+1)*(2*(k//2)+1))
    assert len(tuples)==expected
    assert j*j<=len(tuples)<=10*(j+2)**2
    joints+=1;prod_count+=len(tuples)
print("exact near-parallel joint slices:",joints,"; integer output tuples:",prod_count,
      "; accepting suffix replays:",outputs)

def mm(A,B):
    cols=list(zip(*B))
    return tuple(tuple(sum(a*b for a,b in zip(row,c)) for c in cols) for row in A)
def minors_2(R):
    return tuple(R[0][i]*R[1][j]-R[0][j]*R[1][i]
                 for i,j in combinations(range(len(R[0])),2))
def primitive_sq(w):
    g=gcd(*w);assert g
    return sum((c//g)**2 for c in w),g
R=((1,0,1),(0,1,1));A=((2,0,0),(0,3,0),(0,0,5))
rotation=((3,-4),(4,3));rot=(1,0)
m=0
for j in range(61):
    h,g=primitive_sq(minors_2(R))
    expected=((6**j)**2+(10**j)**2+(15**j)**2)
    assert h==expected and g==1
    h,g=primitive_sq(rot);assert h==25**j and g==1
    R=mm(R,A);rot=mm((rot,),rotation)[0];m+=1
print("rank-two and equal-modulus primitive Pluecker heights:",m,m)
