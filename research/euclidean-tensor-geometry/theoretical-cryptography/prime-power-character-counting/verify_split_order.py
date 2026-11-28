#!/usr/bin/env python3
"""Brute character counts and integer split-order product checks."""
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import factorial, prod
from random import Random

def comps(v,j):
    if v==1:
        return [(j,)]
    return [(a,)+b for a in range(j+1) for b in comps(v-1,j-a)]

def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))

def polys(v,gates,output):
    E=tuple(tuple(int(i==j) for j in range(v)) for i in range(v))
    z,y=E[:2]
    def q(terms):
        out={}
        for c,a,b in terms:
            i=plus(a,b)
            out[i]=out.get(i,0)+c
        return {a:c for a,c in out.items() if c}
    Q=[q([(1,x,x),(-1,z,x)]) for x in E[2:]]
    for g in gates:
        w=E[g[0]]; a=E[g[1]]
        if len(g)==2:
            Q.append(q([(1,z,w),(1,z,a),(-1,z,z)]))
        else:
            Q.append(q([(1,z,w),(-1,a,E[g[2]])]))
    Q+= [q([(1,z,y),(-1,z,E[output])]),q([(1,y,y),(-1,z,z)])]
    return Q

def evaluate(poly,x):
    return sum(c*prod(a**j for a,j in zip(x,s)) for s,c in poly.items())

def valuation(x,p,k):
    if not x:
        return k
    a=0
    while x%p==0:
        a+=1; x//=p
    return a

def splits(Q,v,k):
    bases=[]
    for j in range(k):
        U=comps(v,j)
        if j<2:
            bases.append((U,{},U))
            continue
        rows=[]
        for a,P in product(comps(v,j-2),Q):
            row={plus(a,s):c for s,c in P.items()}
            rows.append([Fraction(row.get(b,0)) for b in U])
        ii=0
        I={}
        piv=[]
        for l in range(len(U)):
            t=next((t for t in range(ii,len(rows)) if rows[t][l]),None)
            if t is None:
                continue
            rows[t],rows[ii]=rows[ii],rows[t]
            h=rows[ii][l]
            rows[ii]=[x/h for x in rows[ii]]
            for t,r in enumerate(rows):
                if t!=ii and (a:=r[l]):
                    rows[t]=[b-a*c for b,c in zip(r,rows[ii])]
            ii+=1
            piv.append(l)
        # These selected small fixtures have an integral reduced row basis.
        # Its pivot columns form an identity, proving it is saturated exactly.
        if any(x.denominator!=1 for r in rows[:ii] for x in r):
            return None
        for i,l in enumerate(piv):
            I[U[l]]={x:int(c) for x,c in zip(U,rows[i]) if c}
        W=[x for x in U if x not in I]
        bases.append((U,I,W))
    return bases

@lru_cache(None)
def falling(h):
    ans=[1]
    for j in range(h):
        ans=[b-j*a for a,b in zip(ans+[0],[0]+ans)]
    return tuple(ans)

def fall_eval(h,t):
    return prod(t-j for j in range(h))

def simplex_check(Q,p,k,v,bases,ntry):
    a=2*k*(k-1)**2+k
    q=p**k
    pts=[i for j in range(k) for i in comps(v,j)]
    D=len(pts)
    data=[]
    for j,(_,I,W) in enumerate(bases):
        data += [(j,False,{w:1}) for w in W]
        data += [(j,True,w) for w in I.values()]
    assert len(data)==D
    scales=[a*j-(k*j*j if kw else 0) for j,kw,w in data]
    unscaled=[[evaluate(w,t) for t in pts] for j,kw,w in data]
    N=[]
    infl=[]
    for s in pts:
        N.append([prod(fall_eval(h,t) for h,t in zip(s,u)) for u in pts])
        infl.append(tuple((i,prod(falling(h)[j] for h,j in zip(s,i)))
                   for i in product(*(range(h+1) for h in s))))
    loc={w:i for i,w in enumerate(pts)}
    idx_by_deg=[]
    locbase=0
    for j,(U,I,W) in enumerate(bases):
        wi={x:locbase+i for i,x in enumerate(W)}
        ii={x:locbase+len(W)+i for i,x in enumerate(I)}
        idx_by_deg.append((wi,ii))
        locbase+=len(U)
    def coefficient(vector):
        c=[0]*D
        for z in range(D):
            x=vector[z]-sum(c[i]*N[i][z] for i in range(z))
            c[z],r=divmod(x,N[z][z])
            assert not r
        mon=[0]*D
        for s,b in zip(infl,c):
            if b:
                for x,t in s:
                    mon[loc[x]]+=b*t
        ans=[0]*D
        for j,(U,I,W) in enumerate(bases):
            wi,ii=idx_by_deg[j]
            for x,L in I.items():
                b=mon[loc[x]]
                ans[ii[x]]=b
                for y,c in L.items():
                    mon[loc[y]]-=b*c
            for x in W:
                ans[wi[x]]=mon[loc[x]]
        return ans
    rng=Random(51636+p+k+v)
    selected=list(product(range(D),repeat=2)) if ntry<0 else [(rng.randrange(D),rng.randrange(D)) for _ in range(ntry)]
    selected+= [(0,i) for i in range(D)]
    for l,m in selected:
        co=coefficient([x*y for x,y in zip(unscaled[l],unscaled[m])])
        d=data[l][0]+data[m][0]
        for i,x in enumerate(co):
            jump=scales[l]+scales[m]-scales[i]
            if not x:
                continue
            assert jump>=0
            if data[l][0] and data[m][0]:
                active=(not data[l][1] and not data[m][1] and not data[i][1] and d<k)
                if active:
                    assert data[i][0]==d and jump==0
                else:
                    assert x*pow(p,jump,q)%q==0
            else:
                other=m if l==0 else l
                assert i==other and x==1 and jump==0
    return D,len(selected)

def compare(Q,p,k,v,nh,bases,sat):
    q=p**k
    extra=sum(len(I) for _,I,_ in bases)
    check=0
    total=marked=0
    Q=[tuple(P.items()) for P in Q]
    for x in product(range(0,q,p),repeat=v):
        m=min(valuation(y,p,k) for y in x)
        if not all(sum(c*prod(a**e for a,e in zip(x,idx)) for idx,c in L)%q==0 for L in Q):
            continue
        if nh>0 and check<nh:
            assert all(evaluate(P,x)%q==0 for _,I,_ in bases for P in I.values())
            check+=1
        # Direct count of allowed images for a square-zero direction.
        if m not in choices_cache:
            choices_cache[m]=sum(c*c%q==0 and c*p**m%q==0 for c in range(q))
        w=choices_cache[m]**extra
        total+=w
        if x[0]==p:
            marked+=w
    low=sum((p-1)*p**(k-2*m-1+m*(v+extra)) for m in range(1,(k+1)//2))
    baseline=p**((v+extra)*(k//2))
    assert total==baseline+low*sat
    assert marked==p**(v-1+extra)*sat
    return (q//p)**v,check

def main():
    # Constant-zero, one accepting bit, and a circuit with three accepting inputs.
    pipe=[
      (2,3,3,(),2,1),(2,4,3,(),2,1),(2,5,3,(),2,1),(2,6,3,(),2,1),
      (3,3,3,(),2,1),(3,4,3,(),2,1),
      (2,3,4,((3,2),),3,1),(2,4,4,((3,2),),3,1),
      (2,3,5,((3,2),(4,2,3)),4,0),
      (2,3,7,((4,2),(5,3),(6,4,5)),6,1),
      (2,3,8,((4,2),(5,3),(6,4,5),(7,6)),7,3)
    ]
    L=C=Z=D=H=0
    for p,k,v,g,o,sat in pipe:
        Q=polys(v,g,o)
        b=splits(Q,v,k)
        if b is None:
            continue
        global choices_cache
        choices_cache={}
        z,h=compare(Q,p,k,v,200,b,sat)
        Z+=z
        H+=h
        d,c=simplex_check(Q,p,k,v,b,240 if k>3 or v>4 else -1)
        L+=1
        C+=c
        D+=d
    assert L==len(pipe)
    print(f"higher precision exact characters: {L} circuit orders, {Z} degree-one tuples, {H} higher-relation comparisons")
    print(f"split-order embeddings: {D} integer coordinate points, {C} exact scaled products")
if __name__=="__main__":
    main()
