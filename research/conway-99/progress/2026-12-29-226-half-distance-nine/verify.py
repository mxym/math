"""Exact finite checks; physical reductions and legitimate inverse receipts in README."""
from itertools import combinations, combinations_with_replacement, product
from math import comb
from collections import Counter

# Norm and translated signs
assert 26+36+2*(-22+7*(-8)+4*9+3*9)==32
assert 32+23-2*(7*2+4)==19
assert 32+23+2*(7*(-3)+4)==21
assert 32+23+2*(7*(-2)+4)==35
def row(t,k,u):
    n=(9-t,54+3*t,18-3*t,t)
    r=(8-k+u,8+k-2*u,u,0)
    assert 0<=u<=1-t and sum(r)==16 and sum(i*d for i,d in enumerate(r))==8+k
    W=Counter({1:2, 0:16})
    for i in range(4):
        # outside: W=1-i+b where b=+1 at p, -1 on R, 0 otherwise
        W[2-i]+=int(i==k)
        W[-i]+=r[i]
        W[1-i]+=n[i]-r[i]-int(i==k)
    assert sum(W.values())==99 and sum(v*m for v,m in W.items())==-22
    assert sum(v*v*m for v,m in W.items())==32
    assert W[-2]==t+u and W[1]==5-(t+u) and W[-1]==27-3*(t+u)
    return n[0]-r[0]
cases=[(t,k,u,row(t,k,u)) for t in (0,1) for k in (1,2) for u in range(2-t)]
assert [q[-1] for q in cases]==[2,1,3,2,1,2]

# Entire possible meet of N(x) and N(y) on the height-one stratum: up to two,
# reduced to one when the compulsory common height-three z already uses a place.
# Within each actual R take minimal sub-witnesses of its K1 neighbors at x and y.
# They need not make the same selections on common sites; take union of their
# pairwise overlaps there. Two sources' total bright overlap dominates this sum.
def side(h,c,need,budget):
    common=(1<<c)-1
    bits=lambda d:[sum(1<<v for v in T) for T in combinations(range(h),d)]
    pairs=list(combinations(range(len(need)),2)); signatures=set()
    for V in product(*(bits(a) for a in need)):
        s=[]
        for (i,j),b in zip(pairs,budget):
            meet=V[i]&V[j]
            if meet.bit_count()>b:break
            s.append(((meet&~common).bit_count(),meet&common))
        else:signatures.add(tuple(s))
    return signatures
tested=0
for t,k in product((0,1),(1,2)):
    h=6+t
    m=2 if k==1 else 3
    for uu in combinations_with_replacement(range(2-t),m):
        holes=[row(t,k,u) for u in uu]
        gaps=[5-(9-t)+holes[i]+holes[j] for i,j in combinations(range(m),2)]
        for c in range(3-t):
            tested+=1
            S=side(h,c,[4-u for u in uu],gaps)
            assert not any(all(a+b+(ca|cb).bit_count()<=d for (a,ca),(b,cb),d in zip(A,B,gaps)) for A in S for B in S)
assert 54*64+2*18*49==5220 and 3*3*2+15*3*3*2==288
def weighted(G,K):
    r=(2*G)//(99*K)
    return r*2*G-99*K*comb(r+1,2)
for G,N,target,distinct in ((7944,500,(4107,22716,77205),1804),(7660,550,(3539,21012,71525),1495)):
    assert tuple(weighted(G,k) for k in (119,42,15))==target
    assert (target[0]-N+1)//2==distinct
print('PASS',len(cases),'populations;',tested,'two-/three-source K1 overlap families; caps 1/2; 5220/288; 1804/1495.')
