#!/usr/bin/env python3
"""Optional positive control: the (243,22,1,2) additive Cayley graph."""
from itertools import product
import json
def main():
    m=5
    def vec(x):
        xs=[]
        for _ in range(m):xs.append(x%3);x//=3
        return tuple(xs)
    def pack(z):return sum((x%3)*3**i for i,x in enumerate(z))
    def add(a,b):return pack([i+j for i,j in zip(vec(a),vec(b))])
    modulus=None
    for coeff in product(range(3),repeat=5):
        if not coeff[0]:continue
        def timesx(v):return pack([(-v[-1]*coeff[0])]+[v[i-1]-v[-1]*coeff[i] for i in range(1,5)])
        x=1;els=[]
        for j in range(11):els.append(x);x=timesx(vec(x))
        if x==1 and len(set(els))==11:
            modulus=coeff;break
    assert modulus is not None
    jumps=set(els)|{pack([-i for i in vec(x)]) for x in els}
    N=[{add(i,j) for j in jumps} for i in range(243)]
    assert all(len(z)==22 for z in N)
    # By translation, checking full intersection data at 0 suffices.
    assert all(len(N[0]&N[i])==2-int(i in N[0]) for i in range(1,243))
    T={0,1,2};P=sorted(N[0]-T);Q0=N[1]-T;R0=N[2]-T
    def uniq(z):assert len(z)==1;return next(iter(z))
    Q=[uniq(N[p]&Q0) for p in P];R=[uniq(N[p]&R0) for p in P]
    mate=lambda U:[U.index(uniq(N[u]&set(U))) for u in U]
    pi=[Q.index(uniq(N[r]&set(Q))) for r in R]
    far=sorted(set(range(243))-T-set(P)-set(Q)-set(R))
    def marks(U):return [[j for j,u in enumerate(U) if u in N[x]] for x in far]
    E,F,G=(marks(U) for U in (P,Q,R))
    assert len(P)==20 and len(far)==180 and all(len(x)==2 for x in E+F+G)
    print(json.dumps(dict(kind='243-control',P=mate(P),Q=mate(Q),H=mate(R),pi=pi,E=E,F=F,G=G),separators=(',',':')))
if __name__=='__main__':main()
