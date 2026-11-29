#!/usr/bin/env python3
"""Factor-free centralizer dimension checks by commutator nullspaces."""
from collections import defaultdict
from itertools import product

class TraceAlgebra:
    def __init__(self,letters,edges,p):
        self.letters=letters
        self.inds=tuple(letters)+tuple(edges)
        self.p=p
        self.base={}
        self.one=self.key("")
    def key(self,w):
        return tuple("".join(a for a in w if a in uv) for uv in self.inds)
    def count(self,x):
        return tuple(map(len,x[:len(self.letters)]))
    def mulkey(self,a,b):
        return tuple(x+y for x,y in zip(a,b))
    def clean(self,v):
        return {x:c%self.p for x,c in v.items() if c%self.p}
    def of(self,d):
        r=defaultdict(int)
        for w,v in d.items(): r[self.key(w)]+=v
        return self.clean(r)
    def mul(self,A,B):
        r=defaultdict(int)
        for a,c in A.items():
            for b,d in B.items(): r[self.mulkey(a,b)]+=c*d
        return self.clean(r)
    def add(self,A,B,sgn=1):
        s=defaultdict(int,A)
        for w,c in B.items(): s[w]+=sgn*c
        return self.clean(s)
    def power(self,A,n):
        R={self.one:1}
        for i in range(n): R=self.mul(R,A)
        return R
    def layer(self,n):
        if n not in self.base:
            a=defaultdict(set)
            for w in product(self.letters,repeat=n):
                u=self.key(w);a[self.count(u)].add(u)
            self.base[n]=a
        return self.base[n]
    def basis(self,upper):
        return [x for n in range(upper+1) for S in self.layer(n).values() for x in S]
    def nullity(self,U,W):
        W=sorted(W)
        piv={}; p=self.p
        for x in W:
            v=self.add(self.mul(U,{x:1}),self.mul({x:1},U),-1)
            while v:
                k=min(v); c=v[k]
                if k not in piv:
                    piv[k]={a:b*pow(c,-1,p)%p for a,b in v.items()}
                    break
                for a,b in piv[k].items():
                    y=(v.get(a,0)-c*b)%p
                    if y: v[a]=y
                    else: v.pop(a,None)
        return len(W)-len(piv)


hom_columns=hom_grades=inhom_columns=inhom_trials=0
for p in (2,3,5,7):
  for mode in range(3):
    env=TraceAlgebra("abcd" if mode!=2 else "abcdef",
                     ("ab","cd") if mode!=2 else ("ab","cd","ef"),p)
    zero=env.count(env.one)
    C=env.of({"abcd":1,"badc":-1})
    assert sum(C.values())%p==0
    X=env.of({"ab":1,"ba":-1})
    Y=env.of({"cd":1,"dc":-1})
    xy=env.mul(X,Y)
    for U in (C,xy,env.power(C,2)):
        for l in range(5 if mode!=2 else 4):
            for grade,words in env.layer(l).items():
                h=grade[:4]
                if U==xy:
                    okay=(h[0]==h[1] and h[2]==h[3])
                else:
                    okay=len(set(h))==1
                if okay:
                    if mode!=2: want=1
                    else:
                        # Free last two variables in every outside Parikh grade.
                        from math import comb
                        want=comb(grade[4]+grade[5],grade[4])
                else: want=0
                assert env.nullity(U,words)==want,(p,mode,grade,want)
                hom_grades+=1; hom_columns+=len(words)
    if mode==0:
        H=env.add(C,env.of({"ab":1,"d":1}))
        for e in range(1,4):
            F=env.add(env.power(H,e),{env.one:1})
            for l in range(0,6):
                basis=env.basis(l)
                assert env.nullity(F,basis)==l//4+1,(p,e,l)
                inhom_trials+=1; inhom_columns+=len(basis)

# Outside tensor factors really need not commute.
env=TraceAlgebra("abcdef",("ab","cd","ef"),5)
C=env.of({"abcd":1,"badc":-1})
U,V=env.of({"e":1}),env.of({"f":1})
assert env.mul(U,V)!=env.mul(V,U)
assert env.mul(C,U)==env.mul(U,C) and env.mul(C,V)==env.mul(V,C)
print("homogeneous grade tests / commutator columns:",hom_grades,hom_columns)
print("inhomogeneous rank-one tests / commutator columns:",inhom_trials,inhom_columns)
print("noncommuting outside centralizer and signed zero sum: PASS")
