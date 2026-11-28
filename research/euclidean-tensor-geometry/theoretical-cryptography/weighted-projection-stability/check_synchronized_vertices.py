"""Exact synchronized vertices and generic forced-class tests on small panels."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from collections import defaultdict

def rref(a):
    a=[list(map(F,row)) for row in a]
    p=[];j=0
    if not a:return a,p
    for i in range(len(a[0])):
        u=next((k for k in range(j,len(a)) if a[k][i]),None)
        if u is None:continue
        p.append(i);a[j],a[u]=a[u],a[j]
        q=a[j][i];a[j]=[v/q for v in a[j]]
        for k in range(len(a)):
            if k!=j and a[k][i]:
                q=a[k][i];a[k]=[x-q*y for x,y in zip(a[k],a[j])]
        j+=1
        if j==len(a):break
    return a,p

def constraints(m,n,q):
    # Eliminate explicit common marginal variables, then constrain differences.
    ids=lambda a,i,j: a*m*n+i*n+j
    dim=q*m*n
    rows=[]
    for a in range(1,q):
        for i in range(m):
            u=[0]*dim
            for j in range(n):u[ids(0,i,j)]=1;u[ids(a,i,j)]=-1
            rows.append(u+[0])
        for j in range(n):
            u=[0]*dim
            for i in range(m):u[ids(0,i,j)]=1;u[ids(a,i,j)]=-1
            rows.append(u+[0])
    rows.append([int(i<m*n) for i in range(dim)]+[1])
    z,p=rref(rows)
    assert dim not in p
    return [row for row in z if any(row)],dim

def vertices(m,n,q):
    eq,h=constraints(m,n,q)
    ans=set()
    for ids in combinations(range(h),len(eq)):
        z,p=rref([[a[j] for j in ids]+[a[-1]] for a in eq])
        if p!=list(range(len(eq))):continue
        if min(a[-1] for a in z)<0:continue
        v=[F(0)]*h
        for k,i in enumerate(ids):v[i]=z[k][-1]
        ans.add(tuple(v))
    return ans

def lcm(a,b): return a//gcd(a,b)*b
def forced_classes(n,mats,v,d):
    edges=[]
    for k,A in enumerate(mats):
        for i in range(n):
            for j in range(n):
                if not v[k*n*n+i*n+j]:continue
                for row in A:
                    r=[0]*(2*n*d);r[i*d:(i+1)*d]=row
                    r[(n+j)*d:(n+j+1)*d]=[-a for a in row]
                    edges.append(r)
    rr,p=rref(edges)
    def normal(i,j):
        for a in range(d):
            z=[F(0)]*(2*n*d);z[i*d+a]=1;z[j*d+a]=-1
            for row,k in zip(rr,p):
                if z[k]:
                    w=z[k];z=[b-w*c for b,c in zip(z,row)]
            if any(z):return False
        return True
    cs=[]
    for i in range(2*n):
        for block in cs:
            if normal(i,block[0]):
                block.append(i);break
        else:cs.append([i])
    return cs

def differences(n,v,cs):
    u=[sum(v[i*n+j] for j in range(n)) for i in range(n)]
    w=[sum(v[i*n+j] for i in range(n)) for j in range(n)]
    t=u+[-x for x in w]
    return [sum(t[i] for i in b) for b in cs]

def main():
    scenarios=[
        (1,[[(1,0)],[(0,1)]],True),
        (2,[[(1,0)],[(0,1)]],False),
        (2,[[(1,0)],[(0,1)],[(1,1)]],True),
        (2,[[(1,0)],[(0,1)],[(1,0)]],False),
        (2,[[(1,0,0),(0,1,0)],[(1,0,0),(0,0,1)],[(0,1,0),(0,0,1)]],True),
        (2,[[(1,0),(0,1)],[(1,1)]],True),
        (2,[[(2,0)],[(0,3)],[(4,-5)]],True)]
    visited=checks=bad=largest=0
    for n,mats,expected in scenarios:
        d=len(mats[0][0]);q=len(mats);here=0
        for v in vertices(n,n,q):
            den=1
            for a in v:den=lcm(den,a.denominator)
            largest=max(largest,den)
            assert den<=2**(q*n*n)*(q+1)**(2*n)
            cs=forced_classes(n,mats,v,d);dd=differences(n,v,cs)
            here+=bool(any(dd));visited+=1;checks+=len(cs)
        assert (not here)==expected
        bad+=here
    print("panels / vertices / forced classes / bad vertices / largest denominator:",
          len(scenarios),visited,checks,bad,largest)
main()
