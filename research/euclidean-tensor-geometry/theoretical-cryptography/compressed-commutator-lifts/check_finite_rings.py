#!/usr/bin/env python3
"""Brute finite rings: all 2 by 2 lift fibers and strict flag controls."""
from collections import Counter
from itertools import product

class Ring:
    def __init__(self,p,mixed):
        self.p=p;self.q=p*p
        def add(x,y):
            if mixed:return (x+y)%self.q
            return ((x+y)%p)+p*((x//p+y//p)%p)
        def mul(x,y):
            if mixed:return x*y%self.q
            return ((x*y)%p)+p*((x//p*(y%p)+y//p*(x%p))%p)
        self.a=[[add(x,y) for y in range(self.q)] for x in range(self.q)]
        self.m=[[mul(x,y) for y in range(self.q)] for x in range(self.q)]
        self.n=[self.a[x].index(0) for x in range(self.q)]
        self.u={x:self.m[x].index(1) for x in range(self.q) if x%p}
    def mul(self,X,Y):
        a,b,c,d=X;e,f,g,h=Y
        A,M=self.a,self.m
        return (A[M[a][e]][M[b][g]],A[M[a][f]][M[b][h]],
                A[M[c][e]][M[d][g]],A[M[c][f]][M[d][h]])
    def det(self,X):
        a,b,c,d=X
        return self.a[self.m[a][d]][self.n[self.m[b][c]]]
    def inv(self,X):
        a,b,c,d=X;z=self.u[self.det(X)]
        return tuple(self.m[z][x] for x in (d,self.n[b],self.n[c],a))
    def sub(self,X,Y):
        return tuple(self.a[x][self.n[y]] for x,y in zip(X,Y))
    def form(self,l,X,r):
        a,b,c,d=X;e,f=l;g,h=r;A,M=self.a,self.m
        return A[M[e][A[M[a][g]][M[b][h]]]][M[f][A[M[c][g]][M[d][h]]]]

def exhaustive(mixed,group):
    R=Ring(2,mixed);pts=list(product(range(4),repeat=4))
    if group:pts=[X for X in pts if R.det(X)%2]
    invs={X:R.inv(X) for X in pts} if group else {}
    bas=(1,0,0,1) if group else (0,0,0,0)
    Ls=list(product((1,3),(0,2)));Rs=list(product((0,2),(1,3)))
    ans=[Counter(),Counter(),Counter()]
    residues=[set(),set(),set()]
    for X in pts:
        for Y in pts:
            XY=R.mul(X,Y)
            D=R.sub(R.mul(R.mul(XY,invs[X]),invs[Y]),bas) if group else R.sub(XY,R.mul(Y,X))
            k=tuple(z%2 for z in X+Y)
            if all(z%2==0 for z in D): residues[0].add(k)
            if not any(D):ans[0][k]+=1
            if D[1]%2==0:
                residues[1].add(k);residues[2].add(k)
                if D[1]==0:ans[1][k]+=1
                ans[2][k]+=sum(R.form(l,D,r)==0 for l,r in product(Ls,Rs))
    assert all(set(a)==s for a,s in zip(ans,residues))
    return ans

def p3_switch():
    R=Ring(3,True)
    X0=(1,0,0,2);Y0=(0,1,1,0)
    bas=[(v,0,0,v) for v in (2,5,8)]
    ans=[[0,0] for _ in bas]
    for a in product(range(3),repeat=4):
        X=tuple(x+3*z for x,z in zip(X0,a));Xi=R.inv(X)
        for b in product(range(3),repeat=4):
            Y=tuple(y+3*z for y,z in zip(Y0,b))
            C=R.mul(R.mul(R.mul(X,Y),Xi),R.inv(Y))
            for j,Z in enumerate(bas):
                D=R.sub(C,Z)
                ans[j][0]+=not any(D)
                ans[j][1]+=D[0]==0
    assert [bool(x) for x,y in ans]==[False,False,True]
    assert [bool(y) for x,y in ans]==[True,True,True]
    return ans

def stable_controls():
    R=Ring(2,True);u=(1,0)
    # Fixed product LR has gained square-zero rank, so the zero-arrow equation
    # fails, despite the compatible profile being only zero.
    assert R.form(u,(1,0,0,1),(2,1))==2
    assert R.form(u,(1,0,0,1),(0,1))==0
    S=Ring(3,True)
    assert S.form(u,(2,0,0,2),(3,1))==6  # 1-(-1)=2 in Z/9
    assert S.form(u,(2,0,0,2),(0,1))==0
    return 2

def radical_profile():
    # V0 of dim 2 maps into the last two coordinates of V1 of dim 4.
    # V1 has an additional loop diag(J2(0),I2); reverse arrows vanish.
    # Compression at V1 permits only the nilpotent scalar shift on the first
    # block, and all of the last block. V2 is an independent uncompressed line.
    R=Ring(2,True)
    seen=set();candidates=idempotents=0
    for t,a,b,c,d,u in product(range(2),repeat=6):
        M=(a,b,c,d)
        candidates+=1
        N=R.mul(M,M)
        # The other block is t*J2 and its square is zero.
        if t or any((x-y)%2 for x,y in zip(N,M)):continue
        r=2 if (a*d-b*c)%2 else int(any(M))
        seen.add((r,r,u));idempotents+=1
    assert seen=={(i,i,u) for i in range(3) for u in range(2)}
    return candidates,idempotents,len(seen)

if __name__=="__main__":
    for group in (False,True):
        a=exhaustive(True,group);b=exhaustive(False,group)
        assert a==b
        print("group / full+fixed+variable fiber profiles / total lifts:",int(group),
              *(len(x) for x in a),*(sum(x.values()) for x in a))
    print("Z/9 multiplicative scalar lifts (full, compressed):",p3_switch())
    print("nonstable fixed flags / radical candidates-idempotents-profiles:",
          stable_controls(),*radical_profile())
    print("PASS direct finite-ring counts and strict hypothesis controls")
