"""Verify forced link coordinates, exact deficits and all small readback cells."""
from itertools import combinations
from collections import Counter
from math import comb
def rings(q):
    edges=list(combinations(range(q),2));best=-1;regular=[]
    for mask in range(1<<len(edges)):
        adj=[set()for _ in range(q)]
        for i,(a,b) in enumerate(edges):
            if mask>>i&1:adj[a].add(b);adj[b].add(a)
        if any(len(A)>2 for A in adj)or any(adj[a]&adj[b]for a,b in edges if b in adj[a]):continue
        m=mask.bit_count();best=max(best,m)
        if all(len(s)==2 for s in adj):regular.append(mask)
    assert best==min(q,q*q//4)
    assert bool(regular)==(q==0 or q>=4)
    return best,len(regular)
def core():
    # t,u,s,M[0..3],v; all entries needed for the claimed local returns.
    t,u,s=0,1,2;M=[3,4,5,6];v=7
    A=[set() for _ in range(8)]
    for x,y in [(t,u),(u,s),(s,t),(t,v),(3,4),(5,6)]+[(u,i) for i in M]:
        A[x].add(y);A[y].add(x)
    d=lambda i,j:3*(i==j)-(j in A[i])
    Y=[-1,-2,1,1,1,1,1,1]
    Yp=[sum(d(i,j)for i in M)-z for j,z in enumerate(Y)]
    Zp=[z+d(u,j)for j,z in enumerate(Yp)]
    Lp=[z+d(s,j)for j,z in enumerate(Zp)]
    assert Yp[:7]==[1,-2,-1,1,1,1,1]
    assert Zp[:7]==[0,1,-2,0,0,0,0] and Lp[:3]==[-1,0,1]
    assert 36+23+2*(7*(-2)+2*2)==39
    assert 39+23+2*(7*(-2)+2*3)==46
    assert [sum(d(i,j)for i in M)-z for j,z in enumerate(Yp)]==Y
def main():
    core();print('PASS 446 local signed involution')
    counts=[rings(q)for q in range(7)];print('max links / full sectors',counts)
    rows=[(0,96,28,4,424),(0,98,30,2,422),(0,100,32,0,420),
          (1,91,25,5,441),(1,93,27,3,439),(1,95,29,1,437),
          (1,93,30,1,433),(1,96,31,1,409)]
    alive=[]
    for f,D,I,Q,K in rows:
        slack=D-3*(I+Q)
        if slack<2*((I+K)%2): print('prior parity',f,I,Q);continue
        poss=[q for q in range(Q+1) if slack>=Q-q+4*(q-counts[q][0])]
        if poss:alive.append((f,Q,poss))
        print('752',f,I,Q,'q allowed',poss)
    assert alive==[(0,4,[4]),(0,2,[0]),(0,0,[0]),(1,5,[4,5]),(1,3,[0]),(1,1,[0,1])]
if __name__=='__main__':main()
