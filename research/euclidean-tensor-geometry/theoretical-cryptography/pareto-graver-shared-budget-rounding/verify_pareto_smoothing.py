"""Independent bounded-fibre checks for Pareto smoothing."""
from fractions import Fraction as F
from itertools import combinations,product
from random import Random

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def norm2(a):return dot(a,a)
def le(a,b):return all(x<=y for x,y in zip(a,b))
def primitive(A,k,M):
    moves=[v for v in product(range(-M,M+1),repeat=k) if any(v) and not any(dot(row,v) for row in A)]
    moves.sort(key=lambda v:sum(map(abs,v)))
    out=[]
    for v in moves:
        if not any(conformal(g,v) for g in out):
            out.append(v)
    return out
def conformal(u,v):
    return all(a*b>=0 and abs(a)<=abs(b) for a,b in zip(u,v))

def solve(M,y):
    k=len(M);R=[list(map(F,row))+[F(t)] for row,t in zip(M,y)]
    for j in range(k):
        i=next((i for i in range(j,k) if R[i][j]),None)
        if i is None:return None
        R[j],R[i]=R[i],R[j]
        q=R[j][j];R[j]=[x/q for x in R[j]]
        for i in range(k):
            if i!=j:
                q=R[i][j];R[i]=[a-q*b for a,b in zip(R[i],R[j])]
    return [r[-1] for r in R]

def opt(V,x):
    low=None;sol=[]
    for r in range(1,min(len(V),len(x)+1)+1):
        for S in combinations(V,r):
            for I in combinations(range(len(x)),r-1):
                w=solve([[1]*r]+[[v[i] for v in S] for i in I],[1]+[x[i] for i in I])
                if w is None or min(w)<=0:continue
                y=[sum(w[j]*S[j][i] for j in range(r)) for i in range(len(x))]
                if not le(y,x):continue
                cost=sum(wj*norm2(v) for wj,v in zip(w,S))
                if low is None or cost<low:low=cost;sol=[]
                if cost==low:sol.append(S)
    assert low is not None
    return set(sol)

def main():
    R=Random(19121)
    matrices=[((1,-1,1),),((2,3,1),),((0,1,1),),((2,-1,2),),
              ((2,1,1),(0,0,1)),((1,-1,1),(0,1,-1)),((0,0,0),)]
    cases=pairs=lowers=0
    for A in matrices:
        k=len(A[0]);M=3
        allv=list(product(range(M+1),repeat=k))
        groups={}
        for v in allv:groups.setdefault(tuple(dot(row,v) for row in A),[]).append(v)
        G=primitive(A,k,M)
        GM=[g for g in G if min(g)<0<max(g)]
        GCI=[max((abs(g[i]) for g in GM),default=0) for i in range(k)]
        for block in list(groups.values()):
            V=[v for v in block if not any(u!=v and le(u,v) for u in block)]
            if not V:continue
            for _ in range(2):
                raw=R.choices(block,k=3)
                w=[F(1,6),F(2,6),F(3,6)]
                x=tuple(sum(wj*u[i] for wj,u in zip(w,raw)) for i in range(k))
                for S in opt(V,x):
                    for u,v in combinations(S,2):
                        g0=tuple(a-b for a,b in zip(u,v))
                        assert all(abs(q)<=z for q,z in zip(g0,GCI))
                        for g in G:
                            if conformal(g,g0):
                                assert g in GM and all(a==b or b==0 for a,b in zip(g0,g))
                        pairs+=1
                cases+=1
        for g in GM:
            u=tuple(max(a,0) for a in g);v=tuple(max(-a,0) for a in g)
            a,b=max(u),max(v);t=F(1,a+b)
            B=tuple((1-t)*x+t*y for x,y in zip(u,v))
            h=F(a,a+b)-F(1,1000)
            for z in allv:
                if all(dot(row,u)==dot(row,z) for row in A):
                    assert not all(q<=c+h for q,c in zip(z,B))
            lowers+=1
    assert (cases,pairs,lowers)==EXPECTED,(cases,pairs,lowers)
    print("bounded Pareto mixture panels / optimal support pairs / one-sided lower tests:",cases,pairs,lowers)

EXPECTED=(242,119,18)
if __name__=="__main__":
    main()
