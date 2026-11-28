#!/usr/bin/env python3
"""Replay on small explicit finite fields; no cryptographic inputs."""
from collections import defaultdict
from functools import cache
from itertools import product
from math import comb, prod
from random import Random

class Field:
    def __init__(self,p,mod):
        self.p,self.mod=p,tuple(mod)
        self.d=len(mod)-1
        self.q=p**self.d
        self.digits=[tuple((x//p**i)%p for i in range(self.d)) for x in range(self.q)]

    def pack(self,x):
        return sum(int(x[i])%self.p * self.p**i for i in range(self.d))

    @cache
    def add(self,a,b):
        return self.pack([x+y for x,y in zip(self.digits[a],self.digits[b])])

    @cache
    def neg(self,a):
        return self.pack([-x for x in self.digits[a]])

    @cache
    def mul(self,a,b):
        s=[0]*(2*self.d-1)
        for i,x in enumerate(self.digits[a]):
            for j,y in enumerate(self.digits[b]):
                s[i+j]+=x*y
        for u in range(len(s)-1,self.d-1,-1):
            for i,c in enumerate(self.mod[:-1]):
                s[u-self.d+i]-=s[u]*c
        return self.pack(s)

    @cache
    def power(self,a,b):
        ans=1
        while b:
            if b&1:
                ans=self.mul(ans,a)
            a=self.mul(a,a)
            b//=2
        return ans

    def total(self,xs):
        out=0
        for x in xs:
            out=self.add(out,x)
        return out


def hasse(F,a,seq,r):
    return tuple(
        F.total(F.mul(F.mul(comb(i,j)%F.p,F.power(a,i-j)),seq[i])
                for i in range(j,len(seq))) for j in range(r)
    )

def expand(F,a,M,seq):
    p=F.p
    return tuple(F.total(F.mul(F.mul(comb(b,l)%p,F.power(a,(b-l)*M)),seq[b])
                         for b in range(l,p)) for l in range(p))

def rec(fields,centers,tables,r,targets,p):
    L=len(tables)
    if not fields:
        return prod(sum(t.values()) for t in tables)
    if L==1:
        return sum(v for x,v in tables[0].items()
                   if all(r[j]==0 or x[j]==targets[j][0] for j in range(len(r))))
    M=L//p
    assert M*p==L
    ks,bs=zip(*(divmod(x,M) for x in r))
    active=[j for j,b in enumerate(bs) if b]
    y=[[] for _ in r]
    new=[]
    for i in range(M):
        z=[expand(F,a,M,[target[i+b*M] for b in range(p)])
           for F,a,target in zip(fields,centers,targets)]
        for j in active:
            y[j].append(z[j][ks[j]])
        t=defaultdict(int)
        for terms in product(*(tables[i+b*M].items() for b in range(p))):
            xs,ws=zip(*terms)
            ux=[expand(F,a,M,[x[j] for x in xs])
                for j,(F,a) in enumerate(zip(fields,centers))]
            if all(ux[j][:ks[j]]==z[j][:ks[j]] for j in range(len(r))):
                t[tuple(ux[j][ks[j]] for j in active)] += prod(ws)
        new.append(dict(t))
    return rec([fields[j] for j in active],[centers[j] for j in active],
               new,[bs[j] for j in active],[y[j] for j in active],p)

def scalar_tables(Fs,centers,L,scalar_w):
    p=Fs[0].p
    U=[F.power(a,L) for F,a in zip(Fs,centers)]
    out=[]
    for ws in scalar_w:
        t=defaultdict(int)
        for vals in product(range(p),repeat=len(ws)):
            c=tuple(F.total(F.mul(x,F.power(u,j)) for j,x in enumerate(vals))
                    for F,u in zip(Fs,U))
            t[c]+=prod(ws[i][x] for i,x in enumerate(vals))
        # Assemble the same table instead by projecting one scalar at a time.
        forward={(0,)*len(Fs):1}
        for i,a in enumerate(ws):
            nxt=defaultdict(int)
            for x,v in forward.items():
                for y,w in enumerate(a):
                    nxt[tuple(F.add(b,F.mul(y,F.power(u,i))) for F,b,u in zip(Fs,x,U))]+=v*w
            forward=nxt
        assert forward==t
        out.append({x:w for x,w in t.items() if w})
    return out

def direct(Fs,centers,tables,r):
    d=defaultdict(int)
    for terms in product(*(t.items() for t in tables)):
        vs,ws=zip(*terms)
        label=tuple(hasse(F,a,[v[j] for v in vs],r[j])
                    for j,(F,a) in enumerate(zip(Fs,centers)))
        d[label]+=prod(ws)
    return d

def compare(Fs,centers,tables,cutoffs,rng):
    L=len(tables)
    p=Fs[0].p
    c=0
    full=direct(Fs,centers,tables,(L,)*len(Fs))
    for r in cutoffs:
        d=defaultdict(int)
        for label,w in full.items():
            d[tuple(a[:rj] for a,rj in zip(label,r))]+=w
        axes=[tuple(range(F.q)) for F in Fs]
        targets=[tuple((0,)*L for _ in Fs)]
        targets.extend(tuple(tuple(rng.choice(axis) for _ in range(L)) for axis in axes) for _ in range(6))
        for target in targets:
            a=tuple(hasse(F,center,t,rj) for F,center,t,rj in zip(Fs,centers,target,r))
            assert rec(Fs,centers,tables,r,target,p)==d[a]
            c+=1
    return c

def polytrim(f):
    while len(f)>1 and f[-1]==0:
        f.pop()
    return f

def pmul(F,a,b):
    o=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            o[i+j]=F.add(o[i+j],F.mul(x,y))
    return polytrim(o)

def pdiv(F,a,b):
    a=list(a)
    q=[0]*max(1,len(a)-len(b)+1)
    iv=F.power(b[-1],F.q-2)
    while a!=[0] and len(a)>=len(b):
        i=len(a)-len(b)
        q[i]=F.mul(a[-1],iv)
        for j,v in enumerate(b):
            a[i+j]=F.add(a[i+j],F.neg(F.mul(q[i],v)))
        polytrim(a)
    return polytrim(q),a

def pgcd(F,a,b):
    while b!=[0]:
        a,b=b,pdiv(F,a,b)[1]
    return [F.mul(v,F.power(a[-1],F.q-2)) for v in a]

def mul_all(F,things):
    x=[1]
    for y in things:
        x=pmul(F,x,y)
    return x

def check_grouping(F,roots,P):
    lig=[[F.neg(r),1] for r in roots]
    tw=mul_all(F,lig)
    h=[F.power(c,P) for c in tw]
    large=[0]*((len(h)-1)*P+1)
    large[::P]=h
    assert mul_all(F,[tw]*P)==large
    c=0
    for rs in product(range(P+1),repeat=len(roots)):
        residual=mul_all(F,[f for r,f in zip(rs,lig) for _ in range(r)])
        seq=[tw]
        for t in range(1,P+1):
            gt=pgcd(F,residual,tw)
            residual,rem=pdiv(F,residual,gt)
            assert rem==[0]
            assert gt==mul_all(F,[f for r,f in zip(rs,lig) if r>=t])
            seq.append(gt)
        assert residual==[1]
        seq.append([1])
        for t in range(P+1):
            group,rem=pdiv(F,seq[t],seq[t+1])
            assert rem==[0]
            assert [F.power(v,P) for v in group]==mul_all(F,[[F.power(f[0],P),1]
                       for r,f in zip(rs,lig) if r==t])
        c+=1
    return c

def squarefree_radical(F,g):
    if len(g)==1:
        return [1]
    dg=polytrim([F.mul(j%F.p,g[j]) for j in range(1,len(g))])
    if dg==[0]:
        assert all(g[j]==0 for j in range(len(g)) if j%F.p)
        return squarefree_radical(F,[F.power(x,F.q//F.p) for x in g[::F.p]])
    b=pgcd(F,g,dg)
    t,rm=pdiv(F,g,b)
    assert rm==[0]
    br=squarefree_radical(F,b)
    ans,rm=pdiv(F,pmul(F,t,br),pgcd(F,t,br))
    assert rm==[0]
    return ans

def check_arbitrary_modulus(F,roots,rng):
    count=0
    for powers in product(range(1,F.p+2),repeat=len(roots)):
        gs=[[F.neg(a),1] for a in roots]
        g=mul_all(F,[u for u,r in zip(gs,powers) for _ in range(r)])
        assert squarefree_radical(F,g)==mul_all(F,gs)
        for n in sorted({len(g)-1,max(1,len(g)-2)}):
            if F.q**n>6000:
                continue
            P=1
            while P<max(n,len(g)-1):
                P*=F.p
            ts=[{(x,)*len(roots):rng.randrange(1,5) for x in range(F.q)} for i in range(n)]
            ds=defaultdict(int)
            for terms in product(*(w.items() for w in ts)):
                vs,ws=zip(*terms)
                rem=tuple(pdiv(F,polytrim([v[0] for v in vs]),g)[1])
                ds[rem]+=prod(ws)
            ts.extend([{(0,)*len(roots):1}]*(P-n))
            for _ in range(5):
                t=[rng.randrange(F.q) for _ in range(n)]
                rem=tuple(pdiv(F,polytrim(t.copy()),g)[1])
                assert rec([F]*len(roots),roots,ts,powers,[t+[0]*(P-n)]*len(roots),F.p)==ds[rem]
                count+=1
    return count

def check():
    rng=Random(713)
    F2,F3,F5,F4=(Field(2,[0,1]),Field(3,[0,1]),Field(5,[0,1]),Field(2,[1,1,1]))
    c=0
    for F,a,L in ((F2,0,8),(F2,1,8),(F3,2,9),(F5,3,5),(F4,2,4)):
        tables=[{(x,):1+rng.randrange(7) for x in range(F.q)} for _ in range(L)]
        c+=compare([F],[a],tables,[(r,) for r in range(L+1)],rng)
    for Fs,centers,L in (([F2,F2],[0,1],4),([F2,F4],[1,2],4),
                          ([F3,F3],[0,2],3),([F4,F4],[1,2],2)):
        dim=sum(F.d for F in Fs)
        ws=[[[rng.randrange(8) for _ in range(Fs[0].p)] for j in range(dim)] for _ in range(L)]
        tt=scalar_tables(Fs,centers,L,ws)
        c+=compare(Fs,centers,tt,product(range(L+1),repeat=len(Fs)),rng)
        tt=[{tuple(x):rng.randrange(9) for x in product(*(range(f.q) for f in Fs))}
            for _ in range(L)]
        c+=compare(Fs,centers,tt,product(range(L+1),repeat=len(Fs)),rng)
    g=check_grouping(F3,[0,1,2],3)+check_grouping(F4,[0,1,2],4)
    t=scalar_tables([F2,F2],[0,1],2,[[[3,1],[3,1]]]*2)
    r=(1,2); target=((0,0),(0,0))
    n=rec([F2,F2],[0,1],t,r,target,2)
    assert n==90
    x=rec([F2,F2],[0,1],t,(1,0),target,2)
    y=rec([F2,F2],[0,1],t,(0,2),target,2)
    assert x*y!=n*256 and x*y==75*256
    print("PASS weighted joint labels, via direct Hasse sums =",c)
    print("PASS multiplicity grouping, distinct CRT dependence =",g,(n,x*y//256))
    h=sum(check_arbitrary_modulus(F,roots,rng) for F,roots in ((F2,[0,1]),(F3,[1,2]),(F4,[1,2])))
    print("PASS zero-padding for arbitrary polynomial remainder =",h)

if __name__=="__main__":
    check()
