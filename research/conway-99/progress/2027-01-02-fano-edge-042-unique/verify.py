from itertools import combinations
from collections import Counter
from functools import reduce

cores=[{(i+j)%7+7 for j in (0,1,2,4)} for i in range(7)]
def complete(c):
    return c+[{i for i in range(7) if j in c[i]} for j in range(7,14)]
def meet(c,rows):
    return reduce(set.intersection,(c[i] for i in rows))
def cycle(c,P,Q):
    return len(P)==len(Q)==3 and all(len(c[i]&Q)==2 for i in P) and all(len(c[i]&P)==2 for i in Q)
def decode(c,U,V):
    if not meet(c,U):U,V=V,U
    q,=meet(c,U)
    assert not meet(c,V)
    P1=set.union(*(meet(c,ij)-U for ij in combinations(V,2)))
    H=set.union(*(meet(c,ij)-V for ij in combinations(P1,2)))
    p,=meet(c,H)
    return p,q,U,H,P1,V
lo,hi=set(range(7)),set(range(7,14))
count=0
for cs in (cores,[{j+7 for j in range(7) if i+7 in cores[j]} for i in range(7)]):
    c=complete(cs)
    assert all(len(c[i])==4 for i in lo|hi)
    assert all(len(c[i]&c[j])==2 for S in (lo,hi) for i,j in combinations(S,2))
    L=[(i,j) for i in sorted(lo) for j in sorted(hi) for _ in range(2-int(j in c[i]))]
    for p in lo:
        for q in c[p]:
            P=c[q]-{p};H=c[p]-{q};P1=lo-P-{p};Q1=hi-H-{q}
            assert all(len(c[i]&H)==1 for i in P) and all(len(c[j]&P)==1 for j in H)
            assert all(cycle(c,U,V) for U,V in ((P,Q1),(P1,Q1),(P1,H)))
            z=[int(i in P)-int(i in H) for i in range(14)]
            dz=[3*z[i]-sum(z[j] for j in c[i]) for i in range(14)]
            f=[1]*7+[-1]*7
            Y=[u-3*v for u,v in zip(dz,f)]
            assert Y==[int(i in P|Q1)-int(i in H|P1) for i in range(14)]
            B=[int(j in H)-int(i in P) for i,j in L]
            assert all(x<=0 or (i not in P and j not in Q1) for (i,j),x in zip(L,B))
            assert all(x>=0 or (i not in P1 and j not in H) for (i,j),x in zip(L,B))
            assert Counter(B)=={-1:15,1:15,0:40}
            assert Counter(Y+B+[0]*15)=={-1:21,1:21,0:57}
            assert sum(u*v for u,v in zip(dz,z))==24
            assert sum(u*u for u in dz+B)==168
            assert sum(u*v for u,v in zip(dz+B,Y+B))==42
            assert decode(c,Q1,P)==(p,q,P,H,P1,Q1)
            assert decode(c,P1,H)==(q,p,H,P,Q1,P1)
            count+=1
assert count==56 and (168+42-84)==14*9
assert max(3*t+5*u-12 for t in range(3) for u in range(3-t))==-2
print('PASS 56 directed edges, 70 bright slots each, +/- cycle inversion, exact mod-three norm, cross-owner bound -2.')
