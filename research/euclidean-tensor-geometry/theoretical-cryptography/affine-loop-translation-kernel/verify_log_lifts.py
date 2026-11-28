#!/usr/bin/env python3
"""Rational replay of the two log methods on abstract small fixtures."""
from collections import deque
from fractions import Fraction as F
from math import factorial,lcm

def eye(d):
    return tuple(tuple(int(i==j) for j in range(d)) for i in range(d))

def vadd(a,b):
    return tuple(x+y for x,y in zip(a,b))

def vsub(a,b):
    return tuple(x-y for x,y in zip(a,b))

def sc(a,b):
    return tuple(a*x for x in b)

def mm(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)

def mv(a,b):
    return tuple(sum(x*y for x,y in zip(row,b)) for row in a)

def ma(a,b):
    return tuple(vadd(x,y) for x,y in zip(a,b))

def ms(a,b):
    return tuple(vsub(x,y) for x,y in zip(a,b))

def inv(a):
    d=len(a)
    A=[list(map(F,x+y)) for x,y in zip(a,eye(d))]
    for j in range(d):
        i=next(i for i in range(j,d) if A[i][j])
        A[i],A[j]=A[j],A[i]
        A[j]=list(sc(1/A[j][j],A[j]))
        for i in range(d):
            if i!=j:
                A[i]=list(vsub(A[i],sc(A[i][j],A[j])))
    return tuple(tuple(x[d:]) for x in A)

def mul(g,h):
    n,A,b=g
    m,B,c=h
    return n+m,mm(A,B),vadd(b,mv(A,c))

def rev(g):
    n,A,b=g
    B=inv(A)
    return -n,B,sc(-1,mv(B,b))

def power(g,q):
    d=len(g[2])
    s=0,eye(d),(0,)*d
    while q:
        if q&1:
            s=mul(s,g)
        q//=2
        if q:
            g=mul(g,g)
    return s

def comm(g,h):
    return mul(mul(g,h),rev(mul(h,g)))

def pack(u):
    n,A,v=u
    return (n,)+sum(A,())+v

def unpack(x,d):
    return x[0],tuple(tuple(x[1+i*d:1+(i+1)*d]) for i in range(d)),tuple(x[-d:])

def LOG(g):
    n,M,b=g
    d=len(b)
    X=ms(M,eye(d))
    A=((0,)*d,)*d
    y=(0,)*d
    Y=eye(d)
    for j in range(1,d+2):
        c=F((-1)**(j-1),j)
        y=vadd(y,sc(c,mv(Y,b)))
        Y=mm(Y,X)
        A=ma(A,tuple(sc(c,row) for row in Y))
    assert not any(any(row) for row in Y)
    return n,A,y

def EXP(g):
    n,X,b=g
    d=len(b)
    A=((0,)*d,)*d
    y=(0,)*d
    Y=eye(d)
    for j in range(d+1):
        A=ma(A,tuple(sc(F(1,factorial(j)),row) for row in Y))
        y=vadd(y,sc(F(1,factorial(j+1)),mv(Y,b)))
        Y=mm(Y,X)
    return n,A,y

def bracket(u,v):
    _,A,b=u
    _,B,c=v
    return 0,ms(mm(A,B),mm(B,A)),vsub(mv(A,c),mv(B,b))

def ad(g,u):
    _,M,b=g
    n,A,c=u
    B=mm(mm(M,A),inv(M))
    return n,B,vsub(mv(M,c),mv(B,b))

class Rows:
    def __init__(self,width):
        self.width=width
        self.rows={}
    def rem(self,x):
        x=tuple(map(F,x))
        for i,v in sorted(self.rows.items()):
            if x[i]:
                x=vsub(x,sc(x[i],v))
        return x
    def add(self,x):
        x=self.rem(x)
        j=next((j for j,v in enumerate(x[:self.width]) if v),None)
        if j is None:
            return False,x
        self.rows[j]=sc(1/x[j],x)
        return True,x
    def solve(self,y,n):
        z=self.rem(tuple(y)+(0,)*n)
        assert not any(z[:self.width])
        return sc(-1,z[self.width:])

def span_closure(seed,actions,d):
    r=Rows(1+d*d+d)
    q=deque(seed)
    vals=[]
    while q:
        x=q.popleft()
        if r.add(pack(x))[0]:
            vals.append(x)
            q.extend(f(x) for f in actions)
    return vals

def lie(logs,d):
    return span_closure(logs,[lambda x,v=v: bracket(v,x) for v in logs],d)

def system(logs,d):
    proj=Rows(1+d*d)
    ker=Rows(d)
    for x in logs:
        keep,y=proj.add(pack(x))
        if not keep:
            ker.add(y[-d:])
    return proj,ker

def putzero(g):
    return g[0],g[1],(0,)*len(g[2])

def lift_U(p,R):
    d=len(p[2])
    n,A,_=LOG(p)
    v=R.solve(pack((n,A,(0,)*d))[:1+d*d],d)
    return EXP((n,A,v))

def schreier(G,grade,d):
    e=(0,eye(d),(0,)*d)
    steps=G+[rev(g) for g in G]
    Q={grade(e):e}
    q=deque([e])
    U=[]
    while q:
        h=q.popleft()
        for g in steps:
            z=mul(h,g)
            v=grade(z)
            if v not in Q:
                Q[v]=z
                q.append(z)
            U.append(LOG(mul(z,rev(Q[v]))))
    return Q,lie(U,d)

def abelian(G,d,q):
    basic=[LOG(power(g,q)) for g in G]
    basic += [LOG(comm(g,h)) for g in G for h in G]
    conjugates=span_closure(basic,[lambda x,g=g: ad(g,x) for g in G+[rev(g) for g in G]],d)
    return lie(conjugates,d)

def decode_without_phase(p,G,q,R,W):
    _,A,_=p
    d=len(A)
    I=eye(d)
    C=[lift_U(comm(p,putzero(g)),R) for g in G]
    gp=lift_U(power(p,q),R)
    _,M,_=power((1,A,(0,)*d),q)
    # Independent definition of the geometric sum using an augmented matrix.
    S=tuple(x+y for x,y in zip(A,I))+tuple((0,)*d+y for y in I)
    _,S,_=power((0,S,(0,)*(2*d)),q)
    S=tuple(x[d:] for x in S[:d])
    assert gp[1]==M
    coeff=[S]
    rhs=[W.rem(gp[2])]
    for g,c in zip(G,C):
        cg=mul(c,g)
        coeff.append(ms(I,cg[1]))
        rhs.append(W.rem(vsub(cg[2],mv(A,g[2]))))
    rows=Rows(len(coeff)*d)
    for j in range(d):
        e=I[j]
        rows.add(sum((W.rem(mv(M,e)) for M in coeff),())+e)
    return W.rem(rows.solve(sum(rhs,()),d))

def run_fixtures():
    fixtures=[]
    I=eye(3)
    A=((1,1,0),(0,1,0),(0,0,1))
    B=((1,0,0),(0,1,1),(0,0,1))
    S=((-1,0,0),(0,1,0),(0,0,1))
    c=(1,2,3)
    G=[(1,M,vsub(c,mv(M,c))) for M in (A,B,S)]
    diag=lambda g:tuple(g[1][i][i] for i in range(len(g[2])))
    fixtures.append((G,diag,True,0,5,2))
    fixtures.append((G+[(1,I,(0,0,0)),(1,I,(1,0,0))],diag,True,1,4,2))
    I=eye(2)
    A=((0,-1),(1,0))
    B=((1,0),(0,-1))
    c=(3,5)
    G=[(1,M,vsub(c,mv(M,c))) for M in (A,B)]
    fixtures.append((G,lambda g:g[1],False,0,6,8))
    I=eye(4)
    c=(1,2,3,4)
    G=[]
    for j in range(4):
        M=tuple(tuple((-1 if i==j else 1)*x for x in row) for i,row in enumerate(I))
        G.append((1,M,vsub(c,mv(M,c))))
    # The power equation alone cannot distinguish these two translations.
    assert G[0][2]!=(0,)*4 and power(G[0],2)==power(putzero(G[0]),2)
    fixtures.append((G,diag,True,0,5,16))
    ans=[]
    for G,grade,ab,k,span,order in fixtures:
        d=len(G[0][2])
        e=0,eye(d),(0,)*d
        q=lcm(*range(1,2*d*d+1))
        Q,L=schreier(G,grade,d)
        R,W=system(L,d)
        assert len(W.rows)==k and len(Q)==order
        if ab:
            LA=abelian(G,d,q)
            r=Rows(1+d*d+d)
            for x in L:
                r.add(pack(x))
            assert len(LA)==len(L) and all(not any(r.rem(pack(x))) for x in LA)
            RA,WA=system(LA,d)
        T={e}
        checked=0
        for j in range(span):
            T={mul(g,x) for x in T for g in G}
            for g in sorted(T):
                p=putzero(g)
                h=grade(p)
                rep=Q[h]
                lift=mul(rep,lift_U(mul(putzero(rev(rep)),p),R))
                assert W.rem(vsub(lift[2],g[2]))==(0,)*d
                # Use all observations for Schreier, a fixed deterministic spread
                # for the much larger lcm-power/no-phase equations.
                if ab and checked%17==0:
                    assert decode_without_phase(p,G,q,RA,WA)==WA.rem(g[2])
                checked+=1
        ans.append((len(Q),len(L),len(W.rows),checked))
    return ans

if __name__=="__main__":
    print("exact log/power/commutator fixtures:",run_fixtures())
