#!/usr/bin/env python3
"""Exact coefficient, Bernstein covering, and algebraic isolator checks."""
from itertools import product
from math import comb
from fractions import Fraction as F
class P:
 def __init__(self,c):
    self.c = {k:F(v) for k,v in c.items() if v} if isinstance(c,dict) else {(0,0,0):F(c)} if c else {}
 def __add__(p,q):
    if not isinstance(q,P):q=P(q)
    d=dict(p.c)
    for k,x in q.c.items():d[k]=d.get(k,0)+x
    return P(d)
 __radd__=__add__
 def __neg__(p):return P({k:-x for k,x in p.c.items()})
 def __sub__(p,q):return p+-q
 def __rsub__(p,q):return -p+q
 def __mul__(p,q):
    if not isinstance(q,P):q=P(q)
    d={}
    for qk,x in p.c.items():
     for ql,y in q.c.items():
       k=tuple(a+b for a,b in zip(qk,ql));d[k]=d.get(k,0)+x*y
    return P(d)
 __rmul__=__mul__
 def __pow__(p,n):
    out=P(1)
    for _ in range(n):out=out*p
    return out
def bern(p):
    sizes=tuple(max(k[i] for k in p.c) for i in range(3))
    out={}
    for ij in product(*(range(n+1) for n in sizes)):
     s=F(0)
     for k,z in p.c.items():
      if not all(i>=j for i,j in zip(ij,k)):continue
      m=z
      for i,j,n in zip(ij,k,sizes):m*=F(comb(i,j),comb(n,j))
      s+=m
     out[ij]=s
    return sizes,out
def split(B,axis,sizes):
    lo={};hi={}
    axes=[[0] if i==axis else range(n+1) for i,n in enumerate(sizes)]
    n=sizes[axis]
    for k0 in product(*axes):
        k=list(k0)
        # de Casteljau
        vals=[]
        for j in range(n+1):
          k[axis]=j;vals.append(B[tuple(k)])
        for lev in range(n+1):
          k[axis]=lev;lo[tuple(k)]=vals[0]
          k[axis]=n-lev;hi[tuple(k)]=vals[-1]
          vals=[(x+y)/2 for x,y in zip(vals,vals[1:])]
    return lo,hi
def cover(p):
    sizes,B=bern(p)
    todo=[(B,0,tuple((F(0),F(1)) for i in range(3)))]
    count=0; worst=0
    while todo:
      B,d,box=todo.pop()
      if min(B.values())>=0:
        count+=1;worst=max(worst,d);continue
      if d>12:
        raise RuntimeError(("unclosed box",sizes,box,min(B.values())))
      axis=d%3;lo,hi=split(B,axis,sizes)
      u,v=box[axis];w=(u+v)/2
      mb=lambda a,b:tuple((a,b) if i==axis else x for i,x in enumerate(box))
      todo.append((lo,d+1,mb(u,w)));todo.append((hi,d+1,mb(w,v)))
    return count,worst

def require(test,message):
    if not test:raise RuntimeError(message)

x=P({(1,0,0):1});v=P({(0,1,0):1});t=P({(0,0,1):1})
y=1-x
expected={(1,2,0):(1,0),(1,2,1):(16,6),(1,2,2):(15,6),
          (2,1,0):(1,0),(2,1,1):(13,6),(2,1,2):(14,6)}
for r,s in [(1,2),(2,1)]:
  for branch in range(3):
    w=x*v*(F(1,2) if branch==2 else 1)
    L=y+w
    u=([x+y*t,y*t,w+(1-2*w)*t])[branch]
    Q=9*(u**(r+1)*L**s+(1-u)**(s+1)*x**r)-5*(x**(r+1)*L**s+y**(s+1)*x**r)
    stats=cover(Q)
    require(stats==expected[(r,s,branch)],"mixed box statistics")
    print("mixed",r,s,branch,stats)

# Same-degree quadratic upper bound when the higher-latency resource has
# at least two users and the ideal balanced comparison is not reachable.
a=F(1,2)*x
K=1+a
C=1+a*v
Q1=4*K**3+27*a**3*v**2*K**3+9*(1-a)*a**4*v**3*K**3-15*a*C**2*K+5*a*(1-a)*C**3
a=F(1,2)+F(21,100)*x
K=1+a; k=1+2*a
C=a*k+(1-2*a**2)*v
H=(1-2*a**2)*v
Q2=4*a*a*K**3*k**3+27*a*H**2*K**3*k+9*(1-a)*H**3*K**3-15*a*C**2*K*k+5*(1-a)*C**3
lo1=min(bern(Q1)[1].values())
lo2=min(bern(Q2)[1].values())
require(lo1==F(3,8) and lo2==F(247801283181,2000000000000),
        "same-degree quadratic positivity")
print("quadratic",lo1,lo2)

def critical(a):
    b=a-1
    return 2*a*(1-b**6)+3*b*b*(1-a**4)

def ratio(a):
    b=a-1
    return (a*a+b**3)/(1+a*a*b**3)

a=F(3,2)
require(critical(a)==F(-3,32),"negative derivative at 3/2")
require(critical(F(149545,100000))>0>critical(F(149546,100000)),
        "algebraic root isolator")
require(ratio(a)==F(76,41)>F(9,5),"quadratic rival is strictly lower")
# In a finer isolator, monotonicity of a^2 and (a-1)^3 bounds numerator
# and denominator separately with rational arithmetic.
a0,a1=F(1),F(3,2)
for _ in range(50):
    amid=(a0+a1)/2
    if critical(amid)>0:a0=amid
    else:a1=amid
den0=1+a0*a0*(a0-1)**3
den1=1+a1*a1*(a1-1)**3
require(F(1853788441,10**9)<(a0*a0+(a0-1)**3)/den1
        <=(a1*a1+(a1-1)**3)/den0<F(1853788442,10**9),
        "ratio isolator")
print("PASS")
