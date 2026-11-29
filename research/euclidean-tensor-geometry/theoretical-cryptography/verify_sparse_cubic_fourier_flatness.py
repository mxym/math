#!/usr/bin/env python3
"""Exact replay for the sparse cubic Fourier-flatness reduction."""
from collections import defaultdict
from fractions import Fraction as F
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O")


def val(x, literal):
    bit = x >> (abs(literal)-1) & 1
    return bool(bit) if literal > 0 else not bit


def sat(x, f):
    return all(any(val(x,l) for l in row) for row in f)


def split(n, f):
    copies=[[] for _ in range(n)]
    g=[]
    nxt=0
    for row in f:
        new=[]
        for l in row:
            nxt+=1
            copies[abs(l)-1].append(nxt)
            new.append(nxt if l>0 else -nxt)
        g.append(tuple(new))
    for C in copies:
        if not C:
            nxt+=1
            C.append(nxt)
        elif len(C)>1:
            g += [(-C[j],C[(j+1)%len(C)]) for j in range(len(C))]
    return nxt, tuple(g), copies


def pencil(f):
    """Return size and nonzero symbolic entries (i,j,k), k=-1 means constant."""
    edges=[]
    start=0
    nxt=1
    for row in f:
        entry=nxt
        nxt+=1
        edges.append((start,entry,-1))
        tail=entry
        for l in row:
            if l>0:
                mid,target=nxt,nxt+1
                nxt+=2
                edges += [(tail,target,-1),(tail,mid,l-1),(mid,target,-1)]
            else:
                target=nxt
                nxt+=1
                edges.append((tail,target,-l-1))
            tail=target
        t=nxt
        nxt+=1
        edges += [(start,t,-1),(tail,t,-1)]
        start=t
    terms=edges+[(j,j,-1) for j in range(nxt+1)]
    terms += [(start,nxt,-1),(nxt,0,-1)]
    assert len({(i,j) for i,j,k in terms})==len(terms)
    return nxt+1,terms


def rows_at(m,terms,x):
    rows=[0]*m
    for i,j,k in terms:
        if k<0 or x >> k & 1:
            rows[i] |= 1<<j
    return rows


def rank(rows):
    d={}
    for w in rows:
        while w:
            j=w.bit_length()-1
            if j not in d:
                d[j]=w
                break
            w ^= d[j]
    return len(d)


def mat(rows,y):
    return sum((((r&y).bit_count()&1)<<i) for i,r in enumerate(rows))


def make_terms(n,m,terms):
    d=n+m
    poly=[(1<<j)|(1<<(d+j)) for j in range(n)]
    for i,j,k in terms:
        mon=(1<<(n+j))|(1<<(d+n+i))
        if k>=0:
            mon |= 1<<k
        poly.append(mon)
    assert len(set(poly))==len(poly)
    assert all(w.bit_count() in (2,3) for w in poly)
    assert all(sum(w>>i&1 for w in poly)<=4 for i in range(2*d))
    assert all(sum(w>>i&1 for w in poly if w.bit_count()==3)<=3 for i in range(2*d))
    return poly


def counts(n,f,rng):
    N,g,cp=split(n,f)
    assert all(sum(abs(l)==k for row in g for l in row)<=3 for k in range(1,N+1))
    seen=set()
    for x in range(1<<N):
        if sat(x,g):
            low=0
            for j,C in enumerate(cp):
                b=x>>(C[0]-1)&1
                assert all((x>>(k-1)&1)==b for k in C)
                low |= b<<j
            assert low not in seen
            seen.add(low)
    assert seen=={x for x in range(1<<n) if sat(x,f)}
    m,A=pencil(g)
    assert all(sum(i==j for i,_,_ in A)<=3 and sum(k==j for _,k,_ in A)<=3
               for j in range(m))
    make_terms(N,m,A)
    xs=list(range(1<<N)) if N<=6 else [rng.randrange(1<<N) for _ in range(96)]
    for x in xs:
        assert rank(rows_at(m,A,x))==m-int(sat(x,g))
    return len(xs)


def fwht(a):
    s=1
    while s<len(a):
        for l in range(0,len(a),2*s):
            for i in range(l,l+s):
                u,v=a[i],a[i+s]
                a[i],a[i+s]=u+v,u-v
        s*=2


def direct(n,f):
    m,A=pencil(f)
    d=n+m
    D=1<<d
    assert d<=9
    poly=make_terms(n,m,A)
    X=(1<<n)-1
    ms=[rows_at(m,A,x) for x in range(1<<n)]
    q=[(y&X)|(mat(ms[y&X],y>>n)<<n) for y in range(D)]
    for y in range(D):
        for a in (0,1,2,D-1):
            z=y|(a<<d)
            assert (sum(z&w==w for w in poly)&1)==((q[y]&a).bit_count()&1)
    spin=[-1 if u.bit_count()&1 else 1 for a in range(D) for u in (a&qy for qy in q)]
    fwht(spin)
    fs=defaultdict(list)
    null={}
    for y,z in enumerate(q):
        fs[z].append(y)
    for x in range(1<<n):
        low={u for u in range(1<<m) if not mat(ms[x],u)}
        assert len(low)==1+int(sat(x,f))
        null[x]=next((u for u in low if u),0)
    tv=col=aff=0
    for alpha in range(D):
        members=fs[alpha]
        assert len(members)<=2
        for beta in range(D):
            actual=spin[(alpha<<d)+beta]
            want=sum(-1 if (beta&y).bit_count()&1 else 1 for y in members)
            assert actual==D*want
            ratio=want**2
            assert ratio in (0,1,4)
            support=bool(members) and not ((null[alpha&X]&(beta>>n)).bit_count()&1)
            assert bool(ratio)==support
            if support:
                assert ratio==1 if null[alpha&X]==0 else ratio==4
            tv+=abs(ratio-1)
            col+=ratio**2
            aff+=abs(want)
    density=F(sum(sat(x,f) for x in range(1<<n)),1<<n)
    assert F(tv,2*D*D)==F(3,4)*density
    assert F(col,D*D)==1+3*density
    assert F(aff,D*D)==1-density/2
    return D*D


def main():
    rand=Random(20261129)
    checked=0
    for _ in range(55):
        n=rand.randrange(1,5)
        f=[]
        for _ in range(rand.randrange(1,5)):
            clause=[rand.choice((-1,1))*rand.randrange(1,n+1)
                    for j in range(rand.randrange(1,4))]
            f.append(tuple(clause))
        checked+=counts(n,tuple(f),rand)
    fs=[(1,((1,),)),(1,((-1,),)),(1,((1,-1),)),(2,((-1,-2),))]
    vals=sum(direct(n,f) for n,f in fs)
    print("PASS formulas=55 exact_ranks=%d Walsh_forms=%d Walsh_points=%d"
          %(checked,len(fs),vals))


if __name__=="__main__":
    main()
