#!/usr/bin/env python3
"""Recover exact echo amplitudes after quotienting future rows by translations."""
from fractions import Fraction
from itertools import combinations
from random import Random
from verify_factor_echo_quadratic_aggregation import exact_circuit
from verify_factor_physical_prefix_groups import Future, circuit_run
from verify_factor_signed_multi_orbit import ev, indices, pow2

if not __debug__:
    raise RuntimeError("Run without -O.")

def shift(f,u):
    out=set()
    for m in f:
        a,b=m&~u,m&u
        while True:
            out.symmetric_difference_update([a|b])
            if not b:
                break
            b=(b-1)&(m&u)
    return out

def packed(cols,inputs):
    image={}
    ker=[]
    for a,b in zip(cols,inputs):
        while a:
            j=a.bit_length()-1
            if j in image:
                u,v=image[j]
                a^=u
                b^=v
            else:
                image[j]=a,b
                break
        else:
            ker.append(b)
    return image,ker

def quotient(z,space):
    b=0
    for i,(u,v) in sorted(space.items(),reverse=True):
        if (z>>i)&1:
            z^=u
            b^=v
    return z,b

class Canon:
    def __init__(self,n,top):
        self.n=n
        self.top=top
        self.qpos={x|y:1<<i for i,(x,y) in enumerate(combinations([1<<j for j in range(n)],2))}
        rows=[0]*n
        for term in top:
            for i in indices(term):
                rows[i]^=self.qpos[term^(1<<i)]
        self.Q,self.K=packed(rows,[1<<i for i in range(n)])
        self.lin_cache={}
        self.null_cache={}
    def packq(self,f):
        return sum(self.qpos[m] for m in f if m.bit_count()==2)
    def can(self,f):
        q,u=quotient(self.packq(f),self.Q)
        f=shift(f,u)
        assert self.packq(f)==q
        if q not in self.lin_cache:
            base={v for v in f if v.bit_count()>=2}
            cols=[]
            for u0 in self.K:
                p=shift(base,u0)^base
                assert all(v.bit_count()<=1 for v in p)
                cols.append(sum(v for v in p if v))
            self.lin_cache[q]=packed(cols,self.K)
        L,K0=self.lin_cache[q]
        w,v=quotient(sum(x for x in f if x.bit_count()==1),L)
        f=shift(f,v)
        assert w==sum(x for x in f if x.bit_count()==1)
        key=(q,w)
        if key not in self.null_cache:
            self.null_cache[key]=any(ev(f,v0)^ev(f,0) for v0 in K0)
        if self.null_cache[key]:
            return None
        return key,1-2*(0 in f)

class TranslatedFuture(Future):
    def __init__(self,n,V):
        super().__init__(n,V)
        last={w:i for i,(op,w,*_) in enumerate(V) if op=='H'}
        cur=[0]*n
        k=0
        pure=set()
        def term(v):
            if all(v):
                t=0
                for u in v:
                    t|=u
                pure.symmetric_difference_update([t])
        for i,(op,*w) in enumerate(V):
            if op=='H':
                l=w[0]
                if i==last[l]:
                    y=0
                else:
                    y=1<<k
                    k+=1
                term((cur[l],y))
                cur[l]=y
            else:
                term(tuple(cur[j] for j in w))
        self.pt=pure
        self.canon=Canon(k,{p for p in pure if p.bit_count()==3})
        self.replay={}
        self.shift_count=0
        self.odd_count=0
    def label(self,u):
        if u&~self.used:
            return None
        if u not in self.replay:
            f=self.pt.copy()
            if ev(self.inside,u):
                f.symmetric_difference_update([0])
            for b,p in self.cross:
                if b&u==b:
                    f.symmetric_difference_update([p>>self.n])
            val=self.canon.can(f)
            if val is not None and not any(val[0]):
                val=frozenset(),val[1]
            self.replay[u]=val
            self.odd_count+=val is None
        return self.replay[u]

def run(n,V,cap=None,do_virtual=False,actual_group_sizes=True,cache=None):
    if cache[0].label(0) is None:
        return Fraction(0),Fraction(0),0,0
    return circuit_run(n,V,cap,do_virtual,actual_group_sizes,cache)

def canonical_checks():
    rng=Random(343)
    cmp=0
    null=0
    for n in range(1,7):
        masks=[sum(1<<i for i in z) for j in range(4) for z in combinations(range(n),j)]
        for _ in range(20):
            M={z for z in masks if z.bit_count()==3 and rng.randrange(2)}
            C=Canon(n,M)
            Fs=[M|{z for z in masks if z.bit_count()<3 and rng.randrange(2)} for k in range(6)]
            for f in Fs:
                orbit={frozenset(shift(f,a)) for a in range(1<<n)}
                s=C.can(f)
                neg=frozenset(f^{0})
                assert (s is None)==(neg in orbit)
                null+=s is None
                for g in Fs:
                    t=C.can(g)
                    if s is not None and t is not None:
                        same=s[0]==t[0]
                        direct=frozenset(g) in orbit or frozenset(g^{0}) in orbit
                        assert same==direct
                        if same:
                            assert (s[1]==t[1])==(frozenset(g) in orbit)
                    cmp+=1
    return cmp,null

def random_circuits():
    rng=Random(3432)
    with_drop=0
    for _ in range(45):
        n=rng.randrange(2,6)
        U=[]
        for i in range(rng.randrange(3,13)):
            ar=rng.randrange(1,min(3,n)+1)
            if ar==1:
                U.append((rng.choice(('H','P')),rng.randrange(n)))
            else:
                U.append(('C' if ar==2 else 'T',*rng.sample(range(n),ar)))
        t=rng.randrange(n)
        ex=exact_circuit(n,U,t)
        V=U+[('P',t)]+list(reversed(U))
        caches=[TranslatedFuture(n,V[i:]) for i in range(len(V)+1)]
        val,*_=run(n,V,do_virtual=True,cache=caches)
        assert ex==val
        approx,cert,_,d=run(n,V,1,True,cache=caches)
        assert abs(approx-ex)<=cert
        with_drop+=bool(d)
    # Full interleaving gives a nontrivial clipping case even after the
    # translation quotient; the random shallow ensemble mostly collapses.
    n=4
    U=[('H',i) for i in range(n)]
    for tr in ((0,1,2),(1,2,3),(0,2,3),(0,1,3)):
        U+=[('T',*tr)]+[('H',i) for i in range(n)]
    t=2
    V=U+[('P',t)]+list(reversed(U))
    caches=[TranslatedFuture(n,V[i:]) for i in range(len(V)+1)]
    exact=exact_circuit(n,U,t)
    approx,err,peak,drops=run(n,V,1,True,cache=caches)
    assert abs(approx-exact)<=err and drops>0
    return with_drop+1

def translated_gadgets(r,compare_raw=False):
    n=4*r
    V=[('H',4*j) for j in range(r)]
    for j in range(r):
        b,t,x,y=range(4*j,4*j+4)
        V += [('H',t),('H',x),('H',y),('T',b,x,y),('T',t,x,y)]
        V += [('H',q) for q in (b,t,x,y)]
    orig=[Future(n,V[i:]) for i in range(len(V)+1)] if compare_raw else None
    if orig:
        a,e,old,d=circuit_run(n,V,cache=orig)
        assert a==Fraction(3,4)**r and old>=1<<r
    else:
        old=None
    caches=[TranslatedFuture(n,V[i:]) for i in range(len(V)+1)]
    a,e,peak,d=run(n,V,cache=caches)
    assert a==Fraction(3,4)**r and peak<=16 and not e
    return r,peak,old

def stress():
    M=[[(8,0,5),(1,4,7),(6,2,3)],[(7,8,2),(4,6,5),(1,3,0)],
       [(0,2,4),(3,7,5),(8,1,6)]]
    n=9
    t=6
    U=[('H',i) for i in range(n)]
    for layer in range(6):
        U += [('T',*a) for a in M[layer%3]]
        if layer<5:
            U += [('H',i) for i in range(n)]
    U += [('H',t)]
    V=U+[('P',t)]+list(reversed(U))
    caches=[TranslatedFuture(n,V[i:]) for i in range(len(V)+1)]
    val,b,peak,d=run(n,V,cache=caches)
    assert val==Fraction(3309,8192) and not b
    print("stress exact",val,"peak",peak,"odd invisible states tested",sum(q.odd_count for q in caches))
    for cap in sorted(set([64,128,256,384,480,504,max(1,peak-1)])):
        a,e,_,r=run(n,V,cap,actual_group_sizes=False,cache=caches)
        assert abs(a-val)<=e
        print("CAP",cap,a,float(e),r)

def main():
    a,b=canonical_checks()
    c=random_circuits()
    print("PASS",a,"direct row comparisons,",b,"null phases; 45 exact physical echoes,",c,"with verified clipping")
    print("non-Clifford translated gadgets r/peak/raw",translated_gadgets(6,True),translated_gadgets(14))
    stress()
if __name__=="__main__":
    main()
