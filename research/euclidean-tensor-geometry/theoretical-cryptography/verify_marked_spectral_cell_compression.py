"""Exact replay of compressed Chebyshev residuals and cubic cell tests."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

def bit(x,j):
    return (x>>j)&1

def dot(x,y):
    return sum((a*b for a,b in zip(x,y)),F(0))

def minus(x,y):
    return [a-b for a,b in zip(x,y)]

def addx(k,x,l,y):
    return [k*a+l*b for a,b in zip(x,y)]

def unit(n,j):
    return [F(int(i==j)) for i in range(n)]

M,D=5,4
def clock():
    hs=[0,0,1,0,1]
    controls=[(),(0,),(0,1),(1,),()]
    A=[{} for _ in range(M*D)]
    for t,h in enumerate(hs):
        for x,b in product(range(D),range(2)):
            y=(x&~(1<<h))|(b<<h)
            u=t*D+x
            v=((t+1)%M)*D+y
            ph=int(bool(controls[t]) and all(bit(x,i) for i in controls[t]))
            A[u][v]=A[v][u]=1-2*(ph^(bit(x,h)*b))
    return A

def mat(A,v):
    return [sum((w*v[j] for j,w in row.items()),F(0)) for row in A]

def lift(U,z):
    return [sum((w*v[j] for w,v in zip(z,U)),F(0))
            for j in range(len(U[0]))]

def compress(U,z):
    return [dot(v,z) for v in U]

def mat_dense(A,v):
    return [dot(r,v) for r in A]

def dense_transpose(A):
    return list(map(list,zip(*A)))

def chart_cases():
    A=clock()
    for flips in range(8):
        # Each full cell is an affine plane with a quadratic sign.
        # Keep the marked time-zero point as a singleton.
        U=[unit(M*D,0)]
        U.extend(unit(M*D,j) for j in range(1,D))
        for t in range(1,M):
            a=[F(0)]*(M*D)
            for x in range(D):
                q=(bit(x,0)*bit(x,1))^(bit(flips,t%3)*bit(x,1))
                a[t*D+x]=F(1-2*q,2)
            U.append(a)
        K=len(U)
        assert all(dot(a,b)==int(i==j)
                   for i,a in enumerate(U) for j,b in enumerate(U))
        B=dense_transpose([compress(U,mat(A,v)) for v in U])
        C=dense_transpose([compress(U,mat(A,mat(A,v))) for v in U])
        # Gauge-free length-2 path enumeration against the matrix product.
        for i,j in product(range(K),repeat=2):
            v=sum((a*s*r*U[j][w]
                   for u,a in enumerate(U[i]) if a
                   for h,s in A[u].items() for w,r in A[h].items()),F(0))
            assert C[i][j]==v
        h0=unit(K,0)
        h1=mat_dense(B,h0)
        v0=unit(M*D,0)
        v1=mat(A,v0)
        r0=minus(mat(A,lift(U,h0)),lift(U,mat_dense(B,h0)))
        assert minus(v1,lift(U,h1))==r0
        for k in range(1,10):
            ah=mat_dense(B,h1)
            r=minus(mat(A,lift(U,h1)),lift(U,ah))
            assert dot(r,r)==dot(h1,mat_dense(C,h1))-dot(ah,ah)
            nh=addx(2,ah,-8,h0)
            nv=addx(2,mat(A,v1),-8,v0)
            eq=addx(2,mat(A,minus(v1,lift(U,h1))),-8,minus(v0,lift(U,h0)))
            assert minus(nv,lift(U,nh))==addx(1,eq,2,r)
            h0,h1,v0,v1=h1,nh,v1,nv

def cubic(x):
    return int(x==7)

def cube_test():
    total=0
    for u,v,w in product(range(8),repeat=3):
        ds={0,u,v,w,u^v,u^w,v^w,u^v^w}
        d=sum((cubic(u*a^v*b^w*c) for a,b,c in product(range(2),repeat=3)))&1
        assert d==int(len(ds)==8)
        total+=1-2*d
    assert F(total,8**3)==F(11,32)

if __name__=="__main__":
    chart_cases()
    cube_test()
    print("Exact two-step cell sums, leakage norms, and forced Chebyshev error recurrence")
    print("Exact cubic three-cube expectation 11/32")
