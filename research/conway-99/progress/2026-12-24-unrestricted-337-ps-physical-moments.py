"""Exact graph-specific harmonic bounds for root/remote-triangle bins in an SRG(99,14,1,2).
No files, NumPy, or solver needed. Author: Zhang, Yongxian."""
from fractions import Fraction as F
from math import prod
from itertools import product
d=40; R=F(766,37)
def dot(u,v): return sum(x*y for x,y in zip(u,v))
def mv(a,u): return [dot(v,u) for v in a]
def solve(a,b):
    m=[list(map(F,row))+[F(v)] for row,v in zip(a,b)]; n=len(m)
    for i in range(n):
        j=next(j for j in range(i,n) if m[j][i])
        m[i],m[j]=m[j],m[i]; t=m[i][i]; m[i]=[e/t for e in m[i]]
        for j in range(n):
            if j!=i:
                t=m[j][i]; m[j]=[p-t*q for p,q in zip(m[j],m[i])]
    return [r[-1] for r in m]
def powers(k,i,j):
    a=int(i!=j and i!=0 and j!=0); u=int(i==j)
    return (u,a,12*u-a+2,13*a-12*u+26)[k]
def base(i,j,k,es):
    if i>j:return base(j,i,k,es)
    if i==0:return (99 if j==0 else 1 if j<=4 else 14 if j<=8 else 2)*14**k
    if j<=8:return powers(k+(i>4)+(j>4),(i-1)%4,(j-1)%4)
    if i<=8:
        t=(i-1)%4; a=2*int(t==0 or t==j-8)
        return (0,a,4-a)[k+(i>4)]
    return (2*int(i==j)) if k==0 else es[i-9][j-9]
def unit(i): return [int(j==i) for j in range(12)]
def sub(x,*ys): return [a-sum(zz) for a,*zz in zip(x,*ys)]
rs=[unit(i) for i in range(9,12)]; U=sub(unit(5),*rs)
vs=[sub(unit(6+i),*(unit(2+j) for j in range(3) if j!=i),rs[i]) for i in range(3)]
gs=rs+[U]+vs+[sub(unit(0),*map(unit,range(1,5)),*rs,U,*vs)]
n=[2,2,2,8,10,10,10,51]; cs=[F(i,37) for i in [-31]*3+[-23]+[-16]*3+[-8]]
off=[[28 if i==j else -8 if i and j else 1 for j in range(4)] for i in range(4)]
ro=[[1-9*int(i<4 if t==0 else (i==t-1 or i==t+3)) for t in range(4)] for i in range(8)]
a=[[(1-dot(v,solve(off,w)))/63 for w in ro] for v in ro]; psi=[a[i][i]+F(3,7) for i in range(8)]
def hk(k,t,a):
    if k==1:return t
    if k==2:return t*t-a/d
    if k==3:return t*t*t-3*a*t/(d+2)
    raise ValueError(k)
def run(x,y,z,r0,u):
    es=[[0,x,y],[x,0,z],[y,z,0]]; baseA=[[base(i,j,1,es) for j in range(12)] for i in range(12)]
    E=[[dot(g,mv(baseA,h)) for h in gs] for g in gs]
    assert all(sum(E[i])==14*n[i]-sum((1-v)//9 for v in ro[i])*n[i] for i in range(8))
    def mat(k):
        return [[n[i]*n[j]*hk(k,a[i][j],psi[i]*psi[j])+int(i==j)*n[i]*(hk(k,psi[i],psi[i]**2)-hk(k,a[i][i],psi[i]**2))+E[i][j]*(hk(k,a[i][j]-F(1,7),psi[i]*psi[j])-hk(k,a[i][j],psi[i]*psi[j])) for j in range(8)] for i in range(8)]
    ma={k:mat(k) for k in (1,2,3)}
    assert all(sum(v)==0 for v in ma[1])
    assert E[-1][-1] == 2*(177+x+y+z)
    cc={};ll={}
    for k in (2,3):
        cc[k]=[];ll[k]=[]
        for i,c in enumerate(cs):
            lo,md,hi=(hk(k,F(t)-c,R*psi[i]) for t in (-1,0,1))
            cc[k].append(n[i]*(md-c*(lo-md))+int(i==7)*(hi+lo-2*md)); ll[k].append(md-lo)
    aa,bb,zz=[R-i for i in [r0,u,u+1]]
    l2=-(aa+bb+zz); l1=aa*bb+aa*zz+bb*zz+3*R**2/(d+2); f0=-aa*bb*zz+l2*R**2/d
    assert min(l1,l2,f0)>0
    ids=[(2,i) for i in range(7)]+[(3,i) for i in range(8)]
    coeff={2:l2,3:F(1)}
    gram=[[ll[k][i]*ll[l][j]*ma[1][i][j]/l1 + (ma[k][i][j]/coeff[k] if k==l else 0) for l,j in ids] for k,i in ids]
    v=[cc[k][i] for k,i in ids]; w=solve(gram,v); assert mv(gram,w)==v
    return F(r0*u*(u+1))/(f0+dot(w,v))
if __name__=='__main__':
    es=[(0,0,0),(1,0,0),(1,1,0),(1,1,1),(2,0,0)]
    for r,u,expected in [(18,24,485),(19,25,222),(20,29,123)]:
        vals=[run(*e,r,u) for e in es]
        assert max(vals).__floor__()==expected
        print(r,[v.__floor__() for v in vals],max(vals),expected)
