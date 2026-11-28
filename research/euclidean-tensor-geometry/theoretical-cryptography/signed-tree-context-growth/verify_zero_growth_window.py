"""Independent finite height and one-rule EquSLP-encoding checks."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
import random

rng=random.Random(402981)
def local(table,xs):
    out=[]
    for entries in table:
        e=0
        for inds,c in entries:
            u=c
            for j,k in enumerate(inds):
                u*=xs[j][k]
            e+=u
        out.append(e)
    return tuple(out)
def tdbl(table,T):
    d=len(table)
    out=[]
    for A in table:
        row=[]
        for B in table:
            s=0
            for ix,c in A:
                for iy,e in B:
                    u=c*e
                    for x,y in zip(ix,iy):
                        u*=T[x][y]
                    s+=u
            row.append(s)
        out.append(row)
    return out
def bvector(d,j):
    return tuple(int(k==j) for k in range(d))
def cov_by_rec(d,leaves,tables,h):
    R=[[sum(v[i]*v[j] for v in leaves) for j in range(d)] for i in range(d)]
    old=[[0]*d for _ in range(d)]
    hist=[]
    for _ in range(h+1):
        now=[r[:] for r in R]
        for _,F in tables:
            E=tdbl(F,old)
            for i,j in product(range(d),repeat=2):
                now[i][j]+=E[i][j]
        hist.append(now)
        old=now
    return hist
def direct(d,leaves,tables,h):
    old=Counter()
    hist=[]
    for _ in range(h+1):
        new=Counter(leaves)
        for k,B in tables:
            for children in product(old,repeat=k):
                mu=1
                for x in children:
                    mu*=old[x]
                new[local(B,children)]+=mu
        hist.append([[sum(m*v[i]*v[j] for v,m in new.items()) for j in range(d)] for i in range(d)])
        old=new
    return hist
def basis(xs,d):
    B={}
    for x in xs:
        w=list(map(Q,x))
        for j in range(d):
            if not w[j]: continue
            if j in B:
                a=w[j]
                w=[r-a*s for r,s in zip(w,B[j])]
            else:
                B[j]=tuple(z/w[j] for z in w)
                break
    return tuple(B.values())
def window_image(d,leaves,tables):
    B=()
    for _ in range(d+1):
        base=leaves+[local(F,X) for k,F in tables for X in product(B,repeat=k)]
        B=basis(base,d)
    E=[]
    for k,F in tables:
        for i in range(k):
            for others in product(B,repeat=k-1):
                E.append(tuple(local(F,others[:i]+(bvector(d,j),)+others[i:]) for j in range(d)))
    R=B
    for _ in range(d):
        R=basis((tuple(sum(A[j][i]*v[j] for j in range(d)) for i in range(d)) for A in E for v in R),d)
    return R
def random_table(d,k,money=2):
    I=list(product(range(d),repeat=k))
    return tuple(tuple((t,rng.choice((-2,-1,1,2))) for t in rng.sample(I,rng.randrange(min(len(I),money)+1))) for _ in range(d))
direct_count=0; span_count=0
for case in range(100):
    d=rng.randrange(1,5)
    leaves=[tuple(rng.randrange(-1,2) for _ in range(d))]
    if case%3==0:
        tables=[(2,random_table(d,2))]
    else:
        tables=[(1,random_table(d,1)) for _ in range(1+case%2)]
    assert direct(d,leaves,tables,4)==cov_by_rec(d,leaves,tables,4)
    direct_count+=5

for case in range(150):
    d=rng.randrange(1,5)
    leaves=[tuple(rng.randrange(-1,2) for _ in range(d)) for _ in range(1+case%2)]
    if case%3==0:
        # Build explicit nilpotent downward transition systems, visible only in some coordinates.
        A=tuple((((i-1,),Q(-1,2)),) if i else () for i in range(d))
        tables=[(1,A)]
    elif case%3==1:
        tables=[(1,random_table(d,1)),(2,random_table(d,2))]
    else:
        tables=[(2,random_table(d,2))]
    C=cov_by_rec(d,leaves,tables,2*d)
    D=[[C[-1][i][j]-C[d-1][i][j] for j in range(d)] for i in range(d)]
    R=window_image(d,leaves,tables)
    for ell in [bvector(d,j) for j in range(d)]+[tuple(rng.randrange(-2,3) for _ in range(d)) for _ in range(5)]:
        test=sum(ell[i]*ell[j]*D[i][j] for i,j in product(range(d),repeat=2))
        assert test>=0 and (not test)==all(sum(x*y for x,y in zip(ell,v))==0 for v in R)
        span_count+=1

def encode(gates):
    m=len(gates); p_out=m+2; p_rep=m+3
    rules={}
    P=("P",)
    def s(i): return "c",i
    def tag(i): return "g",i,0
    def val(i): return "g",i,1
    def mid(i,j): return "h",i,j
    for j in range(m+3):
        rules[s(0),s(j)]={s(j+1):1}
    values=[]
    for i,g in enumerate(gates):
        if type(g) is int:
            rules[s(i+2),s(1)]={tag(i):1}
            if g: rules[s(i+2),s(1)][val(i)]=g
            values.append(g); continue
        op,u,v=g
        rules[s(i+2),tag(u)]={mid(i,0):1}
        rules[s(i+2),val(u)]={mid(i,1):1}
        rules[mid(i,0),tag(v)]={tag(i):1}
        if op=="*":
            rules[mid(i,1),val(v)]={val(i):1}
            values.append(values[u]*values[v])
        else:
            rules[mid(i,1),tag(v)]={val(i):1}
            rules[mid(i,0),val(v)]={val(i):1 if op=="+" else -1}
            values.append(values[u]+(values[v] if op=="+" else -values[v]))
    rules[s(p_out),val(m-1)]={P:1}
    rules[s(p_rep),P]={P:1}
    assert all(x in (-1,1) for y in rules.values() for x in y.values())
    return rules,((s(0),1),),P,values[-1]

def evaltwo(rules,A,B):
    D=defaultdict(int)
    for i,x in A:
        for j,y in B:
            for c,z in rules.get((i,j),{}).items():
                D[c]+=x*y*z
    return tuple(sorted((k,x) for k,x in D.items() if x))

gate_panels=0; good=0; zero=0
for case in range(90):
    gates=[0,1]
    for j in range(2,5+case%13):
        gates.append((rng.choice(("+","-","*")),rng.randrange(j),rng.randrange(j)))
    if case%3==0:
        gates.append(("-",len(gates)-1,len(gates)-1))
    elif case%3==1:
        gates.append(("+",0,1))
    rules,seed,P,v=encode(gates)
    R={seed}; edges=defaultdict(set)
    while True:
        New=set()
        for A,B in product(R,repeat=2):
            C=evaltwo(rules,A,B)
            if C:
                edges[A].add(C); edges[B].add(C)
                New.add(C)
        if New<=R: break
        R|=New
    # Independent context graph over attainable concrete vectors, not instruction labels.
    live=set(R)
    while True:
        next_live={C for C in live if edges[C]&live}
        if next_live==live: break
        live=next_live
    assert bool(live)==(v!=0)
    assert (((P,v),) in R)==(v!=0)
    zero+=(v==0); good+=(v!=0); gate_panels+=1
print("direct vs tensor height panels:",direct_count,"; signed height-window span tests:",span_count)
print("one-rule arithmetic programs:",gate_panels,"; zero/positive-rate cases:",zero,good)
