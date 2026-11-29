#!/usr/bin/env python3
"""Exact field-kernel, polynomial-intersection, and series-fold checks."""
from itertools import product
from random import Random

def trim(a):
    a=list(a)
    while a and not a[-1]: a.pop()
    return tuple(a)

def add(a,b,p):
    return trim(((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0))%p
                for i in range(max(len(a),len(b))))

def scale(a,k,p):
    return trim(k*x%p for x in a)

def mul(a,b,p):
    if not a or not b: return ()
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]=(c[i+j]+x*y)%p
    return trim(c)

def divrem(a,b,p):
    q=[0]*max(0,(len(a)-len(b)+1))
    while len(a)>=len(b):
        h=len(a)-len(b)
        k=a[-1]*pow(b[-1],-1,p)%p
        q[h]=k
        a=add(a,(0,)*h+scale(b,-k,p),p)
    return trim(q),a

def gcd(a,b,p):
    while b: a,b=b,divrem(a,b,p)[1]
    return scale(a,pow(a[-1],-1,p),p)

def sparse_power_poly(h,p):
    d=[0]*(p**(len(h)-1)+1)
    for j,c in enumerate(h): d[p**j]=c
    return trim(d)

def rank(rows,p):
    piv={}
    for row in rows:
        row=tuple(row)
        while row:
            j=len(row)-1
            if j not in piv:
                piv[j]=scale(row,pow(row[-1],-1,p),p)
                break
            row=add(row,scale(piv[j],-row[-1],p),p)
    return len(piv)

def geometric_checks(rng):
    cases=0
    tested=0
    for p,mod in [(2,(1,1,0,0,1)),(3,(1,0,1))]:
        m=len(mod)-1
        vect=[trim(x) for x in product(range(p),repeat=m)]
        def times(x,y): return divrem(mul(x,y,p),mod,p)[1]
        def frob(x):
            y=(1,)
            for _ in range(p): y=times(y,x)
            return y
        fro={}
        for x in vect:
            ls=[x]
            for _ in range(m): ls.append(frob(ls[-1]))
            fro[x]=ls
        def obs(h,x):
            y=()
            for j,k in enumerate(h):
                y=add(y,scale(fro[x][j%m],k,p),p)
            return y
        for _ in range(36):
            k=[rng.choice([0]+[j for j in range(1,m+1) if m%j==0]) for i in range(2)]
            v=[rng.randrange(4) for i in range(2)]
            d=[(0,)*a+((1,) if b==0 else (p-1,)+(0,)*(b-1)+(1,))
               for a,b in zip(v,k)]
            A=[[d[0],()],[(),d[1]]]
            for j in range(6):
                k0=j%2; k1=1-k0
                f=trim(rng.randrange(p) for z in range(3))
                if j%3:
                    for h in range(2): A[k0][h]=add(A[k0][h],mul(f,A[k1][h],p),p)
                else:
                    for h in range(2): A[h][k0]=add(A[h][k0],mul(f,A[h][k1],p),p)
            det=add(mul(A[0][0],A[1][1],p),scale(mul(A[0][1],A[1][0],p),-1,p),p)
            assert det==mul(*d,p)
            total_degree=len(det)-1
            inseparable=next(i for i,z in enumerate(det) if z)
            assert (total_degree,inseparable)==(sum(v)+sum(k),sum(v))
            ker=0
            for x,y in product(vect,repeat=2):
                if not any(add(obs(row[0],x),obs(row[1],y),p) for row in A): ker+=1
                tested+=1
            assert ker==p**(total_degree-inseparable)
            cases+=1
    return cases,tested

def check_intersection(rng):
    cases=0
    for p in (2,3):
        for z in range(32):
            # Various separable/inseparable monic operators; intersections
            # are found from the actual spanning polynomials in K[x].
            a=tuple(rng.randrange(p) for _ in range(1+z%3))+(1,)
            b=tuple(rng.randrange(p) for _ in range(1+z%2))+(1,)
            g=gcd(a,b,p)
            l,rem=divrem(mul(a,b,p),g,p)
            assert not rem
            D=2*p**(len(l)-1)
            def basis(h):
                h=sparse_power_poly(h,p)
                y=(1,); ans=[]
                while len(y)-1<=D:
                    ans.append(y)
                    y=mul(y,h,p)
                return ans
            x,y,z2=map(basis,(a,b,l))
            inter=len(x)+len(y)-rank(x+y,p)
            assert inter==len(z2)==3
            assert rank(x+z2,p)==len(x) and rank(y+z2,p)==len(y)
            cases+=1
    return cases

def check_folding(rng):
    cases=0; comparisons=0
    for p,b in ((2,6),(2,4),(3,6),(3,9),(5,2)):
        for _ in range(24):
            # A shear in operator-coefficient coordinates, checked against
            # direct truncated formal sums, with extra finite gauges.
            N=210
            labels=[]
            for j in range(2):
                w={}
                for k in range(5):
                    e=rng.randrange(1,25)
                    w[e]=(w.get(e,0)+rng.randrange(p))%p
                labels.append({e:c for e,c in w.items() if c})
            label={}
            def accum(w,e,c):
                if e<N: w[e]=(w.get(e,0)+c)%p
            def finish(w): return {e:c for e,c in w.items() if c}
            for e,c in labels[0].items(): accum(label,e,c)
            for e,c in labels[1].items(): accum(label,e*p,c)
            idx=rng.randrange(1,12)
            accum(label,idx,1); accum(label,idx*b,-1)
            def series(w):
                out={}
                for e,c in w.items():
                    while e<N:
                        accum(out,e,c)
                        e*=b
                return finish(out)
            want={}
            for e,c in series(labels[0]).items(): accum(want,e,c)
            for e,c in series(labels[1]).items(): accum(want,e*p,c)
            accum(want,idx,1)
            answer=series(finish(label))
            assert answer==finish(want)
            cases+=1; comparisons+=N-1
    return cases,comparisons

if __name__=='__main__':
    rng=Random(262018)
    print('Unimodular additive maps / geometric fibre points:',*geometric_checks(rng))
    print('Exact polynomial intersection panels:',check_intersection(rng))
    print('Direct formal-series shear panels / coefficients:',*check_folding(rng))
