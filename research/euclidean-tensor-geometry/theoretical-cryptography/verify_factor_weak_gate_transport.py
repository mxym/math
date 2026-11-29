#!/usr/bin/env python3
"""Rational regressions for exact moving-reference gate expansions."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import prod
import random

if not __debug__:
    raise RuntimeError("Run without -O")

ZERO=(0,0)
ONE=(1,0)
def add(a,b): return a[0]+b[0],a[1]+b[1]
def neg(a): return -a[0],-a[1]
def mul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a): return a[0],-a[1]
def square(a): return a[0]*a[0]+a[1]*a[1]
def unit(t): return ((1-t*t)/(1+t*t),2*t/(1+t*t))

def encoded(es,root):
    adj=defaultdict(list)
    for i,j,e in es:
        adj[i].append((e,j))
        adj[j].append((e,i))
    seen_vertex={root}
    seen_edges=set()
    def dfs(i):
        children=[]
        for e,j in sorted(adj[i]):
            if e in seen_edges:
                continue
            seen_edges.add(e)
            if j in seen_vertex:
                children.append((e,()))
            else:
                seen_vertex.add(j)
                children.append((e,dfs(j)))
        return tuple(children)
    tree=dfs(root)
    return tree, seen_edges

def count_bounds():
    rand=random.Random(18587)
    cases=0
    for n,eN in [(3,6),(4,8),(5,8),(6,10)]:
        for _ in range(11):
            es=[]
            weights=[]
            decl=defaultdict(int)
            for i in range(eN):
                u,v=rand.sample(range(n),2)
                es.append((u,v,i))
                x=Q(rand.randrange(1,8),101)
                weights.append(x)
                decl[u]+=x
                decl[v]+=x
            for root in range(n):
                w=max(decl.values())
                seen=set()
                for k in range(1,eN+1):
                    mass=Q(0)
                    for ids in combinations(range(eN),k):
                        tree,walked=encoded([es[i] for i in ids],root)
                        if walked != set(ids):
                            continue
                        assert tree not in seen
                        seen.add(tree)
                        mass+=prod(weights[i] for i in ids)
                    assert mass<=(4*w)**k
                    cases+=1
    # Plane-port counting coefficients by independent formal series multiplication.
    def pmul(a,b,K):
        out=[0]*(K+1)
        for i,x in enumerate(a):
            for j,y in enumerate(b[:K-i+1]):
                out[i+j]+=x*y
        return out
    for d in range(3,7):
        r=Q((d-2)**(d-2),(d-1)**(d-1))
        cap=Q(d-1,d-2)
        assert cap==1+r*cap**(d-1)
        K=16
        U=[1]+[0]*K
        for _ in range(K+1):
            p=[1]+[0]*K
            for _ in range(d-1):
                p=pmul(p,U,K)
            U=[1]+p[:-1]
        v=[1]+[0]*K
        for _ in range(d):
            v=pmul(v,U,K)
        assert v[1]==d
        assert sum(v[k]*r**k for k in range(K+1))<cap**d
        cases+=1
    return cases

def tile_tests():
    count=0
    for p in [Q(1,7),Q(2,5),Q(-3,11),Q(2,17)]:
        z=unit(p)
        assert square(z)==1
        def g(a,b):
            return (b,a,z if a and b else ONE)
        for a,b in [(0,0),(0,1),(1,0),(1,1)]:
            u,v,phase=g(a,b)
            c,d,phase2=g(u,v)
            assert (c,d)==(a,b)
            assert mul(phase,phase2)==(mul(z,z) if a and b else ONE)
            c,d,phase2=g(1-u,v)
            cphase=mul(phase2,conj(z) if c else ONE)
            assert (c,1-d)==(a,b)
            assert mul(phase,cphase)==ONE
            if b==0:
                assert (u,v,phase)==(0,a,ONE)
            count+=1
    return count

ROT=((Q(3,5),Q(4,5)),(Q(-4,5),Q(3,5)))
def acted(x,inst,z,reverse):
    # Explicit images in the basis, not Liouville tensor formulas.
    typ,*sites=inst
    i=sites[0]
    a=(x>>i)&1
    if typ=="R":
        return [(x^(i_bit<<i), (ROT[a^i_bit][a] if not reverse
                                else ROT[a][a^i_bit],0))
                for i_bit in (0,1)]
    j=sites[1]
    b=(x>>j)&1
    phase=(conj(z) if reverse else z) if a and b and typ in "CG" else ONE
    if typ in "GS" and a!=b:
        x^=(1<<i)|(1<<j)
    return [(x,phase)]

def mutate(F,inst,z):
    out={}
    for (x,y),v in F.items():
        for a,c in acted(x,inst,z,True):
            for b,d in acted(y,inst,z,True):
                key=a,b
                out[key]=add(out.get(key,ZERO),mul(v,mul(c,conj(d))))
    return {key:q for key,q in out.items() if q != ZERO}

def vecprog(circ,z,out):
    F={0:ONE}
    for typ,*qs in circ:
        w={}
        for x,a in F.items():
            for y,b in acted(x,(typ,*qs),z,False):
                w[y]=add(w.get(y,ZERO),mul(a,b))
        F={x:a for x,a in w.items() if a!=ZERO}
    return sum(square(a) for x,a in F.items() if x&(1<<out)),0

def component(edges,root):
    w={root}
    while True:
        old=len(w)
        for a,b in edges:
            if a in w or b in w:
                w.update((a,b))
        if len(w)==old:
            return w

def branch(circ,n,root,which,z,keep):
    ordering={v:i for i,v in enumerate(sorted(keep))}
    N=len(ordering)
    q=ordering[root]
    F={(i,i):ONE for i in range(1<<N) if i&(1<<q)}
    eid=sum(len(op)==3 for op in circ)
    for typ,*qs in reversed(circ):
        if len(qs)==2:
            eid-=1
            if eid not in which:
                # The exact moving-reference two-site gates in this test are identity.
                continue
            assert all(i in ordering for i in qs)
            use=(typ,*[ordering[i] for i in qs])
            f=mutate(F,use,z)
            for key,value in F.items():
                f[key]=add(f.get(key,ZERO),neg(value))
            F={key:q for key,q in f.items() if q!=ZERO}
        else:
            if qs[0] in ordering:
                F=mutate(F,(typ,ordering[qs[0]]),z)
    return F.get((0,0),ZERO)

def ordering_and_branches():
    rand=random.Random(185888)
    count=0
    for trial in range(7):
        n=5
        m=5
        physical=[]
        for _ in range(m):
            physical.append(("R",rand.randrange(n)))
            physical.append((rand.choice("CGGS"),*rand.sample(range(n),2)))
        for i in range(n):
            physical.append(("R",i))
        output=rand.randrange(n)
        labels=list(range(n))
        moving=[]
        edges=[]
        for typ,*qs in physical:
            logical=[labels[i] for i in qs]
            if len(qs)==2:
                edges.append(tuple(logical))
                moving.append(("C" if typ!="S" else "I",*logical))
                if typ in "GS":
                    u,v=qs
                    labels[u],labels[v]=labels[v],labels[u]
            else:
                moving.append((typ,*logical))
        root=labels[output]
        z=unit(Q(trial+1,8*trial+19))
        expected=vecprog(physical,z,output)
        assert expected==vecprog(moving,z,root)
        exact=ZERO
        importance=ZERO
        q=[Q(j+1,13) for j in range(m)]
        normal=prod(1+a for a in q)
        prob_sum=Q(0)
        for k in range(m+1):
            for selected in combinations(range(m),k):
                W=component([edges[i] for i in selected],root)
                f=branch(moving,n,root,set(selected),z,set(range(n)))
                if any(a not in W for j in selected for a in edges[j]):
                    assert f==ZERO
                else:
                    g=branch(moving,n,root,set(selected),z,W)
                    assert f==g
                exact=add(exact,f)
                weight=prod(q[j] for j in selected)
                probability=weight/normal
                prob_sum+=probability
                sample=mul(f,(normal/weight,0))
                importance=add(importance,mul(sample,(probability,0)))
                count+=1
        assert prob_sum==1
        assert exact==expected==importance
    return count

if __name__=="__main__":
    print("PASS",count_bounds(),"finite count bounds,",tile_tests(),"phase tile columns,",
          ordering_and_branches(),"exact moving-frame branches")
