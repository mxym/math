#!/usr/bin/env python3
from itertools import combinations, product
from random import Random

rng = Random(114439)

def trim(a,p):
    a=list(a)
    if p: a=[x%p for x in a]
    while a and a[-1]==0: a.pop()
    return tuple(a)

def add(a,b,sg,p):
    a=list(a)+[0]*max(0,len(b)-len(a))
    for i,x in enumerate(b): a[i]+=sg*x
    return trim(a,p)

def mul(a,b,p):
    if not(a and b): return ()
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return trim(c,p)

def row_of(a,t):
    zero=[()]*len(a)
    c=[(z,) if z else () for z in a]
    n=[(-z,) if z else () for z in a]
    if t==0: return zero+c
    if t==1: return c+zero
    if t==2: return n+c
    return [(0,-z) if z else () for z in a]+c

def determinant(data,r,p):
    state={0:(1,)}
    for a,t in data:
        next_state={}
        values=[(j,val) for j,val in enumerate(row_of(a,t)) if val]
        for mask,pp in state.items():
            for j,val in values:
                if (mask>>j)&1: continue
                m=mask|(1<<j)
                sg=(-1 if (mask>>(j+1)).bit_count()%2 else 1)
                q=add(next_state.get(m,()),mul(pp,val,p),sg,p)
                if q: next_state[m]=q
                elif m in next_state: del next_state[m]
        state=next_state
    return state.get((1<<(2*r))-1,())

def nonexceptional(F,p):
    while len(F) and F[0]==0: F=F[1:]
    while len(F)>1 and (sum(F)%p==0 if p else sum(F)==0):
        G=[0]*(len(F)-1)
        G[-1]=F[-1]
        for i in reversed(range(len(G)-1)): G[i]=F[i+1]+G[i+1]
        F=trim(G,p)
    return F

def companion(F,p):
    n=len(F)-1
    return [tuple((j+1==i) if j<n-1 else (-F[i])%p for j in range(n))
            for i in range(n)]

def probe(F,p):
    m=len(F)-1
    B=companion(F,p)
    rows=[]
    for i in range(m):
        unit=[0]*(2*m)
        unit[i]=1
        wire=[0]*(2*m)
        wire[m+i]=1
        rows+=[(unit,0),(wire,1),
               ([a+b for a,b in zip(unit,wire)],2),
               (unit[:m]+[B[j][i] for j in range(m)],3)]
    return rows

def check_balanced():
    n=nonzero=sharp=0
    for p in (0,2,3,5,11):
        for r in range(1,6):
            for rep in range(21):
                types=[j%4 for j in range(2*r)] if rep%2 else [
                    rng.randrange(4) for _ in range(2*r)]
                rows=[([rng.randint(-3,3) for _ in range(r)],t) for t in types]
                P=determinant(rows,r,p)
                n+=1
                if P:
                    d=len(nonexceptional(P,p))-1
                    assert d<=min(types.count(j) for j in range(4)),(rows,P,p)
                    nonzero+=1
        for m in (1,2,3):
            for _ in range(9):
                fp=tuple(rng.randrange(7) if p==0 else rng.randrange(p)
                         for _ in range(m))+(1,)
                # For integral examples, use signed integer companion coefficients.
                if not p:
                    rows=probe(fp,10**5)
                    rows=[([u if u<10**5//2 else u-10**5 for u in a],t)
                          for a,t in rows]
                else:
                    rows=probe(fp,p)
                F=determinant(rows,2*m,p)
                assert F and (F==fp or F==trim([-a for a in fp],p)),(p,fp,F)
                sharp += len(nonexceptional(F,p))==m+1
    return n,nonzero,sharp

def rank(A,p):
    basis={}
    for vv in A:
        v=[x%p for x in vv]
        for j,x in enumerate(v):
            if not x: continue
            if j not in basis:
                inv=pow(x,-1,p)
                basis[j]=[(a*inv)%p for a in v]
                break
            row=basis[j]
            v[j:]=[(a-x*b)%p for a,b in zip(v[j:],row[j:])]
    return len(basis)

def direct_sum(blocks):
    N=sum(map(len,blocks))
    matrix=[[0]*N for _ in range(N)]
    a=0
    for B in blocks:
        for i,row in enumerate(B): matrix[a+i][a:a+len(B)]=row
        a+=len(B)
    return matrix

def test_rows(rows,r,T):
    d=len(T)
    for a,typ in rows:
        for h in range(d):
            aa=[]
            bb=[]
            for x in a:
                for j in range(d):
                    v=x*(h==j)
                    aa.append((0,v,-v,-x*T[h][j])[typ])
                    bb.append(0 if typ==1 else v)
            yield aa+bb

def partitions_prims(p,d):
    fs=[]
    for m in (1,2,3):
        for f in product(range(p),repeat=m):
            if all((x**m+sum(v*x**i for i,v in enumerate(f)))%p!=0
                   for x in range(p)) or m==1 and f[0] not in (0,p-1):
                fs.append(f+(1,))
    forms=[]
    for f in fs:
        power=(1,)
        for j in range(1,d//(len(f)-1)+1):
            power=mul(power,f,p)
            forms.append((f,j,power))
    def combinations_of(total, lo):
        if total==0:
            yield ()
        for item in range(lo,len(forms)):
            deg=len(forms[item][-1])-1
            if 0<deg<=total:
                for tail in combinations_of(total-deg,item):
                    yield (item,)+tail
    return forms,list(combinations_of(d,0))

def verify_field():
    families=tests=records=distinct=0
    for p,d in [(2,5),(2,6),(2,7),(3,4),(3,6),(5,5)]:
        forms,types=partitions_prims(p,d)
        if len(types)>35: types=rng.sample(types,35)
        data=[]
        for typ in types:
            A=direct_sum([companion(forms[j][2],p) for j in typ])
            signature=[]
            for f, j, g in forms:
                deg=len(f)-1
                signature.append(sum(deg*min(j,forms[k][1]) for k in typ
                                     if forms[k][0]==f))
            data.append((A,signature))
        families+=len(data)
        for r in range(0,2*d+1):
            cut=[j for j,(_,_,g) in enumerate(forms) if 2*(len(g)-1)<=r]
            # Add companion witnesses and independent random test rows.
            specs=[(2*(len(forms[j][2])-1),probe(forms[j][2],p)) for j in cut]
            for _ in range(4):
                rr=rng.randrange(r+1)
                specs.append((rr,[(tuple(rng.randrange(p) for _ in range(rr)),
                               rng.randrange(4)) for _ in range(rng.randrange(1,2*rr+2))]))
            a,b={},{}
            for A,sg in data:
                expected=tuple(sg[i] for i in cut)
                observed=tuple(2*rr*d-rank(test_rows(rows,rr,A),p) for rr,rows in specs)
                assert a.setdefault(expected,observed)==observed
                assert b.setdefault(observed,expected)==expected
                assert all(sg[idx]==observed[j] for j,idx in enumerate(cut))
                records+=len(specs)
            tests+=len(specs)
            distinct+=len(a)
    return families,tests,records,distinct

def matmul(A,B):
    a,b,c,d=A
    e,f,g,h=B
    return ((a*e+b*g)%4,(a*f+b*h)%4,(c*e+d*g)%4,(c*f+d*h)%4)

def apply(A,v):
    return ((A[0]*v[0]+A[1]*v[1])%4,(A[2]*v[0]+A[3]*v[1])%4)

def ver_general():
    vectors=list(product(range(4),repeat=2))
    maps=list(product(range(4),repeat=4))
    units=[A for A in maps if (A[0]*A[3]-A[1]*A[2])%2]
    def equiv(A,B):
        return any(matmul(A,U)==matmul(U,B) for U in units)
    representatives=[]
    for A in maps:
        if not any(equiv(A,B) for B in representatives): representatives.append(A)
    subgroups={frozenset(((s*a[0]+t*b[0])%4,(s*a[1]+t*b[1])%4)
                         for s,t in vectors) for a in vectors for b in vectors}
    tests=[(B,K) for B in representatives for K in subgroups
           if all(apply(B,v) in K for v in K)]
    out={}
    for T in representatives:
        counts=[]
        for B in representatives:
            hom=[A for A in maps if matmul(T,A)==matmul(A,B)]
            counts.extend(sum(all(apply(A,v)==(0,0) for v in K) for A in hom)
                          for B0,K in tests if B0==B)
        assert tuple(counts) not in out
        out[tuple(counts)]=T
    return len(representatives),len(subgroups),len(tests),len(out)

if __name__=='__main__':
    print("Balanced determinants / nonzero / sharp degree examples:",*check_balanced())
    print("Finite-field canonical types / tests / observations / resulting classes:",*verify_field())
    print("Z/4 similarity classes / subgroups / Hom probes / profiles:",*ver_general())
