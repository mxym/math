"""Exact fixed-input obstacle for positive weights of stationary output sectors."""
from fractions import Fraction as F
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O")


def eye(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]


def vouter(a,b):
    return [[x*y for y in b] for x in a]


def mul(A,B):
    return [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]


def sub(A,B):
    return [[a-b for a,b in zip(s,t)] for s,t in zip(A,B)]


def adj(A):
    return list(map(list,zip(*A)))


def quad(A,x):
    return mul(mul([x],A),[[z] for z in x])[0][0]


def add2(A,B):
    return [[a+b for a,b in zip(s,t)] for s,t in zip(A,B)]


def spectral_certificate():
    # Put the measured bit first, followed by the two unmeasured control bits.
    v=[F(k,2) for k in (1,-1,-1,1)]
    w=[F(k,2) for k in (1,-1,-1,-1)]
    plus=[F(1,2)]*4
    B=adj([v,w]);G=mul(adj(B),B)
    assert G==[[F(1),F(1,2)],[F(1,2),F(1)]]
    Gi=[[F(4,3),F(-2,3)],[F(-2,3),F(4,3)]]
    assert mul(G,Gi)==eye(2)
    joint=mul(mul(B,Gi),adj(B))
    assert quad(joint,plus)==F(1,3)
    D=eye(8)
    D[-1][-1]=-1
    O=eye(8)
    for i in range(4,8):
        O[i][i]=-1
    s=[F((-1)**i.bit_count(),2) for i in range(8)]
    R=sub(eye(8),vouter(s,s)) # s has norm sqrt(2), so I-ss^T is a reflection.
    S=[sub(eye(4),vouter(v,v)),sub(eye(4),joint)]
    P=[[F(0)]*8 for _ in range(8)]
    for t in range(2):
        for i in range(4):
            for j in range(4):
                P[4*t+i][4*t+j]=S[t][i][j]
    assert mul(P,P)==P==adj(P)
    assert all(mul(T,P)==mul(P,T) for T in (D,R,O))
    assert sum(P[i][i] for i in range(8))==5
    assert quad(P,[F(1)]*8)/8==F(5,6)
    assert quad(S[0],plus)==1 and quad(S[1],plus)==F(2,3)
    return F(1,2),F(1,3)


def frozen_matchings(n):
    rng=Random(2026113000+n)
    for _ in range(200000):
        seen,M=set(),[]
        for _ in range(3):
            q=list(range(n));rng.shuffle(q)
            T=[tuple(q[i:i+3]) for i in range(0,n,3)]
            ed={tuple(sorted(e)) for t in T for e in combinations(t,2)}
            if ed&seen:break
            seen|=ed
            M.append(T)
        if len(M)==3:return M
    raise ValueError("generator exhausted")


def verify():
    lo,hi=spectral_certificate()
    assert lo+hi==F(5,6) and 1-lo-hi==F(1,6)
    for n,d in ((15,16),(18,10)):
        M=frozen_matchings(n);t=n//2
        assert d%2==0 and (d-1)%len(M)==0
        g,= [G for G in M[0] if t in G]
        assert tuple(sorted(g))=={15:(2,7,11),18:(9,10,17)}[n]
        print(n,d,"identical first/last measured triple",g,
              "maximum coverage under those two banks alone",lo+hi,
              "unaccounted physical weight at least",1-lo-hi)
    print("Exact local matrices only; no actual frozen state or bias queried.")


if __name__=="__main__":
    verify()
