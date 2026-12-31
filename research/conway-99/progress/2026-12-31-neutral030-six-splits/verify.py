"""Two independent necessary models, each with the first two or first row normalized."""
from collections import Counter
from itertools import combinations, product

def seven_minrank(n):
    off=list(combinations(range(1,n),2)); hist=Counter()
    for q in range(1<<len(off)):
        A=[[int(i!=j) for j in range(n)] for i in range(n)]
        for k,(i,j) in enumerate(off):
            if q>>k&1:A[i][j]=A[j][i]=6
        r=0
        for c in range(n):
            h=next((h for h in range(r,n) if A[h][c]),None)
            if h is None: continue
            A[r],A[h]=A[h],A[r]
            v=pow(A[r][c],-1,7)
            for h in range(r+1,n):
                t=A[h][c]*v
                if t:A[h]=[(b-t*a)%7 for a,b in zip(A[r],A[h])]
            r+=1
        hist[r]+=1
    return hist

def fixed_pair():
    V=list(product(range(7), repeat=3))
    def ip(x,y):return (x[0]*y[0]+x[1]*y[1]-x[2]*y[2])%7
    Q=[(s,w) for s in (-1,1) for w in V if (2*s+ip(w,w))%7==0]
    assert len(Q)==98
    E=[sum(1<<j for j,(t,z) in enumerate(Q) if i!=j and (s+t+ip(w,z))%7 in (1,6)) for i,(s,w) in enumerate(Q)]
    H=Counter()
    def visit(n,P):
        H[n]+=1
        while P:
            b=P&-P;P^=b;visit(n+1,P&E[b.bit_length()-1])
    visit(2,(1<<len(Q))-1)
    return H

a=seven_minrank(6);b=seven_minrank(7);h=fixed_pair()
assert a=={5:90,6:934} and b=={6:4032,7:28736} and h=={2:1,3:98,4:1344,5:3584,6:1260}
print('PASS normalized sign matrices:',dict(sorted(a.items())),dict(sorted(b.items())))
print('PASS finite fixed-pair cliques:',dict(sorted(h.items())))
