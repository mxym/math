#!/usr/bin/env python3
"""Mixed-characteristic anchored/projective formula versus raw kernels."""
from itertools import product
from random import Random


def gmul(a,b,n,poly):
    r=0
    while b:
        if b&1:
            r^=a
        b>>=1
        a<<=1
        if a>>n:
            a^=poly
    return r


class Target:
    def __init__(self,p):
        self.p=p
        self.q=16 if p==2 else p
        q=self.q
        self.M=[[gmul(a,b,4,0b10011) if p==2 else a*b%p
                 for b in range(q)] for a in range(q)]
        self.A=[[a^b if p==2 else (a+b)%p for b in range(q)] for a in range(q)]
        self.N=[a if p==2 else (-a)%p for a in range(q)]
        self.Z=[0]+[self.M[a].index(1) for a in range(1,q)]
    def pow(self,a,n):
        r=1
        for _ in range(n):
            r=self.M[r][a]
        return r
    def sum(self,vals):
        r=0
        for v in vals:
            r=self.A[r][v]
        return r
    def multi(self,vals):
        r=1
        for v in vals:
            r=self.M[r][v]
        return r
    def rank(self,mat):
        # Maintain reduced pivot vectors keyed by their first nonzero entry.
        out={}
        for row in mat:
            a=list(row)
            for j in range(len(a)):
                if not a[j]:
                    continue
                if j not in out:
                    d=self.M[self.Z[a[j]]]
                    out[j]=[d[t] for t in a[j:]]
                    break
                v=self.M[self.N[a[j]]]
                a[j:]=[self.A[x][v[y]] for x,y in zip(a[j:],out[j])]
        return len(out)
    def psi(self,q,s):
        p=2 if q==4 else q
        assert p!=self.p
        root=next(a for a in range(2,self.q) if self.pow(a,p)==1)
        return self.pow(root,s%p)


def smul(q,a,b):
    return gmul(a,b,2,0b111) if q==4 else a*b%q


def sdiv(q,a,b):
    u=next(u for u in range(1,q) if smul(q,b,u)==1)
    return smul(q,a,u)


def sdot(q,x,y):
    r=0
    for a,b in zip(x,y):
        c=smul(q,a,b)
        r=r^c if q==4 else (r+c)%q
    return r


def points(qs):
    return list(product(*(range(q) for q in qs)))


def anchored_rank(F,qs,ns,ctr):
    total=0
    checks=0
    for mask in range(1<<len(qs)):
        S=[i for i in range(len(qs)) if mask>>i&1]
        if not S:
            total+=bool(ctr[(0,)*len(qs)])
            continue
        Q=[qs[i] for i in S]
        X=points(Q)
        co={}
        for z in X:
            a=0
            for T in range(1<<len(S)):
                v=[0]*len(qs)
                for j,i in enumerate(S):
                    if T>>j&1:
                        v[i]=z[j]
                f=ctr[tuple(v)]
                a=F.A[a][F.N[f] if (len(S)-T.bit_count())%2 else f]
            co[z]=a
        pnorm=F.Z[F.multi(q%F.p for q in Q)]
        fhat={}
        for eta in X:
            s=0
            for z in X:
                c=F.multi(F.psi(q,-smul(q,a,b))
                          for q,a,b in zip(Q,eta,z))
                s=F.A[s][F.M[c][co[z]]]
            fhat[eta]=F.M[pnorm][s]
        R=list(product(*(range(1,q) for q in Q)))
        T=[[fhat[tuple(sdiv(q,s,t) for q,s,t in zip(Q,c,r))]
            for c in R] for r in R]
        rk=F.rank(T)
        assert bool(rk)==any(co.values())
        lines=1
        for i in S:
            lines*=(qs[i]**ns[i]-1)//(qs[i]-1)
        total+=lines*rk
        checks+=1
    return total,checks


def rawkernel(F,qs,ns,phi):
    X=list(product(*(product(range(q),repeat=n) for q,n in zip(qs,ns))))
    return F.rank([[phi[tuple(sdot(q,u,v) for q,u,v in zip(qs,x,y))]
                    for y in X] for x in X])


def tests():
    rng=Random(410577271)
    K2,K7=Target(2),Target(7)
    checks=0
    masses=0
    for F,Q,N,t in ((K2,(3,),(3,),10),(K2,(5,),(2,),9),(K7,(4,),(3,),5),
                    (K7,(3,4),(1,2),6),(K2,(3,5),(2,1),7),
                    (K2,(3,5),(1,2),4)):
        for _ in range(t):
            phi={x:rng.randrange(F.q) for x in points(Q)}
            r,b=anchored_rank(F,Q,N,phi)
            assert r==rawkernel(F,Q,N,phi),(Q,N,phi,r)
            masses+=b
            checks+=1
    # Characteristic-two multiplier group of order four is not semisimple.
    f={(x,):int(x in (1,4)) for x in range(5)}
    assert anchored_rank(K2,(5,),(1,),f)[0]==2
    assert anchored_rank(K2,(5,),(2,),f)[0]==12
    assert rawkernel(K2,(5,),(2,),f)==12
    mixed=0
    for N,t in (((1,1,1),5),((2,1,1),5),((2,2,1),3)):
        for _ in range(t):
            phi={x:rng.randrange(16) for x in points((2,3,5))}
            A={x:phi[(0,)+x] for x in points((3,5))}
            B={x:phi[(1,)+x]^A[x] for x in A}
            r,ca=anchored_rank(K2,(3,5),N[1:],A)
            s,cb=anchored_rank(K2,(3,5),N[1:],B)
            assert r+N[0]*s==rawkernel(K2,(2,3,5),N,phi)
            masses+=ca+cb
            mixed+=1
    print(f"cross-characteristic kernel ranks {checks}; hybrid tables {mixed}; anchored block checks {masses}")
    print("nonsemisimple F5 multiplier block rank 2; two-dimensional expanded rank 12")
    hybrid={x:int(x[0]!=0 and x[1]!=0) for x in points((4,3))}
    for n,m in ((1,1),(1,2),(2,1),(2,2)):
        assert rawkernel(K2,(4,3),(n,m),hybrid)==n*n*((3**m-1)//2)
    print("hybrid F4 x F3 to F2 four exact product-exponent ranks")


if __name__=="__main__":
    tests()
