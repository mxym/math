"""Exterior contacts at a single nonconcurrent matched octad."""
from pathlib import Path
from fractions import Fraction as F
from math import lcm
from itertools import product,permutations,combinations
from collections import Counter
import json
assert __debug__
q={0:17}
q.update({(1<<i)|(16<<j):1 if i==j else 6 for i,j in product(range(4),repeat=2)})
q.update({a|16*(15^a):1 for a in range(16) if a.bit_count()==2})
P={m for m,n in q.items() if n==6}
Q={m for m in q if m.bit_count()==4}
def bit(m,j):return m>>j&1
def motion(i,j):
    for p,s in product(permutations(range(4)),range(2)):
        def m(x):return sum(bit(x,k)<<(p[k%4]+4*((k//4)^s)) for k in range(8))
        yield m(i),m(j)
def population(i,j,e):
    def intersection(x,y):
        if x==y:return 22
        if x>y:return intersection(y,x)
        if x==8:return e
        if y>=8:return 1 if bit((i,j)[y-8],x) else 8
        return 1 if x//4==y//4 or x%4==y%4 else 8
    U=[[intersection(a,b) for b in range(10)] for a in range(10)]
    H=[[(9*x-44)//7 for x in row] for row in U]
    # Positive principal basis, then exact projection.
    A=[list(map(F,row)) for row in H]
    idx=[]
    for n in range(10):
        assert A[n][n]>=0
        if not A[n][n]:
            assert not any(A[n][n:]);continue
        idx.append(n)
        for a in range(n+1,10):
            r=A[a][n]/A[n][n]
            for b in range(n+1,10):A[a][b]-=r*A[n][b]
    mat=[[F(H[a][b]) for b in idx]+[F(a==b) for b in idx] for a in idx]
    for a,row in enumerate(mat):
        mat[a]=[x/row[a] for x in row]
        for b,v in enumerate(mat):
            if a!=b:mat[b]=[x-v[a]*y for x,y in zip(v,mat[a])]
    def visit(mask):
        y=[9*bit(mask,a)-2 for a in range(10)]
        v=[sum(x*y[b] for b,x in zip(idx,row[len(idx):])) for row in mat]
        return all(sum(H[a][b]*x for b,x in zip(idx,v))==y[a] for a in range(10)) and sum(y[b]*x for b,x in zip(idx,v))<=28
    X=[m for a,b in product(q,range(4)) if visit(m:=a|b<<8)]
    return U,H,X

def check(i,j,e,pack):
    U,H,X=population(i,j,e)
    def word(*bits):
        z=sum(1<<t for t in bits)
        return [int(m&z==z) for m in X]
    rows=[([int(m&255==a) for m in X],n)for a,n in q.items()]
    for y in (8,9):
        rows.append((word(y),22))
        for x in range(y):rows.append((word(x,y),U[x][y]))
    rows+=[([-t for t in r],-b) for r,b in rows]
    for x,y,z in combinations(range(10),3):
        if z>=8 and U[x][y]==U[y][z]==U[x][z]==8:
            r=word(x,y,z);rows.extend([(r,4),([-t for t in r],-3)])
    cuts,tree=pack
    for k,d in cuts:
        assert k in range(10) and len(d)==10 and d[k]==0 and all(type(x)==int for x in d)
        b=sum(d[a]*d[z]*(27*H[a][z]+H[k][a]*H[k][z]+18*(U[k][a]+U[k][z])-88)
              for a,z in product(range(10),repeat=2))
        r=[81*bit(m,k)*sum(d[a] for a in range(10) if bit(m,a))**2 for m in X]
        rows.append((r,b))
    def rec(node,branch):
        if len(node)==4:
            t,k,left,right=node
            assert 0<=t<len(X) and type(k)==int
            u=[int(m==t) for m in range(len(X))]
            return rec(left,branch+[(u,k)])+rec(right,branch+[([-v for v in u],-k-1)])
        assert len(node)==1
        lhs=[0]*len(X);rhs=0
        for r,w in node[0]:
            assert type(w)==int and w>0 and -len(branch)<=r<len(rows)
            col,b=rows[r] if r>=0 else branch[r]
            lhs=[x+w*y for x,y in zip(lhs,col)]
            rhs+=w*b
        assert min(lhs)>=0 and rhs<0
        return [(len(node[0]),-rhs)]
    return len(X),rec(tree,[])

def main():
    prices=json.loads(Path(__file__).with_name('prices.json').read_text())
    targets={(a,b,1) for a in P for b in P}|{(a,b,8) for a in P for b in Q if a&b!=a}
    covered=set();g=[];t=0
    for i,j,e in [(18,18,1),(18,20,1),(18,33,1),(18,36,1),(18,72,1),(18,60,8),(18,105,8)]:
        images={(x,y,e) for x,y in motion(i,j)}
        if e==1:images|={(y,x,e) for x,y,_ in images}
        assert images<=targets and not (images&covered)
        covered|=images
        size,leaves=check(i,j,e,prices.pop(str((i,j,e))))
        print(i,j,e,len(images),size,len(leaves),min(v for n,v in leaves))
        g+=leaves;t+=size
    assert not prices and covered==targets
    print('PASS',len(targets),'ordered cases',t,'columns',len(g),'leaves',sum(n for n,v in g),'terms, min gap',min(v for n,v in g))
if __name__=='__main__':main()
