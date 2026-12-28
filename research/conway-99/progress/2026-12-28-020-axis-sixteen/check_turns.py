"""Exact turn witnesses on independent ticket pairs. No numerical libraries."""
from itertools import combinations,permutations,product
def board(p,bits):
    B=[[0]*p for _ in range(p)];it=iter(bits)
    for i in range(p):
        js=[j for j in range(p) if j!=i]
        for j in js[1:]:B[i][j]=next(it)
    return B
def score(p,B,X):
    m=1+3*p;G=[[0]*m for _ in range(m)];R=[[0]*(2*p) for _ in range(m)]
    G[0][0]=20;R[0]=[1,-1]*p
    for i in range(p):
        v=1+i
        G[v][v]=16;G[0][v]=G[v][0]=-3
        for j in range(p):
            a=2*j
            if i==j:R[v][a:a+2]=[1,-1]
            else:G[v][1+j]=-2;R[v][a:a+2]=[-1,0] if B[i][j] else [0,1]
    for j in range(2*p):
        c=1+p+j;R[c][j]=3
        for a in range(1+p):G[a][c]=G[c][a]=7*R[a][j]
        for k in range(2*p):G[c][1+p+k]=23 if k==j else 2
    norm=sum(X[i]*X[j]*G[i][j] for i in range(m) for j in range(m))
    charge=sum(X[1+p:])
    sig=[sum(X[i]*R[i][j] for i in range(m)) for j in range(2*p)]
    return norm,charge,sig
def canon(B,order):
    bits=[]
    for i in range(len(B)):
        others=[j for j in range(len(B)) if i!=j]
        for j in others[1:]:bits.append(B[order[i]][order[j]]^B[order[i]][order[others[0]]])
    return tuple(bits)
cases=[
 (3,[0,0,0],[-2,-1,-1,-1,1,0,1,0,1,0],(35,3,[0,1,0,1,0,1])),
 (3,[0,1,1],[0,1,-1,-1,0,1,0,0,0,-1],(24,0,[1,0,0,2,0,-1])),
 (3,[1,1,1],[-1,-1,-1,0,1,0,1,0,0,0],(30,2,[1,1,1,1,1,1])),
 (4,[0,0,0,0,1,1,1,0],[0,1,0,-1,-1,0,1,0,0,0,0,0,-1],(24,0,[1,0,2,1,-1,1,0,-1]))]
for p,bits,X,expect in cases:
 n,q,r=score(p,board(p,bits),X)
 assert (n,q,r)==expect
 assert n-11*q<sum(z*(z+1) for z in r) or (q==0 and n==24 and max(map(abs,r))>=2)
survive=set()
for b in product(range(2),repeat=8):
 B=board(4,b)
 if all(sum(B[i][j]!=B[i][k] for i,j,k in permutations(t) if j<k)==1 for t in combinations(range(4),3)):survive.add(b)
assert len(survive)==12
assert survive=={canon(board(4,cases[-1][1]),p) for p in permutations(range(4))}
print('PASS: only one-turn triangles may occur; no four-clique.')
