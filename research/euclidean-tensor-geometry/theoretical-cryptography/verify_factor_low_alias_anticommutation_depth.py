#!/usr/bin/env python3
"""Exact algebra checks for FactorLowAliasAnticommutationDepth.md."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random

if not __debug__:
    raise RuntimeError("run in ordinary Python, not -O")

def dot(a,b): return (a&b).bit_count()&1
def sym(a,b): return dot(a[0],b[1])^dot(a[1],b[0])

def herm(x,z,sign=0): return (x,z,((x&z).bit_count()+2*sign)%4)
def step(v,p,j):
    x,z,k=v; a,b,c=p
    if not sym(v,p): return v
    y=j&1
    return (x^a*y,z^b*y,(k+(c-1)*y+(j&2)+2*y*dot(b,x))%4)

GAUSSIAN=((1,0),(0,1),(-1,0),(0,-1))
def pauli_apply(col,p,shift):
    out={}
    for u,vals in col.items():
        z=(p[2]+shift+2*dot(p[1],u))%4
        out[u^p[0]]=vals[-z:]+vals[:-z] if z else vals
    return out

def merge(a,b):
    return {u:[v+w for v,w in zip(a.get(u,[0]*4),b.get(u,[0]*4))]
            for u in a.keys()|b.keys()}

def clean(a):
    return {u:(v[0]-v[2],v[1]-v[3]) for u,v in a.items()
            if v[0]!=v[2] or v[1]!=v[3]}

def independent_column(v,p,j,u):
    a={u:[1,0,0,0]}
    if j==0:return clean(pauli_apply(a,v,0)),1
    if j==2:return clean(pauli_apply(pauli_apply(pauli_apply(a,p,0),v,0),p,0)),1
    s=1 if j==1 else 3
    r=pauli_apply(merge(a,pauli_apply(a,p,s)),v,0)
    return clean(merge(r,pauli_apply(r,p,-s))),2

def check_matrix(v,p,j,u):
    got,k=independent_column(v,p,j,u)
    x,z,g=step(v,p,j)
    a,b=GAUSSIAN[(g+2*dot(z,u))%4]
    assert got=={u^x:(k*a,k*b)}

def term(v): return 0 if v[0] else (1 if v[2]==0 else -1)
def eval_grid(r,axes,labels,grid):
    for p,j in zip(axes,labels): r=step(r,p,grid[j])
    assert r[2]%2==dot(*r[:2])
    return term(r)

def running_progs(r,axes,labels,grid):
    # Direct check of the binary flag formula and two-bit carry expression,
    # separate from the ordinary modular phase updates in step().
    xs,zs,ks=r
    ys=[]
    rbits=[ks&1]; hi=(ks>>1)
    for i,(p,l) in enumerate(zip(axes,labels)):
        a,b,c=p
        h=sym(r,p)^(sum(sym(q,p)*y for q,y in zip(axes[:i],ys))&1)
        j=grid[l]
        y=(j&1)*h
        L=(c-1)%4
        hi^=((L>>1)*y)^((j>>1)*h)^(dot(b,xs)*y)
        rbits.append((L&1)*y);ys.append(y)
        xs^=a*y; zs^=b*y
    hi^=comb(sum(rbits),2)&1
    return (xs,zs,(sum(rbits)&1)+2*hi)

def depth(r,axes,labels,fixed):
    vals=[]
    for i,p in enumerate(axes):
        anc=([0] if sym(r,p) else [])+[vals[j] for j in range(i)
             if vals[j]>=0 and sym(axes[j],p)]
        vals.append(max(anc)+int(labels[i] not in fixed) if anc else -1)
    return max([0]+vals)

def anf_deg(vals):
    vals=list(vals); n=(len(vals)-1).bit_count()
    for i in range(n):
        mask=1<<i
        for x in range(len(vals)):
            if x&mask: vals[x]^=vals[x^mask]
    return max([0]+[x.bit_count() for x,v in enumerate(vals) if v])

# Q(sqrt(2)), kept in the form rational pair.
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def mul(a,b): return (a[0]*b[0]+2*a[1]*b[1],a[1]*b[0]+a[0]*b[1])
ZERO=(F(0),F(0)); ONE=(F(1),F(0)); HALF=(F(1,2),F(0))
T=((ONE,ZERO),((F(0),F(1,2)),(F(0),F(1,2))),
   (ZERO,ONE),((F(0),F(-1,2)),(F(0),F(1,2))),
   ((F(-1),F(0)),ZERO),((F(0),F(-1,2)),(F(0),F(-1,2))),
   (ZERO,(F(-1),F(0))),((F(0),F(1,2)),(F(0),F(-1,2))))
W={}
for j in range(8):
    if j%2==0:
        W[j]=[(j//2,ONE)]
    else:
        c,s=T[j]
        W[j]=[(k,mul(HALF,add(HALF,v))) for k,v in
              enumerate((c,s,mul(c,(F(-1),F(0))),mul(s,(F(-1),F(0)))))]
        q=ZERO
        for _,(a,b) in W[j]:
            assert a==F(1,4) and abs(b)==F(1,4)
            q=add(q,(a,b) if b>0 else (-a,-b))
        assert q==(F(0),F(1))

def moments(r,axes,labels,num):
    # path weights with exact continuous moments (only multiplicity <=4);
    # also mark all masks with even h/y and diagonal endpoint
    s=F(0);seen=set()
    def walk(i,v,h,y):
        nonlocal s
        if i==len(axes):
            w=F(term(v))
            if not w: return
            for a,b in zip(h,y):
                if (a|b)&1: return
                if a==2: w/=2
                if a==4: w*=F(1,8) if b==2 else F(3,8)
            seen.update(j for j,a in enumerate(h) if a==4)
            s+=w
            return
        p=axes[i]; l=labels[i]
        active=sym(v,p);h[l]+=active
        walk(i+1,v,h,y)
        if active:
            y[l]+=1
            walk(i+1,step(v,p,1),h,y)
            y[l]-=1
        h[l]-=active
    walk(0,r,[0]*num,[0]*num)
    return s,seen

def affine_super_screen(r,axes,labels,num):
    # Exhaustive enumeration here, just for small checks; main theorem uses
    # linear equations over y, followed by one linear feasibility per label.
    seen=set()
    for y in product(range(2),repeat=len(axes)):
        h=[sym(r,p)^(sum(sym(p,q)*a for q,a in zip(axes[:i],y[:i]))&1)
            for i,p in enumerate(axes)]
        x=r[0]
        for a,p in zip(y,axes): x^=a*p[0]
        if x: continue
        hgrp=[sum(h[i] for i,l in enumerate(labels) if l==j) for j in range(num)]
        ygrp=[sum(y[i] for i,l in enumerate(labels) if l==j) for j in range(num)]
        if any((a|b)&1 for a,b in zip(hgrp,ygrp)):continue
        seen.update(j for j,a in enumerate(hgrp) if a==4)
    return seen

def integrate_grids(r,axes,labels,num,exc,expand):
    s=ZERO
    grids=[range(8) if j in exc else range(0,8,2) for j in range(num)]
    for grid in product(*grids):
        if not expand:
            # apply cosine and sine directly; different implementation
            f={r:ONE}
            for p,l in zip(axes,labels):
                nd=defaultdict(lambda:ZERO)
                for q,v in f.items():
                    if sym(p,q):
                        c,z=T[grid[l]]
                        nd[q]=add(nd[q],mul(c,v))
                        qs=step(q,p,1);nd[qs]=add(nd[qs],mul(z,v))
                    else: nd[q]=add(nd[q],v)
                f=nd
            for q,v in f.items(): s=add(s,mul((F(term(q)),F(0)),v))
        else:
            for raw in product(*(W[grid[l]] for l in labels)):
                v=ONE;q=r
                for p,(j,w) in zip(axes,raw):q=step(q,p,j);v=mul(v,w)
                s=add(s,mul((F(term(q)),F(0)),v))
    den=F(1,4**(num-len(exc))*8**len(exc))
    return mul(s,(den,F(0)))

rand=Random(431313)
n_anfs=n_grid=n_exc=n_nonexc=n_mat=0
for test in range(96):
    q=rand.choice([1,2,3,4]); num=rand.choice([1,2,3])
    labels=[j for j in range(num) for _ in range(rand.randrange(1,5))]
    rand.shuffle(labels)
    axes=[herm(rand.randrange(1<<q),rand.randrange(1<<q),rand.randrange(2)) for _ in labels]
    r=herm(rand.randrange(1<<q),rand.randrange(1<<q),rand.randrange(2))
    if test in (0,1):
        # A genuine quartic difference with one active/excluded witness.
        num=1;labels=[0]*4;r=herm(0,1)
        axes=[herm(1,0)]*4 if test==0 else [herm(1,0)]*2+[herm(0,1)]*2
    if test==2:
        num=2;labels=[0,1]*4;r=herm(0,1)
        axes=[herm(1,0),herm(1,1)]*4
    fixed={i:rand.randrange(4) for i in range(num) if rand.randrange(2)}
    d=depth(r,axes,labels,fixed);var=[i for i in range(num) if i not in fixed]
    vals=[]
    for zz in range(4**len(var)):
        g=[0]*num
        for i,z in fixed.items():g[i]=z
        for k,i in enumerate(var):g[i]=(zz>>(2*k))&3
        v=r
        for p,i in zip(axes,labels):
            check_matrix(v,p,g[i],rand.randrange(1<<q))
            n_mat+=1
            v=step(v,p,g[i])
        assert v==running_progs(r,axes,labels,g)
        vals.append(v);n_grid+=1
    for j in range(q):
        assert anf_deg([(v[0]>>j)&1 for v in vals])<=d
        assert anf_deg([(v[1]>>j)&1 for v in vals])<=d
        n_anfs+=2
    assert anf_deg([v[2]>>1 for v in vals])<=2*d
    n_anfs+=1
    if test>=48: continue
    full,actual=moments(r,axes,labels,num)
    exc=affine_super_screen(r,axes,labels,num)
    assert actual<=exc
    assert integrate_grids(r,axes,labels,num,exc,False)==(full,0)
    assert integrate_grids(r,axes,labels,num,set(range(num)),False)==(full,0)
    if len(exc)<=1 and len(labels)<=7:
        assert integrate_grids(r,axes,labels,num,exc,True)==(full,0)
    if test==0:
        assert full==0 and exc=={0}
        assert integrate_grids(r,axes,labels,num,set(),False)==(1,0)
    if test==2:
        assert actual==exc=={0,1}
        assert integrate_grids(r,axes,labels,num,set(),False)!=(full,0)
    n_exc+=len(exc)
    n_nonexc+=sum(labels.count(j)==4 and j not in exc for j in range(num))

# Structural separation example: a 3-layer ordered interaction graph
# but n-1 freely varying compatible mask coordinates (even parity y).
nc=0
for n in range(3,12):
    m=(1<<n)-1;r=herm(0,m)
    axes=[herm(1<<j,0) for j in range(n)]
    axes+=[herm(0,1<<j) for j in range(n)]
    axes+=[herm(0,m^(1<<j)) for j in range(n)]
    axes+=[herm(1<<j,0) for j in range(n)]
    lab=list(range(n))+list(range(n,2*n))*2+list(range(n))
    assert depth(r,axes,lab,{})==3
    for v in range(1<<n):
        if v.bit_count()&1:continue
        y=[(v>>j)&1 for j in range(n)]+[0]*(2*n)+[(v>>j)&1 for j in range(n)]
        z=r;h=[]
        for a,p in zip(y,axes):
            h.append(sym(z,p))
            assert not a or h[-1]
            z=step(z,p,a)
        assert h==[1]*n+y[:n]*2+[1]*n and z[0]==0
        nc+=1
assert min(n_exc,n_nonexc)>0
print("Clifford outcomes / polynomial degrees / paired grids:",
      n_grid,n_anfs,48, "independent matrices",n_mat)
print("potential quartic / certified inactive-four / large-rank path witnesses:",
      n_exc,n_nonexc,nc)
print("PASS")
