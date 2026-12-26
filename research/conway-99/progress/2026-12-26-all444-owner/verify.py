from itertools import product,combinations
from collections import Counter
P=((20,6,6),(6,20,6),(6,6,20))
M=((16,7,7),(7,20,6),(7,6,20))
# Necessary absolute products of DIFFERENT actual small vectors.
allowed = {(14,14):{1,2,4},(14,16):set(range(6)),(14,18):set(range(8)),
           (16,16):set(range(5)),(16,18):set(range(10)),(18,18):{0,1,2,3,4,5,6,7,8,10}}
def runs(A):
    rows=[]
    for i in range(3):
        alphabet=range(5,14) if A[i][i]==20 else range(7,12)
        rows.append({x for x in product(alphabet,repeat=3) if sum(x)==sum(A[i])})
    r0=[]; r1=[]; r2=[]
    for a,b in product(*rows[:2]):
        c=tuple(32-x-y for x,y in zip(a,b))
        if c not in rows[2]:continue
        U=(a,b,c); r0.append(U)
        short=[(i,j,A[i][i]+20-2*U[i][j]) for i,j in product(range(3),repeat=2)
               if A[i][i]+20-2*U[i][j] <=18]
        def dot(u,v):
            i,j,c=u;k,l,d=v
            return A[i][k]+P[j][l]-U[i][l]-U[k][j]
        if any(abs(dot(u,v)) not in allowed[tuple(sorted([u[2],v[2]]))]
               for u,v in combinations(short,2)):continue
        r1.append(U)
        if A==M and any(abs(A[0][i]-U[0][j]) not in allowed[(16,n)] 
                        for i,j,n in short if n in (16,18)): continue
        r2.append(U)
    return r0,r1,r2
def grid(m):
    vs=[(i,j) for i in range(m) for j in range(4) if j!=i]
    def dot(u,v):
        i,j=u;k,l=v
        if i==k:return 20 if j==l else 6
        return 12 if (j==k and l==i) else (10 if j==k or l==i else 11)
    return vs,[[dot(u,v) for v in vs] for u in vs]
def rk7(G):
    A=[[x%7 for x in a] for a in G];r=0
    for c in range(len(A[0])):
        p=next((j for j in range(r,len(A)) if A[j][c]),None)
        if p is None:continue
        A[r],A[p]=A[p],A[r]
        a=pow(A[r][c],-1,7);A[r]=[a*t%7 for t in A[r]]
        for j,u in enumerate(A):
            if j!=r:A[j]=[(x-u[c]*y)%7 for x,y in zip(u,A[r])]
        r+=1
    return r
r0,r1,r2=runs(P)
def pattern(i,j):
    return tuple(tuple(12 if (x,y)==(i,j) else 10 if x==i or y==j else 11
                       for y in range(3))for x in range(3))
assert sorted(r1)==sorted(pattern(i,j) for i,j in product(range(3),repeat=2))
print('pure',len(r0),len(r1),len(r2))
r0,r1,r2=runs(M)
assert r1==[((10,10,10),(11,11,11),(11,11,11))] and not r2
print('mixed',len(r0),len(r1),len(r2))
for m,t in ((2,3),(3,7),(4,9)):
    vs,G=grid(m);assert rk7(G)==t
    edges=[(vs.index((i,j)),vs.index((j,i))) for i,j in combinations(range(m),2)]
    if m>=3: assert abs(G[edges[0][0]][edges[1][0]]+G[edges[0][1]][edges[1][1]]-
                        G[edges[0][0]][edges[1][1]]-G[edges[0][1]][edges[1][0]])==3
    print('owners',m,'mod7 rank',t)
