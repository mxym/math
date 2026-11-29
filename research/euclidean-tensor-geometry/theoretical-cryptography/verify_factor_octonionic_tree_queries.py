#!/usr/bin/env python3
"""Exact replay of FactorOctonionicTreeQueries.md."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("Run in ordinary mode, not with -O")

ONE=(F(1),)+(F(0),)*7
ZERO=(F(0),)*8
B=tuple(tuple(F(i==j) for i in range(8)) for j in range(1,8))


def plus(x,y):
    return tuple(a+b for a,b in zip(x,y))


def scale(c,x):
    return tuple(v*c for v in x)


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def d2(x,y=ZERO):
    v=plus(x,scale(-1,y))
    return dot(v,v)


def qm(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)


def qc(x):
    return x[:1]+tuple(-v for v in x[1:])


def mul(x,y):
    a,b=x[:4],x[4:]
    c,d=y[:4],y[4:]
    return plus(qm(a,c),scale(-1,qm(qc(d),b)))+plus(qm(d,a),qm(b,qc(c)))


def assoc(a,b,c):
    return plus(mul(mul(a,b),c),scale(-1,mul(a,mul(b,c))))


def direction(t):
    den=1+sum(x*x for x in t)
    return (F(0),2/den-1)+tuple(2*x/den for x in t)


def circle(t):
    return (1-t*t)/(1+t*t),2*t/(1+t*t)


@lru_cache(None)
def trees(lo,hi):
    if hi==lo:
        return (lo,)
    return tuple((l,r) for j in range(lo,hi) for l in trees(lo,j)
                 for r in trees(j+1,hi))


def eval_tree(t,x):
    if isinstance(t,int):
        return x[t]
    return mul(eval_tree(t[0],x),eval_tree(t[1],x))


def restrict(t,wanted):
    if isinstance(t,int):
        return t if t in wanted else None
    x,y=restrict(t[0],wanted),restrict(t[1],wanted)
    return x if y is None else y if x is None else (x,y)


def options(axes,key):
    i,j,k=key
    a,b,c=axes[i],axes[j],axes[k]
    return mul(mul(a,b),c),mul(a,mul(b,c))


def shape(t,key):
    i,j,k=key
    z=restrict(t,key)
    assert z in (((i,j),k),(i,(j,k)))
    return int(z==(i,(j,k)))


def fit_tree(n, constraints):
    @lru_cache(None)
    def go(a,b):
        if a==b:
            return a
        for s in range(a,b):
            if any(a<=i<=s<k<=b and code!=int(j>s)
                   for (i,j,k),code in constraints.items()):
                continue
            l,r=go(a,s),go(s+1,b)
            if l is not None and r is not None:
                return l,r
        return None
    return go(0,n-1)


def largest(t):
    return t if isinstance(t,int) else largest(t[1])


def lift(t,k):
    a,b=t
    j=largest(a)
    if j==k:
        return []
    if j<k:
        old=lift(b,k)
        middle,right=(old[-1] if old else b)
        return [(a,f) for f in old]+[((a,middle),right)]
    old=lift(a,k)
    left,middle=(old[-1] if old else a)
    return [(f,b) for f in old]+[(left,(middle,b))]


def connect(t,target):
    if t==target or isinstance(t,int):
        assert isinstance(t,int)==isinstance(target,int)
        return []
    path=lift(t,largest(target[0]))
    a,b=(path[-1] if path else t)
    left=connect(a,target[0])
    path.extend((q,b) for q in left)
    a=left[-1] if left else a
    path.extend((a,q) for q in connect(b,target[1]))
    assert not path or path[-1]==target
    return path


def exact_tests(rng):
    ass=0
    for _ in range(240):
        d=lambda: direction(tuple(F(rng.randint(-5,5),7) for _ in range(6)))
        u,v,w=d(),d(),d()
        if d2(u,v)==0 or d2(u,scale(-1,v))==0:
            continue
        v0=plus(v,scale(-dot(u,v),u))
        v1=mul(u,v0)
        assert dot(u,v0)==dot(u,v1)==dot(v0,v1)==0
        distance=1-dot(w,u)**2-dot(w,v0)**2/dot(v0,v0)-dot(w,v1)**2/dot(v1,v1)
        assert d2(assoc(u,v,w)) == 4*(1-dot(u,v)**2)*distance
        ass+=1

    paths=masks=degenerate=0
    for n in range(2,8):
        for rep in range(18):
            raw_pool=B[:3] if rep%3==0 else B
            if rep%3==2:
                raw_pool=tuple(direction(tuple(F(rng.randint(-3,3),5)
                                               for _ in range(6))) for _ in range(n))
            axes=tuple(scale(rng.choice((-1,1)),rng.choice(raw_pool)) for _ in range(n))
            t=rng.choice(trees(0,n-1))
            constraints={}
            for key in combinations(range(n),3):
                a,b=options(axes,key)
                if a==b:
                    degenerate+=1
                else:
                    constraints[key]=shape(t,key)
            fitted=fit_tree(n,constraints)
            assert fitted is not None
            walked=connect(fitted,t)
            assert len(walked)<=n*n
            assert all(shape(q,k)==j for q in walked for k,j in constraints.items())
            paths+=len(walked)
            for i in range(1<<n):
                v=[axis if i>>j&1 else ONE for j,axis in enumerate(axes)]
                assert eval_tree(t,v)==eval_tree(fitted,v)
                masks+=1
            v=[plus(scale(a,ONE),scale(b,axis)) for a,b,axis in
                   ((*circle(F(rng.randint(-3,3),7)),axis) for axis in axes)]
            assert d2(eval_tree(fitted,v))==1
            assert eval_tree(t,v)==eval_tree(fitted,v)
    assert d2(assoc(B[0],B[1],B[3]))==4
    return ass,paths,masks,degenerate


def rename(tree, labels):
    if isinstance(tree,int):
        return labels[tree]
    return rename(tree[0],labels),rename(tree[1],labels)


def inferred_order(n,axes,oracle):
    edges=set()
    for i,j in combinations(range(n),2):
        a,b=mul(axes[i],axes[j]),mul(axes[j],axes[i])
        if a==b:
            continue
        now=oracle((i,j))
        assert now in (a,b)
        edges.add((i,j) if now==a else (j,i))
    live=set(range(n))
    topo=[]
    while live:
        avail=live-{j for i,j in edges if i in live}
        assert avail
        i=min(avail)
        live.remove(i)
        topo.append(i)
    runs=[]
    for i in topo:
        if runs and mul(axes[runs[-1][0]],axes[i])==mul(axes[i],axes[runs[-1][0]]):
            runs[-1].append(i)
        else:
            runs.append([i])

    rank={i:j for j,i in enumerate(topo)}
    triples={}
    for key in combinations(range(n),3):
        o=tuple(sorted(key,key=rank.__getitem__))
        a,b=options(axes,o)
        if a==b:
            continue
        now=oracle(key)
        assert now in (a,b)
        triples[frozenset(key)] = int(now==b)
    final=[]
    separated=0
    for run in runs:
        out=[i for i in topo if i not in run]
        sig={}
        for x in run:
            sig[x]=tuple(triples[frozenset((x,i,j))]^int(not(rank[i]<rank[x]<rank[j]))
                         for i,j in combinations(out,2)
                         if frozenset((x,i,j)) in triples)
        new=sorted(run,key=lambda x:(sig[x],x))
        assert all(a<=b for i,j in zip(new,new[1:])
                   for a,b in zip(sig[i],sig[j]))
        separated+=len(set(sig.values()))-1
        final.extend(new)
    constraints={key:triples[frozenset(final[i] for i in key)]
                 for key in combinations(range(n),3)
                 if frozenset(final[i] for i in key) in triples}
    fit=fit_tree(n,constraints)
    assert fit is not None
    return rename(fit,final),separated,final


def unknown_order_tests(rng):
    placements=masks=calls=0
    for n in range(3,8):
        for rep in range(12):
            labels=list(range(n))
            rng.shuffle(labels)
            axes=tuple(scale(rng.choice((-1,1)),rng.choice(B[:5])) for _ in range(n))
            shape_tree=rng.choice(trees(0,n-1))
            if n==4 and rep==0:
                labels=[0,2,1,3]
                axes=(B[0],B[1],B[1],B[3])
                shape_tree=((0,1),(2,3))
            raw_tree=rename(shape_tree,labels)
            def oracle(ind):
                return eval_tree(raw_tree,tuple(u if i in ind else ONE
                                            for i,u in enumerate(axes)))
            fit,num,order=inferred_order(n,axes,oracle)
            if n==4 and rep==0:
                assert num==1 and order==labels
            placements+=num
            for mask in range(1<<n):
                args=tuple(u if mask>>i&1 else ONE for i,u in enumerate(axes))
                assert eval_tree(raw_tree,args)==eval_tree(fit,args)
                masks+=1
            calls+=1
    return calls,masks,placements


def noisy_tests(rng):
    ignored=0
    steps=0
    eps=F(1,100_000)
    for n in range(3,8):
        for rep in range(16):
            t=rng.choice(trees(0,n-1))
            if rep%2:
                # Axes within small nonzero distance of the same quaternion subspace.
                axes=tuple(direction((F(rng.randint(-3,3),5),F(rng.randint(-3,3),5))
                                 +(eps*F(rng.randint(-5,5),100),)+(F(0),)*3)
                           for _ in range(n))
            else:
                axes=tuple(rng.choice(B) for _ in range(n))

            def noisy(x):
                return plus(x,tuple(F(rng.randint(-2,2),8)*eps for _ in range(8)))

            hats=tuple((F(0),)+noisy(u)[1:] for u in axes)
            constraints={}
            for key in combinations(range(n),3):
                actual=options(axes,key)
                true_order=shape(t,key)
                seen=noisy(actual[true_order])
                trial=options(hats,key)
                ok=[j for j,z in enumerate(trial) if d2(z,seen)<=(6*eps)**2]
                assert true_order in ok
                if len(ok)==1:
                    constraints[key]=ok[0]
                else:
                    ignored+=actual[0]!=actual[1]
                    assert d2(actual[0],actual[1])<=(11*eps)**2
            fitted=fit_tree(n,constraints)
            assert fitted is not None
            path=connect(fitted,t)
            assert len(path)<=n*n
            assert all(shape(q,k)==j for q in path for k,j in constraints.items())
            steps+=len(path)
    assert ignored
    return ignored,steps


def not_all_normed():
    im=[q[:4] for q in B[:3]]
    def coefficient(mask):
        vals=[im[i] if mask>>i&1 else ONE[:4] for i in range(3)]
        a,b,c=vals
        # Raw vectors unscaled by 1/sqrt(2).
        return qm(qm(a,b),c)+qm(qm(b,a),c)
    assert tuple(dot(coefficient(7^(1<<j)),coefficient(1<<j))/2
                 for j in (2,1,0)) == (0,-1,1)


if __name__=='__main__':
    not_all_normed()
    rng=Random(27820261129)
    a,p,m,d=exact_tests(rng)
    i,s=noisy_tests(rng)
    u,v,t=unknown_order_tests(rng)
    print("PASS",a,"associator norm formulas;",p,"exact rotations;",
          m,"Boolean recoveries;",d,"degenerate triples;",
          i,"noise-ignored nonzero triples;",s,"noisy rotations;",
          u,"unknown-order cases;",v,"unknown-order basis coincidences;",
          t,"visible within-run separations")
