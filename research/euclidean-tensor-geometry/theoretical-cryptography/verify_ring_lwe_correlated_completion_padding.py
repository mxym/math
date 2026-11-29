#!/usr/bin/env python3
"""Exact synthetic checks of the structured completion geometry only."""
from fractions import Fraction as F
from random import Random

def transpose(a):
    return [list(col) for col in zip(*a)]

def add(a,b):
    return [[x+y for x,y in zip(row,other)] for row,other in zip(a,b)]

def neg(a):
    return [[-x for x in row] for row in a]

def mul(a,b):
    bc=transpose(b)
    return [[sum(x*y for x,y in zip(row,col)) for col in bc] for row in a]

def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]

def scale(a,s):
    return [[s*x for x in row] for row in a]

def mv(a,v):
    return [sum(x*y for x,y in zip(row,v)) for row in a]

def subtract(x,y):
    return [a-b for a,b in zip(x,y)]

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def rmul(a,b):
    d=len(a)
    c=[0]*d
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            s=i+j
            c[s%d] += (1 if s<d else -1)*x*y
    return tuple(c)

def conj(a):
    return a[:1]+tuple(-x for x in a[:0:-1])

def coeff(a):
    d=len(a[0][0])
    monom=[tuple(row) for row in eye(d)]
    out=[]
    for row in a:
        powers=[transpose([rmul(x,p) for p in monom]) for x in row]
        out.extend([sum((block[j] for block in powers),[]) for j in range(d)])
    return out

def inv(a):
    n=len(a); b=[[F(x) for x in row+e] for row,e in zip(a,eye(n))]
    for j in range(n):
        k=next(k for k in range(j,n) if b[k][j])
        b[j],b[k]=b[k],b[j]
        v=b[j][j]
        b[j]=[e/v for e in b[j]]
        for k in range(n):
            if k!=j and b[k][j]:
                v=b[k][j]
                b[k]=[x-v*y for x,y in zip(b[k],b[j])]
    return [row[n:] for row in b]

def test():
    rng=Random(5326745)
    c_rot=c_gram=c_sat=c_quad=c_phase=0
    for d in (1,2,4):
        for r in (1,2):
            for trial in range(13):
                m=2*r+1+trial%2
                D,N=r*d,m*d
                basis=[tuple(row) for row in eye(d)]
                zero=(0,)*d
                ident=[[basis[0] if i==j else zero for j in range(m)] for i in range(m)]
                U,Ui=eye(N),eye(N)
                for _ in range(5):
                    i,j=rng.sample(range(m),2)
                    E=[row[:] for row in ident]
                    E[i][j]=tuple(rng.randint(-1,1) for _ in range(d))
                    Ep=coeff(E)
                    E[i][j]=tuple(-x for x in E[i][j])
                    Em=coeff(E)
                    U=mul(U,Ep)
                    Ui=mul(Em,Ui)
                assert mul(U,Ui)==eye(N)
                # Read the first 2r rows of the split coefficient map.
                A=U[:2*D]
                X=A[:D]
                bot=[]
                for l in range(r):
                    row=[]
                    for i in range(m):
                        row.append(tuple(A[l*d+D+k][i*d] for k in range(d)))
                    bot.append(row)
                Vring=transpose([[conj(x) for x in row] for row in bot])
                V=coeff(Vring)
                assert transpose(V)==A[D:]
                for i in range(m):
                    base=[A[k][i*d] for k in range(2*D)]
                    for j in range(d):
                        col=sum((list(rmul(tuple(base[k:k+d]),basis[j]))
                                 for k in range(0,2*D,d)),[])
                        assert col==[A[k][i*d+j] for k in range(2*D)]
                        c_rot+=1
                B=[row[:2*D] for row in Ui]
                assert mul(A,B)==eye(2*D)
                at=transpose(A)
                for _ in range(12):
                    alpha=[F(rng.randint(-11,11),rng.choice((1,1,2,3,5,7)))
                           for _ in range(2*D)]
                    z=mv(at,alpha)
                    assert mv(transpose(B),z)==alpha
                    assert all(x.denominator==1 for x in z)==all(x.denominator==1 for x in alpha)
                    c_sat+=1
                vx=mul(V,X)
                T=add(eye(N),vx)+neg(X)
                TtT=mul(transpose(T),T)
                expected=add(add(add(eye(N),vx),transpose(vx)),
                             mul(transpose(X),mul(add(eye(D),mul(transpose(V),V)),X)))
                assert TtT==expected
                c_gram+=1
                Igram=inv(mul(A,at))
                w2=F(7,3)
                t2=2*w2*(1+sum(k*k for row in T for k in row))
                C=add(scale(eye(N),w2),scale(TtT,-w2*w2/t2))
                for _ in range(8):
                    z=[rng.randint(-3,3) for _ in range(N)]
                    p=mv(at,mv(Igram,mv(A,z)))
                    zperp=subtract(z,p)
                    assert mv(A,zperp)==[0]*(2*D) and dot(p,zperp)==0
                    off=mv(at,[rng.randint(-2,2) for _ in range(2*D)])
                    zp=[i+j for i,j in zip(z,off)]
                    assert subtract(zp,mv(at,mv(Igram,mv(A,zp))))==zperp
                    assert mv(TtT,zperp)==zperp
                    assert mv(C,zperp)==[w2*(1-w2/t2)*x for x in zperp]
                    assert dot(mv(C,p),zperp)==0
                    assert dot(mv(C,p),p)>=w2*dot(p,p)/2
                    c_quad+=1
                    alpha=[F(rng.randint(-8,8),17) for _ in range(2*D)]
                    ph=mv(at,alpha)
                    dist2=sum(min(x%1,1-x%1)**2 for x in ph)
                    kept=sum(x*x for x in ph if abs(x)<=F(1,2))
                    assert dist2>=kept
                    c_phase+=1
    print("PASS adjoint rotations, completions, saturation, row/kernel forms, phase trimming:",
          c_rot,c_gram,c_sat,c_quad,c_phase)

if __name__=="__main__":
    test()
