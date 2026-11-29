#!/usr/bin/env python3
"""Exact finite replay of coherent record accumulation and signed S."""
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")


def bits(x):
    while x:
        e=x&-x
        yield e
        x^=e


def dot(x,y):
    return (x&y).bit_count()&1


def powerset_span(V):
    A=[0]
    for v in V:
        A += [u^v for u in A]
    return A


class Field:
    def __init__(self,mod):
        self.a=mod.bit_length()-1
        self.q=1<<self.a
        self.mod=mod
        self.M=[[self.raw(x,y) for y in range(self.q)] for x in range(self.q)]
        self.inv=[0]+[row.index(1) for row in self.M[1:]]
        self.tr=[]
        for x in range(self.q):
            s=0
            for i in range(self.a):
                s^=x
                x=self.M[x][x]
            assert s in (0,1)
            self.tr.append(s)

    def raw(self,x,y):
        z=0
        while y:
            if y&1:
                z^=x
            y>>=1
            x<<=1
            if x&self.q:
                x^=self.mod
        return z

    def pair(self,x,y):
        return self.tr[self.M[x][y]]

    def orthobasis(self):
        B=[1<<i for i in range(self.a)]
        U=[]
        while B:
            e=next((b for b in B if self.pair(b,b)),0)
            if e:
                B.remove(e)
                B=[b^(e if self.pair(b,e) else 0) for b in B]
                U.append(e)
            else:
                u=B.pop()
                v=next(b for b in B if self.pair(b,u))
                B.remove(v)
                B=[b^(u if self.pair(b,v) else 0)^(v if self.pair(b,u) else 0) for b in B]
                w=U.pop()
                U += [w^u,w^v,w^u^v]
        assert all(self.pair(x,y)==(i==j) for i,x in enumerate(U) for j,y in enumerate(U))
        return U

    def solve(self,rows,n):
        rows=list(map(list,rows))
        piv=[]
        r=0
        for j in range(n):
            u=next((u for u in range(r,len(rows)) if rows[u][j]),None)
            if u is None:
                continue
            rows[r],rows[u]=rows[u],rows[r]
            rows[r]=t=[self.M[self.inv[rows[r][j]]][x] for x in rows[r]]
            for v,A in enumerate(rows):
                c=A[j]
                if v!=r and c:
                    rows[v]=[x^self.M[c][y] for x,y in zip(A,t)]
            piv.append(j)
            r+=1
        if any(u[-1] for u in rows[r:]):
            return None
        out=[0]*n
        for u,j in enumerate(piv):
            out[j]=rows[u][-1]
        return out


class Code:
    def __init__(self,mod):
        self.F=F=Field(mod)
        self.B=F.orthobasis()
        self.a,self.q=F.a,F.q
        self.n=self.a*(self.q-1)
        self.k=self.q//4-1
        self.h=self.q//2
        self.enc=[sum(F.pair(x,b)<<j for j,b in enumerate(self.B)) for x in range(self.q)]
        self.dec=[self.enc.index(x) for x in range(self.q)]
        self.pows=[]
        for x in range(1,self.q):
            row=[1]
            for _ in range(self.q):
                row.append(F.M[row[-1]][x])
            self.pows.append(row)
        self.constant=[self.eval([b]) for b in self.B]
        self.G=[self.eval([0]*j+[b]) for j in range(1,self.h) for b in self.B]
        assert all(dot(x,y)==0 for x in self.G for y in self.G+self.constant)

    def eval(self,P):
        return sum(self.enc[xor_many(self.F.M[b][x] for b,x in zip(P,row))]<<(self.a*j)
                   for j,row in enumerate(self.pows))

    def decode(self,v,e):
        # Berlekamp-Welch with a monic degree-e locator, then exact division.
        syms=[self.dec[(v>>(i*self.a))&(self.q-1)] for i in range(self.q-1)]
        data=[]
        for y,row in zip(syms,self.pows):
            data.append(row[:self.h+e]+[self.F.M[y][x] for x in row[:e+1]])
        a=self.F.solve(data,self.h+2*e)
        if a is None:
            return None
        Q,E=a[:self.h+e],a[self.h+e:]+[1]
        P=[0]*self.h
        for k in range(self.h-1,-1,-1):
            P[k]=c=Q[k+e]
            for j,w in enumerate(E):
                Q[k+j]^=self.F.M[c][w]
        return None if any(Q) else P

    def center(self,x,t):
        if self.k<1:
            return None
        P=self.decode(x|t,self.k-1)
        if P is None or P[0]:
            return None
        word=self.eval(P)
        if not (word&t):
            return None
        c=word^t
        return c if (c^x).bit_count()<self.k else None


def xor_many(v):
    z=0
    for x in v:
        z^=x
    return z


def walks(u,v):
    path=[u]
    for e in bits(u^v):
        u^=e
        path.append(u)
    return path


def reroute(A,t,path):
    C=[A.center(x,t) for x in path]
    assert C[0] is C[-1] is None
    ans=[path[0]]
    runs=0
    i=1
    while i<len(path):
        if C[i] is None:
            ans.append(path[i]); i+=1
            continue
        c=C[i]
        l=ans[-1]
        while i<len(path) and C[i] is not None:
            assert C[i]==c
            i+=1
        r=path[i]
        assert (l^c).bit_count()==(r^c).bit_count()==A.k
        remove=list(bits((l^r)&(l^c)))
        add=list(bits((l^r)&(r^c)))
        assert len(remove)==len(add)
        for p,q in zip(remove,add):
            l^=q; ans.append(l)
            l^=p; ans.append(l)
        assert l==r
        runs+=1
        i+=1
    return ans,runs


def signed_S(A,words):
    eq=[[int(bool(c&(1<<i))) for i in range(A.n)]+[(c.bit_count()//2)&1] for c in A.G]
    v=Field(3).solve(eq,A.n)
    assert v is not None
    neg=sum(x<<i for i,x in enumerate(v))
    def phase(c):
        return (c.bit_count()-2*(c&neg).bit_count())%4
    inv=1 if phase(A.constant[0])==1 else -1
    ex=[(inv*phase(r))%4 for r in A.constant]
    assert ex[0]==1 and all(x in (1,3) for x in ex)
    for u in range(A.q):
        rep=xor_many(A.constant[e.bit_length()-1] for e in bits(u))
        want=sum(ex[e.bit_length()-1] for e in bits(u))%4
        assert all(inv*phase(rep^c)%4==want for c in words)
    # Signed-control decomposition, and spectator factor in the T correction.
    for sign,b,z in product((-1,1),range(2),range(2)):
        assert (sign*(b+z-(b^z))-sign*2*b*z)%8==0
    for x,z in product(range(A.q),repeat=2):
        b=x&1
        corrections=[]
        for u in range(A.q):
            phase_in=((u^x)&1)+4*dot(u,z)
            phase_out=phase_in+4*dot(u,z)+b*2*sum(ex[e.bit_length()-1] for e in bits(u))
            spectator=b*2*sum(ex[e.bit_length()-1] for e in bits(u&~1))
            corrections.append((phase_out-spectator-(u&1))%8)
        assert len(set(corrections))==1
    return len(words)*A.q,A.q*A.q


def main():
    A=Code(11)
    C=powerset_span(A.G)
    D=C+[w^r for r in powerset_span(A.constant)[1:] for w in C]
    assert len(C)==512 and len(D)==4096
    phases,branches=signed_S(A,C)
    assert all(x.bit_count()>=A.h for x in D if x)
    rng=Random(500749)
    route_tests=checked=blocks=recovered=0
    for A in (A,Code(19),Code(37)):
        # Choose a normalizer representative and a center deliberately
        # encountered by the proposed path, to exercise a genuine detour.
        r=A.constant[0]
        t=r&-r
        c=next(v for v in A.G if v&t)^t
        for mid in (None,c):
            p=walks(0,r^t) if mid is None else walks(0,mid)+walks(mid,r^t)[1:]
            p,changes=reroute(A,t,p)
            if mid is not None:
                assert changes>0
            assert p[0]==0 and p[-1]==(r^t)
            assert all((u^v).bit_count()==1 for u,v in zip(p,p[1:]))
            assert all(not s&t and A.center(s,t) is None for s in p)
            assert (p[-1]^t)==r
            if A.q==8:
                for s in p:
                    assert all((x^(t if dot(x,s) else 0)).bit_count()>A.k for x in D if x)
                    assert all((x^(s if x&t else 0)).bit_count()>A.k for x in C if x)
                    # Independently compare the BW detector with all centers
                    # for nearby perturbed words, including the center itself.
                    for e in [0]+list(bits(r^t))[:2]:
                        x=s^e
                        want=next((v^t for v in C if v&t and (v^t^x).bit_count()<A.k),None)
                        assert A.center(x,t)==want
            route_tests+=1; checked+=len(p); blocks+=changes
        for _ in range(12):
            P=[rng.randrange(A.q) for _ in range(A.h)]
            v=A.eval(P)
            for i in rng.sample(range(A.n),A.k-1):
                v^=1<<i
            assert A.decode(v,A.k-1)==P
            recovered+=1
    print("signed-S codewords=%d, logical branch identities=%d" %(phases,branches))
    print("record paths=%d, exact checkpoints=%d, detours=%d, decoded tests=%d"
          %(route_tests,checked,blocks,recovered))
    print("PASS")


if __name__=="__main__":
    main()
