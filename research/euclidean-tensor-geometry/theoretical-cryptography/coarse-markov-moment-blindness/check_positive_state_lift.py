"""Direct exact replay on the ten positive state-labelled states."""
from fractions import Fraction as Q
from math import comb, factorial

def setup():
    B0=[
        [30,30,30,255,255],[84,48,60,222,186],[6,42,30,243,279],
        [0,0,0,300,300],[0,0,0,300,300],
    ]
    B1=[
        [200,200,200,0,0],[200,200,200,0,0],[200,200,200,0,0],
        [184,148,160,72,36],[180,180,180,30,30],
    ]
    # Floating or symbolic tilts are not used in this replay.
    H=[0,0,0,1,1]
    K=[[[Q(0) for _ in H] for _ in H] for _ in range(2)]
    for old, rows in enumerate((B0,B1)):
        for i,row in enumerate(rows):
            for j,v in enumerate(row):
                if not v: continue
                new=old+H[j]-H[i]
                assert new in (0,1)
                K[new][i][j]+=Q(v,1200)
    eps=Q(1,4)
    J=[[[ (1-eps)*K[b][i][j]+eps*K[1-b][i][j] for j in range(5)]
           for i in range(5)] for b in range(2)]
    S=[(j,b) for j in range(5) for b in (0,1)]
    T=[[J[b][i][j] for j,b in S] for i,_ in S]
    ini=[[J[b][i][j] for j,b in S] for i in (0,2)]
    assert all(sum(row)==1 and min(row)>0 for row in T+ini) and ini[0]!=ini[1]
    return T,S,ini

def init(ini,S):
    return [[v if b==k else Q(0) for v,(_,b) in zip(ini,S)] for k in (0,1)]

def step(tab,T,S):
    new=[[Q(0)]*len(T) for _ in range(len(tab)+1)]
    for k,row in enumerate(tab):
        for i,w in enumerate(row):
            if not w: continue
            for j,(_,b) in enumerate(S):
                new[k+b][j]+=w*T[i][j]
    return new

T,S,ini=setup()
a,b=[init(s,S) for s in ini]
cells=moments=0
for n in range(1,25):
    u=list(map(sum,a)); v=list(map(sum,b))
    assert len(u)==len(v)==n+1 and sum(u)==sum(v)==1 and min(u+v)>0
    w=[x-y for x,y in zip(u,v)]
    gain=Q(1,200**n)
    assert w==[-gain*(-1)**(n-k)*comb(n,k) for k in range(n+1)]
    assert sum(map(abs,w))/2==Q(1,2*100**n)
    for j in range(n+1):
        assert sum(x*k**j for k,x in enumerate(w))==(-factorial(n)*gain if j==n else 0)
        moments+=1
    a,b=[step(x,T,S) for x in (a,b)]
    cells+=len(w)
print("Full-positive state lifts / horizons / coefficient cells / raw moment tests:",1,24,cells,moments)
