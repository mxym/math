#!/usr/bin/env python3
"""Direct finite-field point solving and periodic companion checks."""
from itertools import product
from random import Random

class GF:
    def __init__(self,p,g):
        self.p=p; self.g=tuple(g); self.h=len(g)-1
        self.size=p**self.h

    def unpack(self,a):
        z=[]
        for _ in range(self.h):
            a,r=divmod(a,self.p); z.append(r)
        return z

    def pack(self,a):
        r=0
        for x in reversed(a):
            r=r*self.p+x%self.p
        return r

    def add(self,a,b):
        if self.p==2:
            return a^b
        return self.pack([x+y for x,y in zip(self.unpack(a),self.unpack(b))])

    def neg(self,a):
        if self.p==2:
            return a
        return self.pack([-x for x in self.unpack(a)])

    def sub(self,a,b):
        return self.add(a,self.neg(b))

    def mul(self,a,b):
        if self.p==2:
            mod=self.pack(self.g)
            hi=1<<(self.h-1)
            c=0
            while b:
                if b&1:
                    c^=a
                b>>=1
                a=((a<<1)^mod) if a&hi else a<<1
            return c
        x,y=self.unpack(a),self.unpack(b)
        z=[0]*(2*self.h-1)
        for i,u in enumerate(x):
            for j,v in enumerate(y):
                z[i+j]+=u*v
        for j in range(len(z)-1,self.h-1,-1):
            u=z[j]%self.p
            for k,v in enumerate(self.g[:-1]):
                z[j-self.h+k]-=u*v
        return self.pack(z[:self.h])

    def power(self,a,n):
        if n<0:
            assert a
            n%=self.size-1
        z=1
        while n:
            if n&1:
                z=self.mul(z,a)
            n//=2
            a=self.mul(a,a)
        return z

    def total(self,seq):
        z=0
        for x in seq:
            z=self.add(z,x)
        return z

    def mm(self,A,B):
        return [[self.total(self.mul(x,y) for x,y in zip(a,b)) for b in zip(*B)] for a in A]

    def mv(self,A,x):
        return tuple(self.total(self.mul(v,w) for v,w in zip(a,x)) for a in A)

def prime_divisors(n):
    i=2
    while i*i<=n:
        if n%i==0:
            yield i
            while n%i==0:
                n//=i
        i+=1
    if n>1:
        yield n

def poly_trim(a):
    a=list(a)
    while a and not a[-1]:
        a.pop()
    return tuple(a)

def pgcd(a,b,p):
    a,b=poly_trim(a),poly_trim(b)
    while b:
        u=list(a)
        q=pow(b[-1],-1,p)
        for i in range(len(a)-len(b),-1,-1):
            c=u[i+len(b)-1]*q%p
            for j,t in enumerate(b):
                u[i+j]=(u[i+j]-c*t)%p
        a,b=b,poly_trim(u)
    return len(a)-1

def make_field(p,h):
    if h==1:
        return GF(p,(0,1))
    rng=Random(7919+p*23+h)
    for _ in range(10000):
        g=(rng.randrange(1,p),)+tuple(rng.randrange(p) for _ in range(h-1))+(1,)
        F=GF(p,g)
        x=p
        if F.power(x,p**h)!=x:
            continue
        if all(pgcd(g,F.unpack(F.sub(F.power(x,p**(h//l)),x)),p)==0
               for l in prime_divisors(h)):
            return F
    raise AssertionError("test field construction")

def reduced(rows,n,F):
    rows=[list(a) for a in rows]
    rank=0
    piv=[]
    for i in range(n):
        j=next((j for j in range(rank,len(rows)) if rows[j][i]),None)
        if j is None:
            continue
        rows[rank],rows[j]=rows[j],rows[rank]
        inv=F.power(rows[rank][i],-1)
        rows[rank]=[F.mul(inv,x) for x in rows[rank]]
        for j,r in enumerate(rows):
            f=r[i]
            if j!=rank and f:
                rows[j]=[F.sub(x,F.mul(y,f)) for x,y in zip(r,rows[rank])]
        rank+=1; piv.append(i)
    return rows,piv

def kernel(rows,n,F):
    A,piv=reduced(rows,n,F)
    vs=[]
    for j in range(n):
        if j in piv:
            continue
        v=[0]*n; v[j]=1
        for i,k in enumerate(piv):
            v[k]=F.neg(A[i][j])
        vs.append(v)
    return vs

def inverse(A,F):
    d=len(A)
    M,J=reduced([list(a)+[int(i==j) for j in range(d)] for i,a in enumerate(A)],d,F)
    assert len(J)==d
    return [row[d:] for row in M]

def rank(A,F):
    return len(reduced(A,len(A[0]),F)[1])

def fixed_space(C,F):
    d=len(C); h=F.h; p=F.p; cols=[]
    for j in range(d):
        for k in range(h):
            x=[0]*d; x[j]=p**k
            y=F.mv(C,[F.power(v,p) for v in x])
            cols.append([u for i in range(d) for u in F.unpack(F.sub(y[i],x[i]))])
    kp=make_field(p,1)
    raw=kernel(list(zip(*cols)),d*h,kp)
    return [tuple(F.pack(x[i*h:(i+1)*h]) for i in range(d)) for x in raw]

def arith_panels():
    rng=Random(50687)
    complete=checks=twist=nonlinear=excluded=0
    for p,f,h in [(2,1,6),(2,2,12),(3,1,8),(3,2,12)]:
        F=make_field(p,h)
        q=p**f
        base=make_field(p,1)
        vv=[F.unpack(F.sub(F.power(p**j,q),p**j)) for j in range(h)]
        Z=[F.pack(v) for v in kernel(list(zip(*vv)),h,base)]
        ids=[F.total(F.mul(x,y) for x,y in zip(v,Z))
             for v in product(range(p),repeat=len(Z))]
        assert len(set(ids))==q and all(F.power(a,q)==a for a in ids)
        for trial in range(28):
            d=1+trial%2
            while True:
                C=[[rng.choice(ids) for _ in range(d)] for _ in range(d)]
                if rank(C,F)==d:
                    break
            S=fixed_space(C,F)
            if len(S)!=d:
                excluded+=1
                continue
            complete+=1
            J=[[int(i==j) for j in range(d)] for i in range(d)]
            ordinary=[row[:] for row in J]
            for j in range(f):
                J=F.mm(J,[[F.power(x,p**j) for x in row] for row in C])
                ordinary=F.mm(ordinary,C)
            twist+=int(J!=ordinary)
            N=inverse(J,F)
            X=list(zip(*S)); assert rank(X,F)==d
            E=[]
            for x in S:
                y=tuple(F.power(t,q) for t in x)
                assert F.mv(N,x)==y
                nonlinear+=int(F.mv(J,x)!=y)
                left=[z for z in product(range(p),repeat=d) if F.mv(X,z)==y]
                assert len(left)==1
                E.append(left[0]); checks+=1
            R=list(zip(*E))
            assert rank(R,base)==d
            assert F.mm(N,X)==F.mm(X,R)
            for coeff in product(range(p),repeat=d):
                def poly(A,FF):
                    I=[[int(i==j) for j in range(d)] for i in range(d)]
                    current=[row[:] for row in I]
                    for c in reversed(coeff):
                        current=FF.mm(current,A)
                        for i in range(d):
                            current[i][i]=FF.add(current[i][i],c)
                    return current
                assert rank(poly(N,F),F)==rank(poly(R,base),base)
                checks+=1
    assert twist and nonlinear
    return complete,checks,twist,nonlinear,excluded

def period_checks():
    rng=Random(80721)
    count=states=orders=nonminimal=0
    for F in [make_field(2,2),make_field(3,1),make_field(2,1)]:
        p=F.p; q=F.size
        for d in (1,2,3,4):
            for _ in range(24):
                row=[rng.randrange(q) for _ in range(d-1)]+[rng.randrange(1,q)]
                C=[row]+[[int(i-1==j) for j in range(d)] for i in range(1,d)]
                Cinv=inverse(C,F)
                x0=tuple(rng.randrange(q) for _ in range(d)); x=x0
                orbit=[]
                while not orbit or x!=x0:
                    orbit.append(x)
                    x=tuple(F.power(y,p**(F.h-1)) for y in F.mv(Cinv,x))
                L=len(orbit); b=rank(orbit,F); cs=[x[0] for x in orbit]
                for n,x in enumerate(orbit):
                    exp=tuple(F.power(cs[(n+j)%L],p**j) for j in range(d))
                    assert exp==x
                R=[[F.power(cs[(n+j)%L],p**j) for j in range(d+1)] for n in range(L)]
                if b==0:
                    assert not any(cs)
                else:
                    assert rank([r[:b] for r in R],F)==b
                    assert rank([r[:b+1] for r in R],F)==b
                    assert rank([r[1:b+1] for r in R],F)==b
                count+=1;states+=L;orders+=b;nonminimal+=int(b<d)
    assert nonminimal
    return count,states,orders,nonminimal

def main():
    print("Arithmetic norm panels, exact checks, genuinely twisted products, inverse distinctions, small host omissions:",
          *arith_panels())
    print("Companion panels, direct cycle states, summed minimal ranks, nonminimal input orders:",
          *period_checks())

if __name__=="__main__":
    main()
