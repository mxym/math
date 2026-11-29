#!/usr/bin/env python3
"""Literal witnesses, bag audit, exposed face and specialization arithmetic."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from random import Random

INF = 10**6
rng = Random(498117)


def cross(a,b):
    return tuple(x*y-z*w for x,y,z,w in ((a[1],b[2],a[2],b[1]),
                                         (a[2],b[0],a[0],b[2]),
                                         (a[0],b[1],a[1],b[0])))


def val(n,p):
    if n==0:
        return INF
    r=0
    while n%p==0:
        n//=p
        r+=1
    return r


def angle(a,b,p):
    return min(val(t,p) for t in cross(a,b))


def depth(a,b,c,p):
    return val(sum(x*y for x,y in zip(cross(a,b),c)),p)


class Witness:
    def __init__(self,p,L):
        self.p=p
        self.L=L
        self.data={}
        self.marks=[]
        self.bags=[]
        self.tree=[]

    def bag(self,names,parent=None):
        i=len(self.bags)
        self.bags.append(frozenset(names))
        if parent is not None:
            self.tree.append((parent,i))
        return i

    def mark(self,values,d):
        self.marks.append((tuple(values),d))

    def direction(self,A,B):
        p=self.p
        a,b=self.data[A],self.data[B]
        q=p**angle(a,b,p)
        return tuple((y-x)//q for x,y in zip(a,b))

    def letter(self,col):
        Z=("test",len(self.data))
        self.data[Z]=col
        return Z

    def independence(self,A,B,C,parent):
        P=self.letter(self.direction(A,B))
        Q=self.letter(self.direction(A,C))
        b=self.bag((A,B,C,P),parent)
        self.bag((A,C,P,Q),b)
        self.mark((A,B,P),self.L)
        self.mark((A,C,Q),self.L)
        self.mark((A,P,Q),0)

    def shift(self,A,B,C,parent):
        P=self.letter(self.direction(A,B))
        self.bag((A,B,C,P),parent)
        self.mark((A,P),0)
        self.mark((A,B,P),self.L)
        self.mark((A,C,P),self.L)

    def check(self):
        p=self.p
        assert all(any(x%p for x in a) for a in self.data.values())
        for S,t in self.marks:
            assert len(S)==len(set(S)) and any(set(S)<=B for B in self.bags)
            C=[self.data[x] for x in S]
            d=angle(*C,p) if len(C)==2 else depth(*C,p)
            assert (d==0 if t==0 else d>=t),(S,t,d)
        assert max(map(len,self.bags))==4
        vv=defaultdict(set)
        for x,y in self.tree:
            vv[x].add(y)
            vv[y].add(x)
        assert len(self.tree)==len(self.bags)-1
        for Z in self.data:
            at={i for i,B in enumerate(self.bags) if Z in B}
            visit={min(at)}
            while True:
                nxt=visit|{y for x in visit for y in vv[x] if y in at}
                if nxt==visit:
                    break
                visit=nxt
            assert visit==at,(Z,at,visit)
        return len(self.data),len(self.bags),len(self.marks)


def construction(m,p,cubic=False):
    if cubic:
        assert m==1
        L,aa=3,[1,1]
    else:
        L=2**m
        aa=[0]*(m+1)
        for i in reversed(range(m)):
            a=L-aa[i+1]
            assert a%2==0
            aa[i]=a//2
            assert Fraction(aa[i],L).denominator==2**(m-i)
    W=Witness(p,L)
    A='a'
    W.data[A]=(1,0,0)
    Cs=[('c',i) for i in range(m+1)]
    if cubic:
        Cs[-1]=Cs[0]
    for C,a in zip(Cs,aa):
        W.data[C]=(1,p**a,0)
    past=None
    total_cost=0
    for i in range(m):
        B,C,D,E,F=('b',i),Cs[i],('d',i),('e',i),Cs[i+1]
        a,b,c=aa[i],L-aa[i+1],L-aa[i]
        W.data[B]=(1,0,p**b)
        W.data[D]=(1,p**a+p**c,p**L)
        W.data[E]=(1,p**a,p**a)
        base=W.bag((A,B,C,D),past)
        other=W.bag((A,C,D,E),base)
        past=W.bag((A,B,F),base)
        W.independence(A,B,C,base)
        W.shift(C,A,D,base)
        W.shift(C,B,D,base)
        W.independence(A,C,E,other)
        W.independence(C,A,E,other)
        W.independence(C,D,E,other)
        W.independence(D,C,E,other)
        W.mark((C,D,E),L)
        W.independence(A,B,F,past)
        W.mark((A,B,F),L)
        for x,y,d in ((A,C,a),(A,B,b),(C,D,c),(C,E,a),(B,C,a)):
            assert min(L,angle(W.data[x],W.data[y],p))==d
        Dst=lambda x,y: angle(W.data[x],W.data[y],p)
        ball=lambda x,y: max(0,L-Dst(x,y))
        # Sum the individual conditional indices of the explicit charts.
        con=[(A,B,C),(A,C,E),(C,A,E),(C,D,E),(D,C,E),(A,B,F)]
        idx=sum(ball(U,V)+ball(U,Z) for U,V,Z in con)
        idx+=max(ball(C,A),ball(C,D))+max(ball(C,B),ball(C,D))
        old=2*sum(Dst(U,V) for U,V in ((A,C),(A,B),(C,D),(C,E)))
        old+=min(ball(C,A),ball(C,D))
        assert old+idx==13*L-2*a
        total_cost+=old+idx
    if not cubic:
        W.mark((A,Cs[-1]),0)
    slope=Fraction(total_cost,L)
    if cubic:
        assert slope==Fraction(37,3)
    else:
        assert (L*slope).denominator==1 and (L*slope).numerator%2==0
        assert (slope+1-Fraction(aa[0],L)).denominator==2**m
    return L,W.check(),str(slope)


def support_face(m):
    # Check the unique optimum without assuming a closed form.
    L=2**m
    table={0:(0,1)}
    for _ in range(m):
        nxt={}
        for a in range(L//2+1):
            vals=[(E+2*a+b,G) for b,(E,G) in table.items() if 2*a+b<=L]
            assert vals
            best=max(e for e,g in vals)
            nxt[a]=best,sum(g for e,g in vals if e==best)
        table=nxt
    assert max(e for e,g in table.values())==m*L
    assert sum(g for e,g in table.values() if e==m*L)==1
    return L,len(table)


def check_grid():
    prime=11
    c=Fraction(prime*(prime+1),prime**2+prime+1)
    panels=arithmetic=0
    for d,ell in [(3,3)]+[(2**k,2) for k in range(1,8)]:
        for _ in range(26):
            terms={(rng.randint(-3,4),rng.randint(-3,3)) for n in range(12)}
            bases=[Fraction(prime)**(-a)*c**(b*d) for a,b in terms]
            assert len(set(bases))==len(terms)
            coeff=[rng.choice((-3,-1,1,5)) for n in bases]
            values=[sum(a*x**n for a,x in zip(coeff,bases)) for n in range(len(bases))]
            assert any(values)
            panels+=1
            # Denominator protection in one odd/coprime feature.
            lam=Fraction(rng.randrange(30),rng.randrange(1,200))
            k=rng.randrange(1,d)
            while k%ell==0:
                k=rng.randrange(1,d)
            def isdiv(x,t):
                return x.denominator%t==0
            options=[m for m in range(ell) if isdiv(lam+Fraction(m*k,d),d)]
            assert options
            m=options[0]
            assert all(isdiv(lam+Fraction((m+d*j)*k,d),d) for j in range(8))
            arithmetic+=1
    return panels,arithmetic


if __name__=='__main__':
    for m in range(1,9):
        print('realized chain and exposed face',m,construction(m,11),support_face(m))
    for p in (2,3,11):
        print('literal cubic feedback',p,construction(1,p,True))
    print('algebraic specialization panels',*check_grid())
