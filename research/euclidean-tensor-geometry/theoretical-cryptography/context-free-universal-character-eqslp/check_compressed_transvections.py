#!/usr/bin/env python3
"""Check the compressed transvection simulation in fixed dimension."""
from random import Random

def ident(d):return tuple(tuple(int(i==j) for j in range(d)) for i in range(d))
def tran(i,j,n):return tuple(tuple(int(k==l)+n*int((k,l)==(i,j))
                                   for l in range(3)) for k in range(3))
def perm(dest):return tuple(tuple(int(i==dest[j]) for j in range(3)) for i in range(3))
def mul(A,B,p=None):
    if p is None:
        return tuple(tuple(sum(x*y for x,y in zip(r,s)) for s in zip(*B)) for r in A)
    return tuple(tuple(sum(x*y for x,y in zip(r,s))%p for s in zip(*B)) for r in A)
def mv(A,v,p=None):
    z=tuple(sum(x*y for x,y in zip(r,v)) for r in A)
    return z if p is None else tuple(x%p for x in z)
def lift(A):
    P=tuple(tuple(1+max(0,x) for x in r) for r in A)
    N=tuple(tuple(1+max(0,-x) for x in r) for r in A)
    return tuple(x+y for x,y in zip(P,N))+tuple(y+x for x,y in zip(P,N))

I=ident(3)
A=(I,tran(0,1,1),tran(0,1,-1),perm((1,2,0)),perm((2,0,1)),perm((0,2,1)))
B=tuple(lift(C) for C in A)
inverse=(0,2,1,4,3,5)
seed=(1,2,1,1,1,1)
assert {x for m in B for r in m for x in r}=={1,2}

class Words:
    def __init__(self):
        self.nodes=[(None,k) for k in range(len(A))]
        self.inverses={k:inverse[k] for k in range(len(A))}
        self.reversed={k:k for k in range(len(A))}
        self.lens=[1]*len(A)
    def concat(self,*p):
        assert p
        ans=p[0]
        for j in p[1:]:
            self.nodes.append((ans,j));self.lens.append(self.lens[ans]+self.lens[j])
            ans=len(self.nodes)-1
        return ans
    def inv(self,n):
        if n not in self.inverses:
            i,j=self.nodes[n]
            r=self.concat(self.inv(j),self.inv(i))
            self.inverses[n]=r;self.inverses[r]=n
        return self.inverses[n]
    def rev(self,n):
        if n not in self.reversed:
            i,j=self.nodes[n]
            r=self.concat(self.rev(j),self.rev(i))
            self.reversed[n]=r;self.reversed[r]=n
        return self.reversed[n]
    def prod(self,n,m):
        v=self.concat(3,m,4)
        return self.concat(5,n,v,self.inv(n),self.inv(v),5)
    def evaluate(self,matrices,p=None,timesteps=False):
        vals=[]
        for i,j in self.nodes:
            if i is None:vals.append(matrices[j])
            else:
                vals.append(mul(vals[j],vals[i],p) if timesteps else mul(vals[i],vals[j],p))
        return vals
    def small(self,n):
        i,j=self.nodes[n]
        return [j] if i is None else self.small(i)+self.small(j)

def literal_controls():
    c=0
    for a in range(-4,5):
        for b in range(-4,5):
            W=Words()
            x=W.concat(*([1 if a>0 else 2]*abs(a) or [0]))
            y=W.concat(*([1 if b>0 else 2]*abs(b) or [0]))
            xy=W.prod(x,y)
            w=W.rev(xy)
            literal=W.small(w)
            assert W.evaluate(A)[xy]==tran(0,1,a*b)
            z=seed
            for sym in literal:
                z=mv(B[sym],z)
            assert (z[0]-z[3],z[1]-z[4],z[2]-z[5])==(a*b,1,0)
            for _ in range(4):
                z=mv(B[0],z)
                assert z[0]-z[3]==a*b
            c+=1
    return c

def gates():
    rng=Random(918)
    panels=gate_count=lengthbits=eq=0
    for t in range(100):
        W=Words()
        R=[(0,0),(1,1)]
        for _ in range(16):
            i,a=rng.choice(R);j,b=rng.choice(R)
            typ=rng.randrange(3)
            if typ==0:R.append((W.concat(i,j),a+b))
            if typ==1:R.append((W.concat(i,W.inv(j)),a-b))
            if typ==2:R.append((W.prod(i,j),a*b))
        for n,v in R:
            W.rev(n)
        signed=W.evaluate(A)
        for n,v in R:
            assert signed[n]==tran(0,1,v)
            lengthbits=max(lengthbits,W.lens[n].bit_length())
            eq+=v==0;gate_count+=1
        for p in (65521,1000003):
            vals=W.evaluate(B,p,timesteps=True)
            for n,v in R:
                e=mv(vals[W.rev(n)],seed,p)
                assert (e[0]-e[3])%p==v%p and (e[1]-e[4])%p==1
        panels+=1
    # Long shared product: length vastly exceeds the 20 gate input.
    W=Words()
    x=W.concat(1,1)
    v=2
    for j in range(19):
        x=W.prod(x,x)
        v=v*v
    n=W.rev(x)
    p=65521
    e=mv(W.evaluate(B,p,timesteps=True)[n],seed,p)
    assert (e[0]-e[3])%p==v%p
    return panels,gate_count,lengthbits,eq,W.lens[x].bit_length(),v.bit_length()

if __name__=="__main__":
    print("Literal signed products and cofinal padding:",literal_controls())
    print("Compressed panels / gates / max short word bits / zeros / long word bits / output bits:",*gates())
