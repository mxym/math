from fractions import Fraction as F
from itertools import permutations,product
from collections import Counter
from math import floor
def dot(a,b): return sum(x*y for x,y in zip(a,b))
vecs=set(permutations((1,-1,0)))
radii={-2:F(173,15),-1:F(347,35),1:F(547,75),2:F(177,35)}
roots={-2:[9,15,16,20],-1:[9,15,16],1:[9],2:[9]}
def add(a,b):
    return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))]
def scale(a,b): return [u*b for u in a]
def polyprod(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b): c[i+j]+=v*w
    return c
def at(a,x):return sum(u*x**i for i,u in enumerate(a))
def gegen(d,n):
    P=[[F(1)],[F(0),F(1)]]
    for j in range(1,n):
        P.append(scale(add([0]+scale(P[-1],2*j+d-2),scale(P[-2],-j)),F(1,j+d-2)))
    assert all(at(p,1)==1 for p in P)
    return P
def spherical(t):
    R=radii[t]; ds=roots[t]; a=[F(1)]
    for d in ds: a=polyprod(a,[d/R-1,F(1)])
    assert all(at(a,1-d/R)<=0 for d in range(9,min(20,floor(2*R))+1) if d!=13)
    P=gegen(12,len(ds)); rem=a.copy(); coeff=[0]*len(a)
    for j in range(len(a)-1,-1,-1):
        coeff[j]=rem[j]/P[j][-1]; rem=add(rem,scale(P[j],-coeff[j]))
    assert not any(rem) and min(coeff)>=0 and coeff[0]>0
    return sum(coeff)/coeff[0]
def physical(s,t,eps,epst):
    dt=dot(s,t); xi=[x+y for x,y in zip(s,t)]; h=dot(xi,xi)
    labels=[0,1,2,0,1,2]; cells=[[2-(a==b)for b in labels]for a in labels]
    Frow=[(-3 if i//3==eps else -1)*s[a]for i,a in enumerate(labels)]
    Fcol=[(-3 if i//3==epst else -1)*t[a]for i,a in enumerate(labels)]
    ar=[-F(20*s[a]+4*t[a],96)+(-1 if i//3==eps else 1)*F(s[a],10)for i,a in enumerate(labels)]
    ac=[-F(20*t[a]+4*s[a],96)+(-1 if i//3==epst else 1)*F(t[a],10)for i,a in enumerate(labels)]
    assert all(10*ar[i]+dot(cells[i],ac)==Frow[i] for i in range(6))
    assert all(10*ac[j]+sum(cells[i][j]*ar[i] for i in range(6))==Fcol[j] for j in range(6))
    er=dot(ar,Frow)+dot(ac,Fcol); R0=15-er
    assert R0==F(163-5*dt,15)
    qp=[-xi[a] for a in labels]
    assert dot(ar,qp)+dot(ac,qp)==F(h,2)
    cr=[-F(xi[a],8)for a in labels]
    assert all(10*cr[i]+dot(cells[i],cr)==qp[i] for i in range(6))
    assert 2*dot(cr,qp)==F(h,2)
    if h:
        H=max(F(7*h,2)+2*(m*xi[0]*xi[1]+n*xi[0]*xi[2]+r*xi[1]*xi[2])for m,n,r in product(range(3),repeat=3))
        assert H>0 and R0-F(9*h*h,4)/H==radii[dt]
    else: assert R0==radii[dt]
def main():
    types=Counter()
    for s,t,eps,epst in product(vecs,vecs,range(2),range(2)):
        physical(s,t,eps,epst);types[dot(s,t)]+=1
    assert sorted(types.items())==[(-2,24),(-1,48),(1,48),(2,24)]
    caps={t:floor(spherical(t))for t in radii}
    assert caps=={-2:98,-1:38,1:5,2:2}
    assert {t:floor(14/(14-r)) for t,r in radii.items()}=={-2:5,-1:3,1:2,2:1}
    assert sum(types[t]*caps[t]for t in types)==4464
    print('PASS: 144 exact physical margin projections; signed pattern counts',caps,'unoriented absolute total 2232')
    print('rational spherical bounds:',{t:str(spherical(t))for t in radii})
if __name__=='__main__':main()
