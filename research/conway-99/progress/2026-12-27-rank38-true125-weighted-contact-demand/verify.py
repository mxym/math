"""Exact finite checks for the clean-square weighted contact theorem. Python 3 stdlib."""
from itertools import combinations
from collections import Counter
from math import comb
def rank(A):
    B=[list(r)for r in A]; n=len(B); i=0
    for j in range(n):
        p=next((v for v in range(i,n)if B[v][j]%7),None)
        if p is None:continue
        B[i],B[p]=B[p],B[i]; inv=pow(B[i][j],-1,7)
        for v in range(i+1,n):
            k=B[v][j]*inv%7
            for t in range(j,n): B[v][t]=(B[v][t]-k*B[i][t])%7
        i+=1
    return i
def mat(n,wr):
    return [[int(i==j)*(-1)+3+wr.get(tuple(sorted((i,j))),0)
             for j in range(n)] for i in range(n)]
def checks():
    edges=list(combinations(range(8),2))
    for w in (1,2,3):
        ranks=[]
        for ep in [None]+edges[1:]:
            wr={edges[0]:w}
            if ep:wr[ep]=-1
            ranks.append(rank(mat(8,wr)))
        assert min(ranks)>6
        print("one short, positive excess <=1, weight",w,"ranks",dict(sorted(Counter(ranks).items())))
    assert rank(mat(9,{}))==9
    ed9=list(combinations(range(9),2))
    for w in (1,3):
        freq=Counter()
        for es in combinations(ed9,3):
            freq[rank(mat(9,dict.fromkeys(es,w)))]+=1
        assert sum(freq.values())==comb(36,3) and min(freq)>6
        print("three labelled short edges, no positive excess, all weight",w,dict(sorted(freq.items())))
    # R=S-aD_P+bD_M+1. S^2=5n^2+20n+2J.
    for n,a,b,Jmin,expect in [(8,2,1,-4,(1,0,33,33)),(9,3,1,3,(-1,1,44,48)),
           (10,3,1,13,(0,0,33,33)),(11,3,1,22,(1,-1,22,26)),(12,4,1,34,(-1,0,33,37))]:
        q=n-2*a+2*b-9;p=n-3*a-2*b+1;m=-n+2*a+3*b+1
        offset=50*(a*a+b*b)+99+40*a*b+44*a-44*b-2*n*(18*a+10*b+11)
        R2=5*n*n+20*n+2*Jmin+offset
        assert (p,m,-11*q,R2)==expect,(n,p,m,-11*q,R2)
        assert R2==-11*q+2*p*(p-1)+2*m*(m-1)
    # For no distance below 34, using a uniform 12-subset: 34 n(n-1)/132 >=6(n-7).
    assert (34+792)**2-4*34*(792*7)<0
    # For no distance below 38 use 10,11,12-subsets independently.
    assert all(13*n*(n-1)>=180*(n-7)for n in (10,11))
    assert (13+180)**2-4*13*1260<0
    # No short pair in an octet must already spend at least two positive units (rank test).
    assert rank(mat(8,{}))>6 and rank(mat(8,{(0,1):-1}))>6
    print("PASS exact signed Gram, translated norms, and global double counting")
if __name__=="__main__":checks()
