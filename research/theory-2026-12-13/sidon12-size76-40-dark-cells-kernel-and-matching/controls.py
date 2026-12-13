"""Literal polar, quotient and direction controls. Does not test lifting."""
from collections import Counter
from itertools import combinations
from operator import xor
from functools import reduce

def span(S):
    a={0}
    for x in S:a.update([y^x for y in a])
    return a
def dot(t,x):return (t&x).bit_count()%2
def plane(u,v):return [0,u,v,u^v]
def make(cols):
    return [reduce(xor,[x for i,x in enumerate(cols)if z>>i&1],0)
            for z in [0,1,2,3,16,20,24,28,32,37,42,47]]
def qmatrix(P):
    q=[1^(sum(1-2*dot(t,x)for x in P)//4%2) for t in range(64)]
    M=[reduce(xor,[x for x in P if dot(t,x)],0)for t in range(64)]
    assert all(q[t]^q[u]^q[t^u]==dot(u,M[t]) for t in range(64)for u in range(64))
    assert q.count(1)==24 and len(set(M))==16
    return q,M
def wedge(A,B):
    def f(M,i,j):return dot(M[1<<i],1<<j)
    H=set()
    for h in combinations(range(6),4):
        b=0
        for i,j in combinations(h,2):
            k,l=set(h)-{i,j}
            b^=f(A,i,j)&f(B,k,l)
        if b:H.add(sum(1<<i for i in h))
    return H
def kills(d,H):
    return all(sum(dot(d,1<<i)for i in range(6)if t>>i&1 and (t^(1<<i)) in H)%2==0
               for t in range(64)if t.bit_count()==5)

for dim,rows in [
    (5, [[2,3,16,8,4,32],[3,1,4,16,8,32],[1,2,8,4,16,32]]),
    (6, [[1,2,4,8,16,32],[1,2,16,32,4,8],[1,2,20,40,16,32]])]:
    P=list(map(make,rows))
    qm=list(map(qmatrix,P))
    assert all(not(qm[0][0][t]^qm[1][0][t]^qm[2][0][t])for t in range(64))
    S=[set(M)for q,M in qm]
    I=set.intersection(*S)
    T=span(set.union(*S))
    assert I==set(range(4)) and len(T)==1<<dim
    if dim==5:
        assert all(qm[i][0][t]==sum(dot(t,(1,2,3)[j])*dot(t,4<<j)for j in range(3)if i!=j)%2
                    for i in range(3)for t in range(64))
    H=wedge(qm[0][1],qm[1][1])
    D={d for d in range(64)if kills(d,H)}
    assert D==(span([1,2,12,24]) if dim==5 else I)
    print('support dimension',dim,'sets',P)
    print('wedge masks',sorted(H),'allowed kernel vectors incl zero',sorted(D))
    for d in sorted(D-{0}):
        L=[]
        for p,(q,M)in zip(P,qm):
            l=sum(x^y==d for x,y in combinations(p,2))
            assert l==(1+(1-2*q[M.index(d)]) if d in M else 1)
            L.append(l)
        print('direction',d,'counts',L)
        if dim==6:assert L==[2]*3
        if dim==5 and d==12:assert L==[1,1,2]

