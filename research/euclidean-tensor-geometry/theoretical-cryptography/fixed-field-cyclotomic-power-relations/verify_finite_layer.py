#!/usr/bin/env python3
"""Exact compact-action/restriction checks for two small genuine number fields."""
from collections import deque
from itertools import product
from math import gcd, lcm


class Lift:
    def __init__(self, w, tags, identity, tagmul, free, sections, fixes):
        self.w, self.mod, self.tags, self.rank = w, w*w, tags, len(free[identity])
        self.tagmul, self.free, self.sections, self.fixes = tagmul, free, sections, fixes
        self.identity = (identity, (1,)+(0,)*self.rank)
        self.base = [(s, sections[s]) for s in tags]
        self.kernel = [self.translate(tuple(int(i == j) for j in range(self.rank+1)))
                       for i in range(self.rank+1)]

    def translate(self, digits):
        return (self.identity[0], (1+self.w*digits[0],) + tuple(self.w*x for x in digits[1:]))

    def mul(self, x, y):
        s, r = x
        t, c = y
        a = (r[0]*c[0],) + tuple(r[0]*c[j+1] +
              sum(r[i+1]*self.free[t][i][j] for i in range(self.rank)) for j in range(self.rank))
        return self.tagmul(s,t), tuple(v % self.mod for v in a)

    def inv(self, x):
        s, r = x
        t = next(t for t in self.tags if self.tagmul(s,t) == self.identity[0])
        a = pow(r[0], -1, self.mod)
        z = (a,) + tuple(-a*sum(r[i+1]*self.free[t][i][j]
                              for i in range(self.rank)) for j in range(self.rank))
        return t, tuple(v % self.mod for v in z)

    def comm(self, x, y):
        return self.mul(self.mul(self.mul(x,y),self.inv(x)),self.inv(y))

    def conj(self, x, y):
        return self.mul(self.mul(x,y),self.inv(x))

    def closure(self, entries):
        entries = sorted(set(entries)-{self.identity})
        seen, queue = {self.identity}, deque([self.identity])
        while queue:
            x = queue.popleft()
            for y in entries:
                h = self.mul(x,y)
                if h not in seen:
                    seen.add(h)
                    queue.append(h)
        return seen

    def compact(self):
        generators = set(self.base + self.kernel)
        generators |= {self.inv(g) for g in generators}
        u = {self.comm(g,h) for g in generators for h in generators}
        v = {self.conj(lift,g) for lift in self.base for g in u}
        vv = v | {self.comm(b,g) for b in self.kernel for g in v}
        vv |= {self.inv(a) for a in vv}
        reps = {self.identity[0]:self.identity}
        queue = deque([self.identity[0]])
        while queue:
            p = queue.popleft()
            for z in sorted(vv):
                q = self.tagmul(p,z[0])
                if q not in reps:
                    reps[q] = self.mul(reps[p],z)
                    queue.append(q)
        kern = {self.mul(self.mul(r,z),self.inv(reps[self.tagmul(p,z[0])]))
                for p,r in reps.items() for z in vv}
        return kern | {r for p,r in reps.items() if self.fixes(p)}

    def verify(self):
        elements = {self.mul(self.translate(t),a)
                    for t in product(range(self.w),repeat=self.rank+1) for a in self.base}
        assert len(elements)==self.w**(self.rank+1)*len(self.tags)
        for g in elements:
            assert self.mul(self.inv(g),g) == self.mul(g,self.inv(g)) == self.identity
        all_comm = self.closure(self.comm(g,h) for g in elements for h in elements)
        derived_intersection = {g for g in all_comm if self.fixes(g[0])}
        compact = self.compact()
        assert self.closure(compact) == derived_intersection
        assert all(g[1][0] == 1 for g in derived_intersection)   # fixes rho_0
        return len(elements), len(all_comm), len(derived_intersection), tuple(sorted(compact))


quad = Lift(2, (0,1), 0, lambda s,t:s^t,
            {0:((1,0),(0,1)),1:((1,0),(0,-1))},
            {0:(1,0,0),1:(1,1,1)}, lambda t:t==0)
cubic = Lift(6, tuple(product((1,2),range(3))), (1,0),
             lambda s,t:(s[0]*t[0]%3,(s[1]+s[0]*t[1])%3),
             {q:((1,),) for q in product((1,2),range(3))},
             {q:(1 if q[0]==1 else 5, 2*q[1]) for q in product((1,2),range(3))},
             lambda t:t[1]==0)

def cos_sign(b):
    # The sign of 2*cos(b*pi/8), with b odd.
    k=min(b%16,(-b)%16)
    return int(k>4)


def sqrt2_sign(b):
    return int(b%8 in (3,5))


def abelian_classes(obj,conductor):
    elements={obj.mul(obj.translate(x),g) for x in product(range(obj.w),repeat=obj.rank+1)
              for g in obj.base}
    if obj is quad:
        key=lambda g:(g[0],g[1][0],(g[1][1]+g[1][2])%4)
        wanted=lambda b:(sqrt2_sign(b),b%4,2*cos_sign(b))
    else:
        key=lambda g:(g[1][0],g[1][1]%4)
        wanted=lambda b:(b%36,2*sqrt2_sign(b))
    by_key={}
    for g in elements:
        by_key.setdefault(key(g),[]).append(g)
    actual={b:set(by_key[wanted(b)]) for b in range(conductor) if gcd(b,conductor)==1}
    assert len(set().union(*actual.values()))==len(elements)
    assert sum(map(len,actual.values()))==len(elements)
    assert actual[1]==obj.closure(obj.comm(x,y) for x in elements for y in elements)
    return actual


def vp(n,p):
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v


def embed_unit(x,power,N):
    q=N//power
    return 1+q*((x-1)*pow(q,-1,power)%power) if power>1 else 1


def one_panel(obj,conductor,classes,p_exps,M,m):
    w=obj.w
    N=lcm(conductor,M,m*w)
    us=[1+M*k for k in range(N//M) if gcd(1+M*k,N)==1]
    lift_restr={(g,((b-1)//m)%w) for b in us for g in classes[b%conductor] if obj.fixes(g[0])}
    seeds={(g,0) for g in classes[1]}
    for p,c in p_exps:
        f,a,h=vp(M,p),vp(m,p),vp(w,p)
        E=max(c,a+h)
        pE,gap=p**E,p**min(f,E)
        residues=(1+gap*k for k in range(pE//gap)) if gap>1 else range(pE)
        for k in residues:
            if gcd(k,pE)!=1:
                continue
            tag=embed_unit(k%(p**c),p**c,conductor)%conductor
            t=0
            if h:
                t_p=((k-1)//(p**a))*pow(m//(p**a),-1,p**h)%(p**h)
                t=embed_unit(t_p+1,p**h,w)-1
            g=min(classes[tag])
            seeds.add((g,t%w))
    e=(obj.identity,0)
    def mul(a,b):
        return (obj.mul(a[0],b[0]),(a[1]+b[1]+m*a[1]*b[1])%w)
    def inv(a):
        t=a[1]
        return (obj.inv(a[0]),(-t*pow((1+m*t)%w,-1,w))%w)
    seeds|={inv(a) for a in seeds}
    reps={obj.identity[0]:e}
    queue=deque(reps)
    while queue:
        s=queue.popleft()
        for g,t in sorted(seeds):
            q=obj.tagmul(s,g[0])
            if q not in reps:
                reps[q]=mul(reps[s],(g,t))
                queue.append(q)
    subgens={mul(mul(r,a),inv(reps[obj.tagmul(p,a[0][0])]))
             for p,r in reps.items() for a in seeds}
    subgens|={r for p,r in reps.items() if obj.fixes(p)}
    seen,queue={e},deque([e])
    while queue:
        s=queue.popleft()
        for a in subgens:
            t=mul(s,a)
            if t not in seen:
                seen.add(t)
                queue.append(t)
    assert seen==lift_restr
    # Fixed-group test, independently compared with the actual cyclotomic root form.
    basis=(range(-2,3) if m<10 else (-m,-m//2,0,m//2,m))
    count=0
    for x in product(basis,repeat=obj.rank):
        for z in (-1,0,1):
            if all(w*a % m == 0 for a in x):
                d=tuple(w*a//m for a in x)
                torsion=w//2*z
                test=all((sum(row[i+1]*d[i] for i in range(obj.rank))
                          +w*k*torsion)%(w*w)==0 for (tag,row),k in subgens)
                if obj is quad:
                    direct=d[0]%2==d[1]%2 and all(
                        (z*((b-1)//m)+d[0]*cos_sign(b))%2==0 for b in us if sqrt2_sign(b)==0)
                else:
                    direct=d[0]%3==0 and all(
                        (z*((b-1)//m)+(d[0]//3)*sqrt2_sign(b))%2==0 for b in us)
                assert test==direct
            count+=1
    return count


panels=queries=0
for obj,conductor,pexps in ((quad,16,((2,4),)),(cubic,72,((2,3),(3,2)))):
    classes=abelian_classes(obj,conductor)
    for M in range(1,91):
        for m in range(1,M+1):
            if M%m==0:
                queries+=one_panel(obj,conductor,classes,pexps,M,m)
                panels+=1
    for M,m in ((2**114+1,1),(2**198*3**199,2**198*3**150),(2**922,2**922),
                (2**611*3**403,2**611*3**403)):
        queries+=one_panel(obj,conductor,classes,pexps,M,m)
        panels+=1

# Actual mixed free/torsion carrier for m=M=8: t*zeta_16 is fixed, neither factor is.
us=(1,9)
assert all((cos_sign(b)+(b-1)//8)%2==0 for b in us)
assert cos_sign(9)==1 and (9-1)//8==1
print(f"finite-layer compact/full group panels: {panels}; exact cyclotomic root queries: {queries}; cancellation: 1")
