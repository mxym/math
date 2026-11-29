#!/usr/bin/env python3
"""Exact rational projective partition expansions and candidate-factor checks."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations,product
from random import Random
from math import prod


@lru_cache(None)
def partitions(vs):
    if not vs:
        return ((),)
    a=vs[0]; out=[]
    for p in partitions(vs[1:]):
        out.append(((a,),)+p)
        for j,b in enumerate(p):
            out.append(p[:j]+((a,)+b,)+p[j+1:])
    return tuple(out)


def falling(c,k):
    return prod(c-j for j in range(k))


class Graph:
    def __init__(self,n,ed,q,r):
        self.n,self.ed,self.q,self.r=n,ed,q,r
        self.m=len(ed);self.all=(1<<self.m)-1
        self.sh0=(0,)*self.m
        self.cycles=[]
        for X in range(1,self.all+1):
            ds=[0]*n
            for u,v in self.edges(X):
                ds[u]+=1;ds[v]+=1
            if all(d in (0,2) for d in ds) and self.rank(X)==X.bit_count()-1:
                self.cycles.append(X)
        self.df=frozenset(X for X in range(1,self.all+1)
                          if self.closure(X)==X and len(self.blocks(X))==1)
        self.cs=(q**r-1)//(q-1)
        self.af=self.angular()
        assert frozenset().union(*(b for a,b in self.af))==self.df

    def edges(self,X):
        return [p for j,p in enumerate(self.ed) if X>>j&1]

    @lru_cache(None)
    def components(self,X):
        reps=list(range(self.n))
        for u,v in self.edges(X):
            a,b=reps[u],reps[v]
            reps=[a if t==b else t for t in reps]
        return reps

    def rank(self,X):
        return self.n-len(set(self.components(X)))

    def closure(self,X):
        c=self.components(X)
        return sum(1<<j for j,(u,v) in enumerate(self.ed) if c[u]==c[v])

    @lru_cache(None)
    def blocks(self,X):
        parts=[1<<j for j in range(self.m) if X>>j&1]
        for Y in self.cycles:
            if Y&X!=Y:
                continue
            merged=0;left=[]
            for V in parts:
                if V&Y:
                    merged |= V
                else:
                    left.append(V)
            parts=left+[merged]
        return tuple(parts)

    def parts_mask(self,X,p):
        gs={u:i for i,b in enumerate(p) for u in b}
        return sum(1<<i for i,(u,v) in enumerate(self.ed)
                   if (X>>i)&1 and gs[u]==gs[v])

    def shadd(self,a,b):
        return tuple(x+y for x,y in zip(a,b))

    def sh(self,X):
        return tuple((X>>i)&1 for i in range(self.m))

    @lru_cache(None)
    def centered(self,X):
        if not X:
            return {(self.sh0,frozenset()):F(1)}
        ps=self.blocks(X)
        if len(ps)>1:
            terms=self.centered(0)
            for b in ps:
                ans=defaultdict(F)
                for (u,S),a in terms.items():
                    for (v,T),c in self.centered(b).items():
                        ans[(self.shadd(u,v),S|T)]+=a*c
                terms=dict(ans)
            return terms
        vs=tuple(sorted({z for e in self.edges(X) for z in e}))
        qd=self.q**(self.r-1)
        out=defaultdict(F)
        for p in partitions(vs):
            if len(p)==1:
                continue
            w=F(falling(qd,len(p)),qd**len(vs))
            if not w:
                continue
            Z=self.parts_mask(X,p); z=self.sh(Z)
            for (y,S),c in self.centered(Z).items():
                out[(self.shadd(y,z),S|{X})]+=c*w
        return dict(out)

    def angular(self):
        terms=defaultdict(F)
        for p in partitions(tuple(range(self.n))):
            X=self.parts_mask(self.all,p);x=self.sh(X)
            w=F(falling(self.cs,len(p)),self.cs**self.n)
            if not w:
                continue
            for (z,S),c in self.centered(X).items():
                terms[(self.shadd(z,x),S)]+=w*c
        return dict(terms)

    def zp(self,X,z):
        return prod(z[i] for i in range(self.m) if (X>>i)&1)

    def angular_den(self,z):
        return {X:1-self.zp(X,z)/self.q**((self.r-1)*self.rank(X)) for X in self.df}

    def angular_num(self,z,dm):
        pows=[{j:x**j for j in range(self.n+2)} for x in z]
        return sum(c*prod(pows[i][a] for i,a in enumerate(k))
                   *prod(dm[X] for X in self.df-D)
                   for (k,D),c in self.af.items())

    def stars(self):
        return [sum(1<<j for j,e in enumerate(self.ed) if v in e) for v in range(self.n)]

    def cond_new_star(self,v,X):
        if X.bit_count()==1:
            return True
        if self.r!=2 or X.bit_count()!=2:
            return False
        v1,v2=[b if a==v else a for a,b in self.edges(X)]
        return tuple(sorted((v1,v2))) in self.ed

    def compatible(self,items):
        for X,Y in combinations(items,2):
            if X&Y not in (0,X,Y):
                return False
        groups=defaultdict(list)
        for X in items:
            superX=min((Y for Y in items if X!=Y and X&Y==X),key=int.bit_count,default=0)
            groups[superX].append(X)
        for subs in groups.values():
            U=0
            for B in subs:
                U|=B
            if self.closure(U)!=U or self.rank(U)!=sum(self.rank(B) for B in subs):
                return False
        return True


def graph_tests():
    rng=Random(120808)
    panels=dir_checks=star_zeros=star_nonzeros=borders=0
    for n in range(2,5):
        ee=list(combinations(range(n),2))
        for s in range(1,1<<len(ee)):
            ed=tuple(e for i,e in enumerate(ee) if s>>i&1)
            for r,q in ((2,2),(2,3),(3,2),(3,4)):
                gr=Graph(n,ed,q,r)
                def generic(X,h):
                    for _ in range(9):
                        z=[F(rng.randrange(2,47),rng.randrange(3,41)) for _ in ed]
                        j=(X&-X).bit_length()-1
                        z[j]*=F(q**h)/gr.zp(X,z)
                        yield z,gr.angular_den(z)
                if gr.m<=5:
                    for X in gr.df:
                        hit=False
                        for z,dm in generic(X,(r-1)*gr.rank(X)):
                            if all(dm[Y] for Y in gr.df-{X}) and gr.angular_num(z,dm):
                                hit=True;break
                        assert hit,(n,ed,q,r,X)
                        dir_checks+=1
                for v,X in enumerate(gr.stars()):
                    if not X:
                        continue
                    cancel=gr.cond_new_star(v,X)
                    usable=hit=0
                    for z,dm in generic(X,r):
                        if all(dm.values()):
                            usable+=1
                            y=gr.angular_num(z,dm)
                            if cancel:
                                assert y==0,(n,ed,q,r,v,z,y)
                                star_zeros+=1
                            elif y:
                                hit+=1;break
                    assert usable and (cancel or hit),(n,ed,q,r,v)
                    star_nonzeros+=int(not cancel)
                if r==2 and q==2:
                    zs=[(1,)*gr.m]
                    for _ in range(26):
                        zs.append(tuple(rng.choice([-2,-1,0,1,2]) for _ in ed))
                    for ex in zs:
                        z=[F(q)**x for x in ex]
                        dm=gr.angular_den(z)
                        if any(x<0 for x in dm.values()) or any(X and gr.zp(X,z)>q**r for X in gr.stars()):
                            continue
                        tight={X for X in dm if dm[X]==0}
                        order=max(len(D&tight) for sh,D in gr.af)
                        compatible=max(len(m) for i in range(len(tight)+1)
                                       for m in combinations(tight,i) if gr.compatible(m))
                        assert order==compatible
                        borders+=1
                panels+=1
    return panels,dir_checks,star_zeros,star_nonzeros,borders


def controls():
    simple=0
    for q in (2,3,4,5,8,9,11):
        eds=[((0,1),),((0,1),(1,2)),((0,1),(1,2),(0,2))]
        for ed in eds:
            g=Graph(max(max(v) for v in ed)+1,ed,q,2)
            for z in product((F(0),F(2,3),F(1),F(3,2)),repeat=g.m):
                dm=g.angular_den(z)
                I=g.angular_num(z,dm)/prod(dm.values())
                I*=prod(F(q*q-1,q*q)/(1-g.zp(X,z)/q**2) for X in g.stars() if X)
                model=F(q-1,q)**g.m*F(q*q-1,q*q)/prod(1-a/q for a in z)
                if g.m==1:
                    model/=1-z[0]/q**2
                else:
                    model/=1-prod(z)/q**2
                assert I==model,(q,ed,z,I,model)
                simple+=1
    return simple


if __name__ == "__main__":
    print("Graph panels / detected angular factors / exact star zeros / surviving stars / positive points:",
          *graph_tests())
    print("Closed one-edge, path, and triangle rational evaluations:",controls())
