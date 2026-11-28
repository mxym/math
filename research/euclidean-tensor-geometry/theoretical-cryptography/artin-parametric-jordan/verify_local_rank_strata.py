#!/usr/bin/env python3
"""Local maximum-minor certificates and exact Jordan tensors, over Q(i)."""
from fractions import Fraction as F
from math import prod
from itertools import product

Z=(F(0),F(0)); U=(F(1),F(0))
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def neg(x):return (-x[0],-x[1])
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def scale(a,x):return (a*x[0],a*x[1])
def epow(u,k):
    v=U
    for i in range(k):v=mul(v,u)
    return v
def nonzero(x):return bool(x[0] or x[1])
def mat(n,cols):
    return [[int((i,j) in cols) for j in range(n)] for i in range(n)]
def eye(n):return mat(n,{(i,i) for i in range(n)})
def matrix_mul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def power(a,k):
    u=eye(len(a))
    for _ in range(k):u=matrix_mul(u,a)
    return u
def evaluate(A,u):
    v=[[Z for r in A[0]] for _ in A[0]]
    for a in reversed(A):
        v=[[add(mul(x,u),(c,F(0))) for x,c in zip(row,s)] for row,s in zip(v,a)]
    return v
def realpart(a):return [[x for x,y in r] for r in a]
def actual(a):
    R=realpart(a);I=[[y for x,y in r] for r in a]
    return [r+[-x for x in i] for r,i in zip(R,I)]+[i+r for r,i in zip(R,I)]
def elim(a):
    A=[list(map(F,r)) for r in a]; ids=list(range(len(A))); rows=[]; cols=[]
    k=0
    for j in range(len(A[0])):
        i=next((i for i in range(k,len(A)) if A[i][j]),None)
        if i is None:continue
        A[k],A[i]=A[i],A[k];ids[k],ids[i]=ids[i],ids[k]
        rows.append(ids[k]);cols.append(j)
        for h in range(k+1,len(A)):
            if not A[h][j]:continue
            s=A[h][j]/A[k][j]
            A[h]=[x-s*y for x,y in zip(A[h],A[k])]
        k+=1
        if k==len(A):break
    return len(cols),rows,cols
def det(m):
    a=[list(map(F,r)) for r in m];s=F(1)
    for j in range(len(a)):
        i=next((i for i in range(j,len(a)) if a[i][j]),None)
        if i is None:return F(0)
        if i!=j:a[i],a[j]=a[j],a[i];s=-s
        s*=a[j][j]
        for k in range(j+1,len(a)):
            c=a[k][j]/a[j][j];a[k]=[x-c*y for x,y in zip(a[k],a[j])]
    return s
def cert(A,k):
    d=len(A[0]); m=(len(A)-1)*k*d
    vals=[power(realpart(evaluate(A,(F(u),F(0)))),k) for u in range(m+1)]
    r,i,j=max((elim(a) for a in vals),key=lambda x:x[0])
    if not r:return r, lambda t:U
    tests=[det([[a[x][y] for y in j] for x in i]) for a in vals]
    assert any(tests)
    def p(t):
        o=Z
        for u,y in enumerate(tests):
            if not y:continue
            e=U
            for w in range(m+1):
                if w!=u:e=mul(e,scale(F(1,u-w),add(t,(-F(w),F(0)))))
            o=add(o,scale(y,e))
        return o
    return r,p
def blocks(A):
    dim=len(A);R=actual(A)
    ranks=[dim]
    for k in range(1,dim+1):
        r=elim(power(R,k))[0]
        assert not r%2
        ranks.append(r//2)
        if r==0:break
    assert ranks[-1]==0
    ranks.append(0)
    return [j for j in range(1,len(ranks)-1)
            for _ in range(ranks[j-1]-2*ranks[j]+ranks[j+1])]
def nilstd(bs):
    links=[];p=0
    for d in bs:
        links.extend((p+j+1,p+j) for j in range(d-1));p+=d
    return [[(F(c),F(0)) for c in r] for r in mat(p,set(links))]
def tsum(a,b):
    n,m=len(a),len(b)
    return [[add(a[i][j] if k==l else Z,b[k][l] if i==j else Z)
             for j,l in product(range(n),range(m))]
            for i,k in product(range(n),range(m))]

def main():
    # Algebra with basis 1,x,y,w and x^2=y^2=w, xy=0, w annihilating x,y,w.
    X=mat(4,{(1,0),(3,1)}); Y=mat(4,{(2,0),(3,2)}); zero=mat(4,set())
    P=[X,Y]; P2=[X,zero,Y]
    # Q[z]/(z^3), with (1-t)z.
    W=mat(3,{(1,0),(2,1)}); Q=[W,[[-c for c in r] for r in W]]
    certs={(i,k):cert(A,k) for i,A in enumerate([P,P2,Q])
           for k in range(1,len(A[0])+1)}
    ip=(F(0),F(1)); im=(F(0),F(-1))
    t1=(F(1),F(0)); both=(F(1,2),F(1,2))
    assert not nonzero(certs[0,2][1](ip)) and not nonzero(certs[0,2][1](im))
    assert not nonzero(certs[2,1][1](t1))
    assert blocks(evaluate(P,ip))==[2,2]
    assert blocks(evaluate(P2,both))==[1,3]
    assert blocks(evaluate(P,(F(2),F(0))))==[1,3]
    params=[(F(k),F(0)) for k in range(-3,4)]+[ip,im,both,(F(1),F(2))]
    panels=0;tensors=0
    for u in params:
        for i,A in enumerate([P,P2,Q]):
            a=evaluate(A,u)
            for k in range(1,len(a)+1):
                r,p=certs[i,k]
                got=elim(power(actual(a),k))[0]//2
                assert got<=r and (not nonzero(p(u)) or got==r)
                panels+=1
        for A in (P,P2):
            a,b=evaluate(A,u),evaluate(Q,u)
            assert blocks(tsum(a,b))==blocks(tsum(nilstd(blocks(a)),nilstd(blocks(b))))
            tensors+=1
    print(panels,"local rank certificates,",tensors,
          "tensor Jordan profiles, genuine nonreal rank drop PASS")
if __name__=="__main__":main()
