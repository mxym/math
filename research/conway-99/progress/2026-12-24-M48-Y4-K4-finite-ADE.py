"""Exact certificate for the two finite-ADE sectors in conditional K4.
Python 3.10+ standard library. All computations here are integers or fractions."""
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def mul(A,x): return [dot(r,x) for r in A]

def anchors():
    # Axes 1,f,c0,c1,c2,c3; r,u are orthogonal to these axes.
    M=[[99,-11,-22,-22,-22,-22],[-11,37,-10,-10,-10,-10]]
    M += [[-22,-10]+[22 if i==j else 8 for j in range(4)]for i in range(4)]
    v=[-22,-3,8,8,8,8]
    c=[F(-1,10),F(1,30)]+[F(2,15)]*4
    assert mul(M,c)==v and dot(v,c)==F(191,30)
    K=[[62,-2],[-2,62]];w=[F(7,60)]*2
    assert mul(K,w)==[7,7] and dot(w,[7,7])==F(49,30)
    print("Projected squared lengths:",dot(v,c),"+",dot(w,[7,7]),"= 8")
    # For all sign orientations the full 6+2 anchors have positive pivots.
    A=[list(map(F,row)) for row in M]
    for k in range(6):
        assert A[k][k]>0
        for j in range(k+1,6):
            a=A[j][k]/A[k][k]
            A[j]=[x-a*y for x,y in zip(A[j],A[k])]

def aff(k):
    if k<0:
        E=[];w=[6]
        for arm in ([3],[4,2],[5,4,3,2,1]):
            c=0
            for q in arm:
                v=len(w);w.append(q);E.append((c,v));c=v
    else:
        w=[1]*4+[2]*(k-3)
        E=[(0,4),(1,4),(2,k),(3,k)]+[(i,i+1)for i in range(4,k)]
    E={tuple(sorted(p))for p in E}
    assert all(sum(w[j] for j in range(len(w)) if tuple(sorted((i,j)))in E)==2*a for i,a in enumerate(w))
    return w,E

def dcover(k):
    w,E=aff(k)
    P=[(0,4,5),(1,4,5),(2,k,k-1),(3,k,k-1)]
    P += [tuple(range(i,i+3)) for i in range(6,k-1,3) for _ in range(2)]
    counts=[0]*len(w)
    for a,b,c in P:
        assert tuple(sorted((a,b)))in E and tuple(sorted((b,c)))in E and tuple(sorted((a,c)))not in E
        for v in (a,b,c): counts[v]+=1
    assert counts==w and 3*len(P)==sum(w)
    print("affine D",k,"PF mass",sum(w),"exact path weight",len(P))

def hosthist(a,b,u=0):
    # favor/opp counts among doubles: a,b. Among empty X the counts are u,u+b-a.
    # At criticality u must be zero.
    assert u==0 and 0<=a<=b and a+b<=6
    return [15-a,20-b+a,24+a,6+2*b,b-a,6-a-b,27-2*b+a,1+b]

def e8check():
    w,E=aff(-1);Q=list(combinations(range(9),2));weights=[0,3,4,7,10,11,14,18]
    # Price on (eight weight bins, nine indicator sums, lexicographic 36 pair sums).
    price=[0,-67,-116,2,30,101,0,0,-91,67,116,18,-20,116,67,0,49,106,155,0,179,-55,-95,-55,40,21,-17,0,-184,-55,-95,106,48,0,-155,-185,-107,0,0,-31,0,98,0,223,-40,18,-175,192,0,-154,151,0,220]
    assert len(price)==53
    costs=[]
    for z in product(range(2),repeat=9):
        k=dot(w,z)
        if k not in weights: continue
        row=[int(k==u)for u in weights]+list(z)+[z[i]*z[j]for i,j in Q]
        costs.append(dot(row,price))
    assert len(costs)==144 and min(costs)>=0
    neg=[]
    for a,b in product(range(7),repeat=2):
        if not a<=b<=6-a:continue
        ns=hosthist(a,b)
        assert sum(ns)==99 and dot(ns,weights)==660
        tot=dot(ns+[22]*9+[1 if ij in E else 8 for ij in Q],price)
        assert tot<0;neg.append(tot)
        pay=sum(n*max(0,3*F(j,30)-1)for n,j in zip(ns,weights))
        assert pay==(F(366+9*a-3*b,30))>10
    assert len(neg)==16 and (min(neg),max(neg))==(-5050,-4108)
    print("affine E8: 144 nonnegative mask prices; all 16 total prices in",min(neg),max(neg))
    print("all path-covered cases exceed 10 by at least",F(348,30)-10)

if __name__=='__main__':
    anchors(); dcover(16); dcover(31); e8check(); print("PASS")