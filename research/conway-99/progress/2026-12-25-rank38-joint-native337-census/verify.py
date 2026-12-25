"""Exact Conway rank-38 signed residue/real zonal kernel certificates. No LP solver."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
import json
from pathlib import Path

def dot(x,y):return sum(a*b for a,b in zip(x,y))
V=[x for x in product(range(7),repeat=6) if dot(x,x)%7==5]
def rels(x):
    y=tuple(-a%7 for a in x)
    return [7 if p==x else 8 if p==y else dot(p,x)%7 for p in V]
i=rels((1,2,0,0,0,0))
C=[Counter(zip(i,rels(V[i.index(k)]))) for k in range(9)]
val=[i.count(k)for k in range(9)]
assert val==[2450,2352,2400,2450,2450,2400,2352,1,1] and len(V)==16856
nums=[
[0,0,-48,(0,-49),(0,49),48,0,1,-1],
[0,49,-50,0,0,-50,49,1,1],
[0,49,50,0,0,-50,-49,1,-1],
[42,-56,-8,42,42,-8,-56,1,1],
[-98,0,48,0,0,48,0,1,1],
[0,-98,50,0,0,-50,98,1,-1],
[0,0,-48,(0,49),(0,-49),48,0,1,-1],
[98,0,48,-98,-98,48,0,1,1],val]
def mul(x,y):return x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def scale(x,c):return x[0]*c,x[1]*c
def add(x,y):return x[0]+y[0],x[1]+y[1]
def lin(seq):
 out=(F(0),F(0))
 for p in seq:out=add(out,p)
 return out
PHI=[]
for row in nums:
    p=[scale(x if isinstance(x,tuple) else (x,0),F(1,v))for x,v in zip(row,val)]
    P=[lin(scale(mul(p[i],p[j]),n)for (i,j),n in c.items()) for c in C]
    a=P[7]
    assert a[0]>0 and a[1]==0 and P==[mul(a,x) for x in p] and p[7]==(1,0)
    PHI.append(p)
lo=F(14142135623730950488,10**19);hi=lo+F(1,10**19)
assert lo**2<2<hi**2
def upper(x):return x[0]+x[1]*(hi if x[1]>=0 else lo)
def gp(t,a,degree):
    x=t/a
    if not degree:return F(1)
    u,v=F(1),x
    for k in range(1,degree):u,v=v,((2*k+41)*x*v-k*u)/(k+41)
    return v
def labs(r,b,absent):
    a=26-F(r,2); out=[]
    for d in range(7,42):
        if 2*d in absent:continue
        t=a-d
        if b and (t<0 or 4*a-2*d<14 or 4*a-2*d in absent):continue
        if not b and r+d>41:continue
        k=(t.numerator*pow(t.denominator,-1,7))%7
        out.append((d,t,k))
        if k==5 and d>=14:out.append((d,t,7))
        if k==2 and 4*a-2*d>=28:out.append((d,t,8))
    return out
dual=json.loads(Path(__file__).with_name('dual.json').read_text())
cand={(14,0):114295,(14,1):105673,(21,0):9841,(21,1):11112,(28,1):313}
for r,b,R in dual:
    a=26-F(r,2)
    m={(i,j):F(w,10**6) for i,j,w in R if i!='s'}
    assert all(w>0 for w in m.values())
    for (i,j) in m:assert not b or PHI[i][8][0]==(-1)**j
    fee=sum(F(w,10**6) for i,j,w in R if i=='s')
    if fee:assert r==28 and b
    for d,t,k in labs(r,b,{16,26}):
        h=lin(scale(PHI[i][k],w*gp(t,a,j))for (i,j),w in m.items())
        assert upper(h)-(fee if d==7 else 0)<=-1, (r,b,d,t,k,upper(h))
    A=1+sum(m.values());cap=cand[(r,b)]
    assert A+fee*F(420,cap+1)<cap+1
    if fee:assert A<307
    print('r',r,'charged sum' if b else 'neutral difference','whole-axis upper',cap,'no-Fano bound' if fee else '', int(A) if fee else '')
# Four-multiplier neutral-056 kernel, valid even if raw 016 or 026 is present.
W=[F(106425,1381),F(31175,4143),F(152048,12429),F(40544,1381)]
A=1+sum(W)
def coeff(t,k):
    c=sum(w*upper(PHI[i][k]) for i,w in zip((0,4,5),W))+W[-1]*gp(t,F(12),2)
    return c+1
fees={}
for d,t,k in labs(28,False,set()):
    f=coeff(t,k)
    if t in (-1,4,5):fees[t]=max(fees.get(t,0),f)
    else:assert f<=0
assert set(fees)=={-1,4,5} and all(x>0 for x in fees.values())
assert A+140*fees[5]/135<135 and A<128
print('unrestricted neutral-056 quadratic: A=',A,'fees[5,4,-1] upper=',
      *(fees[k] for k in (5,4,-1)))
# High actual charged-381: no raw016 leaves all W line products +/-6.
assert [(x,(68-x)//1) for x in range(0,69,2) if 14<=x//2<=(68-x)//2 and (x//2)%2==0 and (68-x)//2>=14 and x//2!=16]==[(28,40)]
assert (34-6-6+6)//4==7 and (-6*4)//4==-6
assert 2*(26-F(42,2))<14 and 2*(26-F(35,2))==17
assert 12406-8428==3978
print('PASS: exact signed relation projectors, trace prices, high neutral/charged capacities.')

