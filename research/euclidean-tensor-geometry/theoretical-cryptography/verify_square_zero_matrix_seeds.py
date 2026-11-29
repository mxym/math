#!/usr/bin/env python3
"""Standard-library finite generation checks for square-zero-matrix-seeds.md."""
from itertools import product
import random


def unpack(x,p,n):
    out = []
    for _ in range(n):
        x,z = divmod(x,p)
        out.append(z)
    return out


def pack(v,p):
    out = 0
    for x in reversed(v):
        out = p*out+x
    return out


def reduced(a, b, p):
    a = a[:]
    for j in range(len(a)-1,len(b)-2,-1):
        if a[j]:
            c = a[j]
            for i in range(len(b)):
                a[j-len(b)+1+i] = (a[j-len(b)+1+i]-c*b[i]) % p
    return a[:len(b)-1]


class Field:
    def __init__(self,p,d):
        self.p, self.d, self.size = p,d,p**d
        self.digits = [unpack(i,p,d) for i in range(self.size)]
        self.poly = None
        for aa in product(range(p),repeat=d):
            v = list(aa)+[1]
            if not any(not any(reduced(v,list(ss)+[1],p))
                       for j in range(1,d//2+1)
                       for ss in product(range(p),repeat=j)):
                self.poly = v
                break
        assert self.poly is not None

    def plus(self,a,b):
        return a^b if self.p==2 else pack([(x+y)%self.p for x,y in zip(
            self.digits[a],self.digits[b])],self.p)

    def neg(self,a):
        return a if self.p==2 else pack([(-x)%self.p for x in self.digits[a]],self.p)

    def times(self,a,b):
        p,d = self.p,self.d
        out = [0]*(2*d-1)
        for i,x in enumerate(self.digits[a]):
            if x:
                for j,y in enumerate(self.digits[b]):
                    out[i+j] = (out[i+j]+x*y)%p
        return pack(reduced(out,self.poly,p),p)

    def power(self,a,m):
        r = 1
        while m:
            if m&1:
                r = self.times(r,a)
            a = self.times(a,a)
            m >>= 1
        return r

    def trace(self,x):
        tr = 0
        for _ in range(self.d):
            tr = self.plus(tr,x)
            x = self.power(x,self.p)
        assert tr < self.p
        return tr


def frank(M,F):
    if not M:
        return 0
    M = [list(r) for r in M]
    t = 0
    for j in range(len(M[0])):
        at = next((i for i in range(t,len(M)) if M[i][j]),None)
        if at is None:
            continue
        M[t],M[at] = M[at],M[t]
        inv = F.power(M[t][j],F.size-2)
        for i in range(t+1,len(M)):
            if M[i][j]:
                f = F.neg(F.times(M[i][j],inv))
                M[i] = [F.plus(a,F.times(f,b)) for a,b in zip(M[i],M[t])]
        t += 1
    return t


def tall_case(p,n,k,s,mode,rng):
    E,K,F=Field(p,n),Field(p,k),Field(p,1)
    sc=s+1
    wtrace = next((x for x in range(1,K.size) if K.trace(x)),None) if mode=="trace" else None
    wdeg = p if k>1 else 1 # the root of the irreducible polynomial
    h = min(s,n)
    def vander(x,len_):
        return [K.power(x,p**i) for i in range(len_)]
    def reducer(x):
        if mode=="rotate":
            return E.digits[x] + [0]*(sc-n)
        hres = h if mode=="split" else 2
        return vander(x,hres) + [0]*(sc-hres)
    def grade(x,l):
        row = [0]*sc
        if mode=="split" and l < h:
            x_b = E.times(x,p**(l-1))*p**n # disjoint basis blocks
            row[:h] = vander(x_b,h)
        elif mode=="trace" and l==1:
            row[1] = K.times(wtrace,K.power(x,p))
        elif mode=="rotate" and l<n:
            row[:n] = [K.times(wdeg,c) for c in E.digits[E.times(x,p**l)]]
        else:
            row[l] = x
        return row
    count = 0
    if E.size**sc <= 4096:
        data = product(range(E.size),repeat=sc)
    else:
        data = ((rng.randrange(E.size) if i%3 else 0,)+
                tuple(rng.randrange(E.size) for _ in range(s)) for i in range(160))
    for entry in data:
        x, bs = entry[0], entry[1:]
        cols = [reducer(x)]+[
            [K.plus(a,b) for a,b in zip(reducer(bs[l-1]),grade(x,l))]
            for l in range(1,sc)]
        expected = sc if x else frank([E.digits[b] for b in bs],F)
        assert frank(cols,K)==expected, (p,n,k,s,mode,entry)
        count += 1
    return count


def field_map_basis(p,a,b,h):
    # Tall evaluation construction and, if needed, its transpose.
    if a < b:
        return [list(zip(*m)) for m in field_map_basis(p,b,a,h)]
    E=Field(p,a)
    mats=[]
    for u in range(h):
        for z in range(a):
            cols=[E.digits[E.times(p**z,E.power(p**j,p**u))] for j in range(b)]
            mats.append(list(zip(*cols)))
    return mats


def wide_checks(rng):
    count=0
    for p,n,k,s in ((2,4,2,2),(2,5,2,2),(2,4,1,3),(3,3,1,2),(2,6,2,3)):
        assert n>=k*s
        t=min(k,s)
        A=field_map_basis(p,k,n,t)
        B=field_map_basis(p,k*s,n,1)
        assert len(A)+len(B)==(t+1)*n
        F=Field(p,1)
        def mv(mat,x):
            return [sum(a*b for a,b in zip(row,x))%p for row in mat]
        for i in range(200):
            x=[0]*n if i%3==0 else [rng.randrange(p) for _ in range(n)]
            bs=[[rng.randrange(p) for _ in range(n)] for _ in range(s)]
            cols=[mv(mat,x)+sum((mv(mat,b) for b in bs),[]) for mat in A]
            cols += [[0]*k+mv(mat,x) for mat in B]
            expect=k*(s+1) if any(x) else k*frank(bs,F)
            assert frank(cols,F)==expect
            count+=1
    return count


def multiply2(a,b):
    u,z=unpack(a,2,4),unpack(b,2,4)
    return pack([sum(u[2*i+l]*z[2*l+j] for l in range(2))%2
                    for i in range(2) for j in range(2)],2)


def universal_checks():
    # Left regular module C=R=M_2(F_2). Use actual noncommuting multiplication.
    k,d,n,h=8,4,2,4
    K,F=Field(2,k),Field(2,1)
    c=0
    for v in product(range(1<<d),repeat=n):
        a=[unpack(multiply2(1<<j,x),2,d) for x in v for j in range(d)]
        expected=frank(a,F)
        dual=[pack([row[i] for row in a],2) for i in range(d)]
        M=[[K.power(x,2**i) for i in range(h)] for x in dual]
        assert frank(M,K)==expected
        c+=1
    return c


def dual_compression_checks():
    count=0
    for p,n,s in ((2,2,2),(2,3,2),(2,2,3),(3,2,2)):
        FF=Field(p,1)
        if p**((s+1)*(n+1)) <= 100000:
            E=list(product(range(p),repeat=s))
            S=set()
            for u in E:
                for alpha in range(p):
                    for x in product(range(p),repeat=n):
                        rad=tuple(tuple(v*t%p for t in x) for v in u)
                        if any(u):
                            # Independently enumerate the b_j dot u values.
                            vals={sum(a*b for a,b in zip(u,bb))%p for bb in E}
                        else:
                            vals={0}
                        for bs in product(vals,repeat=n):
                            c=tuple((alpha*t+b)%p for t,b in zip(x,bs))
                            S.add((c,rad))
            dual_count=sum(frank(a,FF)<=1 for a in (
                [v[i*n:(i+1)*n] for i in range(s)]
                for v in product(range(p),repeat=s*n)))
            assert len(S)==p**n*dual_count
            assert all(frank(D,FF)<=1 for _,D in S)
            count+=len(S)
        K=Field(p,max(s,n))
        for uu,xx in product(range(1,p**s),range(1,p**n)):
            assert K.times(uu,xx)
            count+=1
    return count


if __name__=="__main__":
    rng = random.Random(77269)
    fixtures = ((2,2,4,2,"split"), (2,4,8,3,"split"), (3,2,5,2,"split"),
                (2,3,3,1,"split"), (2,3,4,2,"trace"), (2,4,4,2,"trace"),
                (3,2,3,2,"trace"), (2,3,3,2,"rotate"), (2,3,4,3,"rotate"),
                (3,2,2,3,"rotate"), (2,5,5,4,"rotate"), (3,1,1,2,"rotate"))
    summary = {}
    for p,n,k,s,mode in fixtures:
        summary[mode] = summary.get(mode,0)+tall_case(p,n,k,s,mode,rng)
    print("PASS: tall evaluation ranks",summary)
    print("PASS: independent wide stack",wide_checks(rng))
    print("PASS: noncommutative multiplication dual",universal_checks())
    print("PASS: square-zero common-dual compression",dual_compression_checks())
