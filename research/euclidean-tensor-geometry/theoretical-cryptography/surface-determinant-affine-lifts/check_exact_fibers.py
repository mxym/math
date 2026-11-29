#!/usr/bin/env python3
"""Exhaust every 2x2 residue surface tuple and each lifted determinant target."""
from itertools import product
from collections import Counter,defaultdict

def ring(mixed):
    def add(x,y):return (x+y)%4 if mixed else x^y
    def mul(x,y):return (x*y)%4 if mixed else ((x*y)&1)|(((x//2)*(y&1)+(y//2)*(x&1))%2<<1)
    a=[[add(x,y) for y in range(4)] for x in range(4)]
    m=[[mul(x,y) for y in range(4)] for x in range(4)]
    neg=[a[x].index(0) for x in range(4)]
    def mm(X,Y):
        x,y,z,w=X;u,v,s,t=Y
        return (a[m[x][u]][m[y][s]],a[m[x][v]][m[y][t]],
                a[m[z][u]][m[w][s]],a[m[z][v]][m[w][t]])
    def det(X):
        x,y,z,w=X
        return a[m[x][w]][neg[m[y][z]]]
    def inv(X):
        x,y,z,w=X;b=det(X)
        assert b&1 and m[b][b]==1
        return tuple(m[b][j] for j in (w,neg[y],neg[z],x))
    return mm,det,inv

I=(1,0,0,1)
def red(X):
    return tuple(x&1 for x in X)
def fmul(X,Y):
    x,y,z,w=X;u,v,s,t=Y
    return (x*u^y*s,x*v^y*t,z*u^w*s,z*v^w*t)
def shift(W,X):
    x=fmul(X,W);y=fmul(W,X)
    d=tuple(s^t for s,t in zip(x,y))
    if not any(d):return 0
    if d==X:return 1
    return None
def make_counts(mixed):
    mm,det,inv=ring(mixed)
    GL=[X for X in product(range(4),repeat=4) if det(X)&1]
    invs={X:inv(X) for X in GL}
    C=defaultdict(Counter)
    for X in GL:
        for Y in GL:
            P=mm(mm(mm(X,Y),invs[X]),invs[Y])
            C[(red(X),red(Y))][(P,det(X),det(Y))]+=1
    return mm,C

def fixed_lifts(C,mm,S):
    A={(I,()):1}
    for k in S:
        B=Counter()
        for (x,d),m in A.items():
            for (y,e,f),n in C[k].items():
                B[(mm(x,y),d+(e,f))]+=m*n
        A=B
    return A

def assert_formula(S,A):
    g=len(S);G=sum(S,())
    shifts=[]
    for W in product(range(2),repeat=4):
        t=tuple(shift(W,X) for X in G)
        if None not in t:shifts.append((W[0]^W[3],t))
    d=len(shifts).bit_length()-1
    assert 1<<d==len(shifts)
    s=len({t for _,t in shifts}).bit_length()-1
    allowed=total=0
    e=6*g-4+d  # ((2g-1)*4 - 2g + d)
    for ell in (0,1):
        L=1+2*ell;P=(L,0,0,L)
        for eta in product(range(2),repeat=2*g):
            want=all((ell*wt+sum(t[2*j+1]*eta[2*j]-t[2*j]*eta[2*j+1]
                                 for j in range(g)))%2==0 for wt,t in shifts)
            got=A.get((P,tuple(1+2*z for z in eta)),0)
            assert got==((1<<e) if want else 0),(S,ell,eta,want,got,d)
            allowed+=want;total+=got
    return s,allowed,total

def main():
    X,C=make_counts(True);Y,D=make_counts(False)
    red_prod={k:red(next(iter(c))[0]) for k,c in C.items()}
    for g in (1,2):
        ct=Counter();allowed=total=0
        for S in product(C,repeat=g):
            P=I
            for k in S:P=fmul(P,red_prod[k])
            if P!=I:continue
            A=fixed_lifts(C,X,S);B=fixed_lifts(D,Y,S)
            # Equal complete finite fiber counts at scalar outcomes, with all determinants.
            assert {k:v for k,v in A.items() if k[0] in (I,(3,0,0,3))}=={
                    k:v for k,v in B.items() if k[0] in (I,(3,0,0,3))}
            s,a,b=assert_formula(S,A)
            # Verify the neutral determinant tuple \lambda=1 and all determinants 1.
            assert A.get((I,(1,)*(2*g)),0)>0
            ct[s]+=1;allowed+=a;total+=b
        print("genus / residue tuples / shift-rank0 / shift-rank1 / allowed targets / lifts:",
              g,sum(ct.values()),ct[0],ct[1],allowed,total)
    print("PASS exhaustive determinant-constrained fibers in two rings")

def squares_and_mixed():
    for g,m in ((0,1),(0,2),(0,3),(1,1)):
        all_rows=[]
        for mixed in (False,True):
            mm,C=make_counts(mixed)
            _,det,_=ring(mixed)
            Sq=defaultdict(Counter)
            for X in product(range(4),repeat=4):
                if det(X)&1:Sq[red(X)][(mm(X,X),(det(X),))]+=1
            Count={k:{(P,(a,b)):v for (P,a,b),v in a0.items()} for k,a0 in C.items()}
            def comp(S):
                A={(I,()):1}
                for L in S:
                    B=Counter()
                    for (x,d),v in A.items():
                        for (y,e),w in L.items():
                            B[(mm(x,y),d+e)]+=v*w
                    A=B
                return A
            cases=levels=feasible=neutral=total_lifts=0
            N=2*g+m
            for S in product(*([Count]*g+[Sq]*m)):
                G=sum(S[:g],())+tuple(S[g:])
                inputs=[Count[k] if j<g else Sq[k] for j,k in enumerate(S)]
                P=I
                for X in inputs:P=fmul(P,red(next(iter(X))[0]))
                if P!=I:continue
                A=comp(inputs)
                T=[]
                for W in product(range(2),repeat=4):
                    t=tuple(shift(W,X) for X in G)
                    if None not in t:T.append((W[0]^W[3],t))
                d=len(T).bit_length()-1
                assert 1<<d==len(T)
                count=1<<((N-1)*4-N+d)
                cases+=1
                for ell in range(2):
                    lam=1+2*ell
                    for eta in product(range(2),repeat=N):
                        def witness(t):
                            tr,s=t
                            z=ell*tr
                            z+=sum(s[2*j+1]*eta[2*j]-s[2*j]*eta[2*j+1] for j in range(g))
                            z+=sum(s[j]*(eta[j]+int(mixed)) for j in range(2*g,N))
                            return z%2==0
                        yes=all(witness(t) for t in T)
                        got=A.get(((lam,0,0,lam),tuple(1+2*z for z in eta)),0)
                        assert got==(count if yes else 0),(g,m,mixed,S,ell,eta,yes,got)
                        levels+=1;feasible+=yes;total_lifts+=got
                neutral+=A.get((I,(1,)*N),0)
            all_rows.append(neutral)
            print("comm / squares / mixed / resid / levels / feasible / lifts / neutral:",
                  g,m,int(mixed),cases,levels,feasible,total_lifts,neutral)
        assert all_rows[0]>all_rows[1]
    print("PASS characteristic distinction for square and mixed words")
if __name__=="__main__":
    main()
    squares_and_mixed()

