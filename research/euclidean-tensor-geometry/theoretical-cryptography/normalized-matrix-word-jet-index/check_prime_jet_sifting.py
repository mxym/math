#!/usr/bin/env python3
"""Compare prime-field jet sifting to full enumeration of tiny groups."""
import itertools
import random

class Jets:
    def __init__(self, p, d, K):
        self.p, self.d, self.K = p,d,K
        self.dd = d*d
        self.n = (K-1)*self.dd
        self.id = (0,)*self.n
        h = 1
        while h<K:
            h *= p
        self.exponent = h

    def mul(self, a, b):
        d,K,n,p,dd = self.d,self.K,self.n,self.p,self.dd
        z = [x+y for x,y in zip(a,b)]
        for u in range(1,K):
            for v in range(1,K-u):
                ia,ib,ic = (u-1)*dd,(v-1)*dd,(u+v-1)*dd
                for i in range(d):
                    for h in range(d):
                        x = a[ia+i*d+h]
                        if x:
                            for j in range(d):
                                z[ic+i*d+j] += x*b[ib+h*d+j]
        return tuple(x%p for x in z)

    def power(self,a,n):
        g = self.id
        while n:
            if n&1: g = self.mul(g,a)
            n >>= 1
            if n: a = self.mul(a,a)
        return g

    def inverse(self,a):
        return self.power(a,self.exponent-1)

    def comm(self,a,b):
        return self.mul(self.mul(a,b),self.inverse(self.mul(b,a)))

    def make(self, terms):
        a = [0]*self.n
        for u,i,j,x in terms:
            a[(u-1)*self.dd+i*self.d+j] = x%self.p
        return tuple(a)

    def degree(self,a):
        return next((i//self.dd+1 for i,x in enumerate(a) if x),0)

    def exact(self,S):
        """Independent BFS: trivial equality of raw finite tuples, no pivots."""
        seen, queue = {self.id}, [self.id]
        for a in queue:
            for b in S:
                g = self.mul(a,b)
                if g not in seen:
                    seen.add(g)
                    queue.append(g)
        return seen

    def sift(self, S):
        basis = {}
        ins = comm_used = powers_used = 0
        while True:
            pairs = sorted(basis.items())
            todo = [(g,0) for g in S]
            todo += [(self.power(g,self.p),1) for i,g in pairs]
            todo += [(self.comm(g,h),2) for (i,g),(j,h) in itertools.combinations(pairs,2)]
            for a, kind in todo:
                for i in range(self.n):
                    x = a[i]
                    if not x: continue
                    if i not in basis:
                        basis[i] = self.power(a,pow(x,-1,self.p))
                        assert basis[i][i]==1 and not any(basis[i][:i])
                        ins += 1
                        comm_used += int(kind==2)
                        powers_used += int(kind==1)
                        break
                    a = self.mul(self.inverse(self.power(basis[i],x)),a)
                    assert not any(a[:i+1])
                else:
                    assert a==self.id
                    continue
                break
            else:
                assert len(basis)==ins
                return basis,comm_used,powers_used

rng = random.Random(20261129)
checks = total = nonidentity = cp = pp = 0
cases = [(p,1,K,False,4) for p in (2,3,5) for K in range(1,7)]
cases += [(2,2,K,False,7) for K in (2,3,4)]
cases += [(3,2,K,False,5) for K in (2,3)]
cases += [(p,3,K,True,5) for p in (2,3) for K in (2,3,4)]
for p,d,K,strict,count in cases:
    J = Jets(p,d,K)
    for it in range(count):
        S = [J.make([(u,i,j,rng.randrange(p)) for u in range(1,K)
                     for i in range(d) for j in range(d) if not strict or i<j])
             for ix in range(rng.randrange(1,4))]
        values = J.exact(S)
        B, uc, up = J.sift(S)
        assert all(g in values for g in B.values())
        assert len(values)==p**len(B)
        assert max(map(J.degree,values))==max([J.degree(g) for g in B.values()]+[0])
        for k in range(1,K+1):
            prefix = (k-1)*J.dd
            group_kernel = sum(int(not any(v[:prefix])) for v in values)
            assert group_kernel==p**sum(int(i>=prefix) for i in B)
        checks += 1
        total += len(values)
        nonidentity += sum(int(g!=J.id) for g in S)
        cp += uc
        pp += up

large = 0
for p in (1000000007,2305843009213693951):
    for r in (3,5,7,10):
        J = Jets(p,3,r+1)
        A = J.make([(1,0,1,1)])
        B = J.make([(1,1,2,1)])
        C = J.make([(2,0,2,1),(r,0,2,1)])
        b,uc,up = J.sift([A,B,C])
        assert len(b)==4 and uc==1 and up==0
        assert sorted(map(J.degree,b.values()))==[1,1,2,r]
        assert J.degree(J.mul(C,J.inverse(J.comm(A,B))))==r
        large += 1

scalar = 0
for p in (2,3,5,7):
    for h in range(1,5):
        k = p**h
        # Direct polynomial freshman's dream truncated to the leading term.
        if k <= 100:
            J = Jets(p,1,k+1)
            z = J.make([(1,0,0,1)])
            assert J.power(z,k)==J.make([(k,0,0,1)])
            scalar += 1
print("Enumerated groups / finite values / nontrivial inputs / inserted commutators / inserted p-powers:",checks,total,nonidentity,cp,pp)
print("Large-prime sifting panels / exact scalar Frobenius contacts:",large,scalar)
