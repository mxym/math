"""Exact checks for Fano through a 121 edge. Python 3.10+, standard library."""
from itertools import product,combinations
from math import comb

def check_core():
    # Dot-1 model of the bipartite 2-(7,4,2) design, one shore offset by 7.
    N=[set() for _ in range(14)]
    for i,j in product(range(7),repeat=2):
        if ((i+1)&(j+1)).bit_count()%2:
            N[i].add(7+j)
            N[7+j].add(i)
    count=0
    patterns=set()
    for p in range(7):
        for q in N[p]:
            count+=1
            X=N[p]-{q}
            Y=N[q]-{p}
            A=set(range(7))-Y-{p}
            B=set(range(7,14))-X-{q}
            assert all(len(I)==3 for I in (X,Y,A,B))
            assert all(len(N[v]&Y)==1 for v in X)
            assert all(len(N[v]&X)==1 for v in Y)
            assert all(len(N[v]&X)==len(N[v]&B)==2 for v in A)
            assert all(len(N[v]&Y)==len(N[v]&A)==2 for v in B)
            assert all(len(N[x]&N[y])==2 for I in (A,B) for x,y in combinations(I,2))
            assert all(len((N[x]&N[y])&J)>0 for I,J in ((A,X),(B,Y)) for x,y in combinations(I,2))
            assert all(sum(len(N[i]&(B-{b})) for i in A-{a})>=2 for a,b in product(A,B))
            for bits in product((-1,1),repeat=3):
                if sum(bits)<0:continue
                marks=dict(zip(sorted(X),bits))
                # +1 means the centered sign agrees with the Fano mark.
                for v in X:
                    y,=N[v]&Y
                    marks[y]=marks[v]
                for far,wing in ((A,X),(B,Y)):
                    for v in far:
                        vals={marks[t] for t in N[v]&wing}
                        if len(vals)==1:assert vals=={1}
                for r in range(3):
                    j=sum(bits)+r
                    pairs=(j,26-2*j,7-j)
                    patterns.add(pairs)
                    if j in (1,2):assert sum(bits)==1
                    if j<=3:
                        assert 11-j==2+2*(bits.count(-1))+6-r
    assert count==28 and patterns=={(j,26-2*j,7-j)for j in range(1,6)}
    print('28 edges, all wing and dark counts',sorted(patterns))

def capacity():
    for n,h in [(10,1),(11,2),(12,3)]:
        assert (n*n-19*n+99)//5==h
    opts=[]
    for e in range(2):
        for x in range(20):
            for y in range(2*e+1):
                if 7*x+4*y<=2*(40+2*e):
                    opts.append((x+y,e,x,y))
    assert max(opts)[0]==12
    assert all(u+v<6 or min(u,v)>=2 for u,v in product(range(-4,5),repeat=2))
    for F,budget,target in ((26,2366,170),(25,1120,171),(8,7703,17)):
        assert budget<9506
        U=budget//292
        assert (28*F-6*U+3)//4==target
        print('Fano count',F,'free 024 cap',U,'3*L20+L22 >=',target)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    check_core()
    capacity()

