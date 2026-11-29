#!/usr/bin/env python3
"""Independent finite fixtures; they test the gauge identities, not the analytic theorem."""
from fractions import Fraction as F
from itertools import product
from math import exp, log, pi, sqrt, fsum, prod
from random import Random
rng=Random(70241)

def det(M):
    M=[list(map(F,row)) for row in M]
    a=F(1)
    for j in range(len(M)):
        v=next((i for i in range(j,len(M)) if M[i][j]),None)
        if v is None: return F(0)
        if v!=j:
            M[v],M[j]=M[j],M[v]
            a=-a
        a*=M[j][j]
        for i in range(j+1,len(M)):
            c=M[i][j]/M[j][j]
            for k in range(j+1,len(M)):
                M[i][k]-=c*M[j][k]
            M[i][j]=0
    return a

def center(x):
    return x-((x+F(1,2))//1)

def project(X,p,r):
    rows=[F(sum(row),r) for row in X]
    cols=[F(sum(X[i][j] for i in range(p)),p) for j in range(r)]
    mu=F(sum(rows),p)
    return [[X[i][j]-rows[i]-cols[j]+mu for j in range(r)] for i in range(p)]

norm=lambda X: sum(a*a for row in X for a in row)
geos=trace=0
for p in range(2,9):
    for r in range(2,9):
        B=[[1*(i==k) for i in range(p)] + [1*(j==l) for j in range(1,r)]
           for k,l in product(range(p),range(r))]
        gram=[[sum(row[i]*row[j] for row in B) for i in range(p+r-1)] for j in range(p+r-1)]
        assert det(gram)==r**(p-1)*p**(r-1)
        for z in range(40):
            A=[F(rng.randrange(17),17) for i in range(p)]
            V=[F(rng.randrange(17),17) for j in range(r)]
            M=[[center(a+b) for b in V] for a in A]
            E=norm(M)
            S=[]
            for j in range(r):
                x=[M[i][j] for i in range(p)]
                y=[center(M[0][s]-M[0][j]) for s in range(r)]
                assert all(center(x[i]+y[k])==M[i][k]
                           for i,k in product(range(p),range(r)))
                S.append(r*sum(z*z for z in x)+p*sum(z*z for z in y))
            assert min(S)<=5*E
            for i,j in product(range(p),range(r)):
                a=norm([M[i]])
                b=sum(M[k][j]**2 for k in range(p))
                assert (p*r)*M[i][j]**2<=3*(p*a+r*b+E)
                geos+=1
            W=[[a+b-sum(V)/r for b in V] for a in A]
            assert sum(z**4 for row in W for z in row)<=8*r*sum(a**4 for a in A)+128*p*sum(b**4 for b in V)
            X=[[rng.randrange(-5,6) for _ in range(r)] for _ in range(p)]
            Y=project(X,p,r)
            tr=sum(X[i][j]*X[k][l]*(p*(i==k)-1)*(r*(j==l)-1)
                   for i,j,k,l in product(range(p),range(r),range(p),range(r)))
            assert tr==p*r*norm(Y)
            trace+=1

# Independent numerical comparison: periodic scalar quadrature versus a bounded
# projected integer representative sum (only low-dimensional positive fixtures).
cal=0
for p,r in ((2,2),(2,3)):
    s=p+r-1
    L=24
    for t in (1,3,7):
        tab=[sum(exp(-t*(j/L+m)**2) for m in range(-12,13)) for j in range(L)]
        part=fsum(prod(tab[(x[i]+v[j])%L] for i,j in product(range(p),range(r)))
                  for vals in product(range(L),repeat=s)
                  for x,v in [(vals[:p],(0,)+vals[p:])])/L**s
        base=(pi/t)**(s/2)/sqrt(r**(p-1)*p**(r-1))
        rhs_terms=[]
        for a in product(range(-20,21),repeat=(p-1)*(r-1)):
            X=[[a[i*(r-1)+j] if i<p-1 and j<r-1 else 0 for j in range(r)] for i in range(p)]
            rhs_terms.append(exp(-t*float(norm(project(X,p,r)))))
        rhs=fsum(rhs_terms)*base
        assert abs(part-rhs)<1e-10*max(1.,rhs)
        cal+=1

from decimal import Decimal as D,getcontext
getcontext().prec=85
shifts=0
for t0 in (1,2,5,10,20,40,60):
    t=D(t0)
    c=1+sum(2*(-t*m*m).exp() for m in range(1,18))
    a=2*t*t*sum(2*m*m*(-t*m*m).exp() for m in range(1,18))/c
    for k in range(1,41):
        z=D(k)/80
        rr=1+sum((-t*m*m).exp()*((2*t*m*z).exp()+(-2*t*m*z).exp()-2)
                 for m in range(1,18))/c
        assert 1<=rr<=(16*z*z).exp()
        if t>=16 and z<=1/t.sqrt():
            rem=rr.ln()-a*z*z
            assert abs(rem)<=2**20*t**4*(-t+2*t.sqrt()).exp()*z**4
        shifts+=1

print("PASS anchored gauge bounds, exact trace/Gram fixtures, positive integral fixtures, scalar envelopes:",
      geos,trace,cal,shifts)
