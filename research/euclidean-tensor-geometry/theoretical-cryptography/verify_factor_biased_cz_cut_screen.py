#!/usr/bin/env python3
"""Independent finite exact checks for biased CZ marginals. Python, not -O."""
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random

if not __debug__:
    raise RuntimeError("exact replay requires assertions")

def xor(a,b): return a^b
def parity(i): return i.bit_count()&1
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def sc(a,t): return (a[0]*t,a[1]*t)
def conj(a): return (a[0],-a[1])
def abs2(a): return a[0]**2+a[1]**2

def mask(v):
    return sum(1<<j for j in v)

def bits(x):
    while x:
        low=x&(-x)
        yield low.bit_length()-1
        x^=low

def indep(vectors):
    B={}
    selected=[]
    for j,v in vectors:
        while v:
            k=v.bit_length()-1
            if k not in B:
                B[k]=v
                selected.append(j)
                break
            v^=B[k]
    return selected

def cofactor_minor(A,left,right,owner):
    def perblock(idx):
        seen=set(); ans=[]
        for j in idx:
            if owner[j] not in seen:
                seen.add(owner[j]); ans.append(j)
        return ans
    lmask=mask(left)
    cols=indep((j,A[j]&lmask) for j in right)
    r=len(cols)
    cols=perblock(cols)
    cmask=mask(cols)
    rows=perblock(indep((i,A[i]&cmask) for i in left))
    cols=indep((j,A[j]&mask(rows)) for j in cols)
    assert len(rows)==len(cols)
    assert len({owner[j] for j in rows})==len(rows)
    assert len({owner[j] for j in cols})==len(cols)
    return r,len(rows)

def edge_affine(A,x):
    y=0
    for i in bits(x): y^=A[i]
    return y

def quadratic(A,linear,x):
    r=parity(linear&x)
    for i in bits(x):
        r^=parity(A[i]&x&((1<<i)-1))
    return (-1)**r

def distribution(weights,shift,ids):
    res={0:F(1)}
    for i in ids:
        new={}
        s=sum(map(abs2,weights[i]))
        for m,p in res.items():
            for u,w in enumerate(weights[i]):
                if not abs2(w): continue
                k=m^(u<<shift[i])
                new[k]=new.get(k,F(0))+p*F(abs2(w),s)
        res=new
    return res

def direct_purity(A,P,Q):
    val=F(0)
    for a,p in P.items():
        for x,q in P.items():
            m=edge_affine(A,a^x)
            overlap=sum((-1)**parity(y&m)*r for y,r in Q.items())
            val+=p*q*overlap**2
    return val

def xor_dist(P):
    res={}
    for a,p in P.items():
        for b,q in P.items():
            m=a^b
            res[m]=res.get(m,F(0))+p*q
    return res

def four_draw_purity(A,P,Q):
    ans=F(0)
    for a,p in xor_dist(P).items():
        m=edge_affine(A,a)
        f=sum((-1)**parity(m&b)*q for b,q in xor_dist(Q).items())
        ans+=p*f
    return ans

def dense_marginal(A,linear,inputs,test,dim,shift,meas):
    un=[j for j in range(len(dim)) if j not in meas]
    U=distribution(inputs,shift,un)
    nrm=prod(sum(map(abs2,inputs[j]))*sum(map(abs2,test[j])) for j in meas)
    ans=F(0)
    for y,prob in U.items():
        amp=(0,0)
        for values in product(*(range(1<<dim[j]) for j in meas)):
            x=y;t=(1,0)
            for j,u in zip(meas,values):
                x^=u<<shift[j]
                t=mul(t,mul(inputs[j][u],conj(test[j][u])))
            amp=add(amp,sc(t,quadratic(A,linear,x)))
        ans+=prob*F(abs2(amp),nrm)
    return ans

def table_marginal(A,linear,inputs,test,dim,shift,meas):
    blockmask=[((1<<b)-1)<<s for b,s in zip(dim,shift)]
    M=sum(blockmask[j] for j in meas)
    Q={0:F(1)}
    for j in range(len(dim)):
        if j in meas: continue
        d=sum(map(abs2,inputs[j]))
        new={}
        for a,p in Q.items():
            for v,w in enumerate(inputs[j]):
                k=a^(edge_affine(A,v<<shift[j])&M)
                new[k]=new.get(k,F(0))+p*F(abs2(w),d)
        Q=new
    nrm=prod(sum(map(abs2,inputs[j]))*sum(map(abs2,test[j])) for j in meas)
    ans=F(0)
    for u,p in Q.items():
        if not p: continue
        left=M
        T={0:(1,0)}
        for j in meas:
            local=blockmask[j]
            left^=local
            S={}
            for a,c in T.items():
                for x,w in enumerate(inputs[j]):
                    xx=x<<shift[j]
                    z=mul(mul(c,w),conj(test[j][x]))
                    z=sc(z,quadratic(A,linear^u^(local&a),xx))
                    sj=(a^edge_affine(A,xx))&left
                    S[sj]=add(S.get(sj,(0,0)),z)
            T=S
        assert list(T)==[0]
        ans+=p*F(abs2(T[0]),nrm)
    return ans

def mixed_marginal(A,linear,inputs,test,dim,shift,meas,table):
    # Mix half of each pure local state with its own dephased density.
    blockmask=[((1<<b)-1)<<s for b,s in zip(dim,shift)]
    M=sum(blockmask[j] for j in meas)
    U=distribution(inputs,shift,[i for i in range(len(dim)) if i not in meas])
    nrm=prod(2*sum(map(abs2,inputs[j]))*sum(map(abs2,test[j])) for j in meas)
    def w(j,x,z):
        r=mul(inputs[j][x],conj(inputs[j][z]))
        # Numerator remains Gaussian integral with common denominator per site.
        return sc(mul(r,mul(conj(test[j][x]),test[j][z])),2 if x==z else 1)
    Q={}
    for y,p in U.items():
        u=edge_affine(A,y)&M
        Q[u]=Q.get(u,F(0))+p
    acc=(F(0),F(0))
    if not table:
        vecs=list(product(*(range(1<<dim[j]) for j in meas)))
        for y,p in U.items():
            subtotal=(0,0)
            for a in vecs:
                x=y^sum(u<<shift[j] for j,u in zip(meas,a))
                for b in vecs:
                    z=y^sum(v<<shift[j] for j,v in zip(meas,b))
                    g=(quadratic(A,linear,x)*quadratic(A,linear,z),0)
                    for j,u,v in zip(meas,a,b):
                        g=mul(g,w(j,u,v))
                    subtotal=add(subtotal,g)
            acc=add(acc,sc(subtotal,p))
    else:
        for u,p in Q.items():
            left=M
            T={(0,0):(1,0)}
            for j in meas:
                local=blockmask[j]
                left^=local
                S={}
                for (a,c),v in T.items():
                    for x in range(1<<dim[j]):
                        xx=x<<shift[j]
                        for z in range(1<<dim[j]):
                            zz=z<<shift[j]
                            g=mul(v,w(j,x,z))
                            g=sc(g,quadratic(A,linear^u^(a&local),xx)*
                                   quadratic(A,linear^u^(c&local),zz))
                            sj=((a^edge_affine(A,xx))&left,(c^edge_affine(A,zz))&left)
                            S[sj]=add(S.get(sj,(0,0)),g)
                T=S
            assert list(T)==[(0,0)]
            acc=add(acc,sc(T[(0,0)],p))
    assert acc[1]==0
    return acc[0]/nrm

def affine_relabel(A,l,vec,anchor,n):
    # Directly derive the reduced constant, linear and pair phases without
    # using the tensor contraction machinery, and verify every reduced value.
    r=len(vec); glob=[0]*(1<<r)
    for x in range(1<<r):
        y=anchor
        for j in bits(x): y^=vec[j]
        glob[x]=quadratic(A,l,y)
    e=glob[0]
    ind=sum((glob[1<<j]!=e)<<j for j in range(r))
    rows=[0]*r
    for i in range(r):
        for j in range(i):
            if glob[(1<<i)|(1<<j)]*glob[1<<i]*glob[1<<j]*e==-1:
                rows[i]^=1<<j
                rows[j]^=1<<i
    for t in range(1<<r):
        assert glob[t]==e*quadratic(rows,ind,t)
    return rows,ind

rng=Random(281117)
rankchecks=probchecks=mixedchecks=nonaff=affinechecks=0
for rep in range(132):
    dim=[rng.randrange(1,3) for _ in range(rng.randrange(2,5))]
    n=sum(dim)
    shift=[sum(dim[:i]) for i in range(len(dim))]
    owner=[i for i,b in enumerate(dim) for _ in range(b)]
    b=max(dim)
    A=[0]*n
    for j in range(n):
        for i in range(j):
            if rng.randrange(2):
                A[i]^=1<<j
                A[j]^=1<<i
    l=rng.randrange(1<<n)
    inputs=[]; tests=[]; support=[]
    for i,a in enumerate(dim):
        # Anchor at zero with maximum probability; positive support on a
        # spanning set of difference coordinates, not necessarily affine.
        vv=[(3,1)]
        for x in range(1,1<<a):
            vv.append(rng.choice(((1,0),(0,1),(1,1),(2,-1),(0,0))) if x.bit_count()>1
                      else rng.choice(((1,0),(0,1),(1,1),(2,-1))))
        if sum(abs2(v)>0 for v in vv)==3: nonaff+=1
        inputs.append(vv)
        tests.append([(1,0)]+[rng.choice(((0,1),(1,1),(1,0),(0,0))) for _ in vv[1:]])
    delta=min(F(abs2(v),sum(map(abs2,w))) for w in inputs for v in w if abs2(v))
    affine_relabel(A,l,[1<<i for i in range(n)],rng.randrange(1<<n),n)
    affinechecks+=1
    for j in range(1,len(dim)):
        LA=list(range(j)); RA=list(range(j,len(dim)))
        left=[i for i,v in enumerate(owner) if v in LA]
        right=[i for i,v in enumerate(owner) if v in RA]
        r,s=cofactor_minor(A,left,right,owner)
        assert s*b*b>=r
        P=distribution(inputs,shift,LA)
        Q=distribution(inputs,shift,RA)
        exact=direct_purity(A,P,Q)
        assert exact==four_draw_purity(A,P,Q)
        gamma=8*delta*delta*(1-delta)/2**b
        assert 0<=exact<=(1-gamma)**s
        if b==1:
            assert exact<=(1-8*delta*delta*(1-delta)**2)**r
        rankchecks+=1
    M=[j for j in range(len(dim)) if rng.randrange(2)]
    p=dense_marginal(A,l,inputs,tests,dim,shift,M)
    assert 0<=p<=1 and p==table_marginal(A,l,inputs,tests,dim,shift,M)
    probchecks+=1
    if rep%4==0 and sum(dim[j] for j in M)<=6:
        p=mixed_marginal(A,l,inputs,tests,dim,shift,M,table=False)
        assert 0<=p<=1 and p==mixed_marginal(A,l,inputs,tests,dim,shift,M,table=True)
        mixedchecks+=1

for r in range(1,8):
    delta=F(1,5)
    A=[1<<(r+i) for i in range(r)]+[1<<i for i in range(r)]
    P={x:delta**x.bit_count()*(1-delta)**(r-x.bit_count()) for x in range(1<<r)}
    Q={k<<r:p for k,p in P.items()}
    assert direct_purity(A,P,Q)==(1-8*delta**2*(1-delta)**2)**r

def rank3(A):
    A=[r[:] for r in A]
    pivot=0
    for col in range(len(A)):
        cand=next((i for i in range(pivot,len(A)) if A[i][col]%3),None)
        if cand is None: continue
        A[pivot],A[cand]=A[cand],A[pivot]
        for i in range(pivot+1,len(A)):
            t=A[i][col]*A[pivot][col]%3
            A[i]=[(x-t*y)%3 for x,y in zip(A[i],A[pivot])]
        pivot+=1
    return pivot

ternary=0
for trial in range(42):
    h=1+trial%3
    while True:
        A=[[rng.randrange(3) for _ in range(h)] for _ in range(h)]
        if rank3(A)==h: break
    shift=[rng.randrange(3) for _ in range(h)]
    R=F(rng.randrange(0,13),13)
    lhs=F(0)
    for c in product((0,1),repeat=h):
        nz=sum((t+sum(i*j for i,j in zip(row,c)))%3!=0 for row,t in zip(A,shift))
        lhs+=R**nz
    assert lhs/2**h<=((1+R)/2)**h
    def probs():
        p=[rng.randrange(1,7) for _ in range(3)]
        return [F(x,sum(p)) for x in p]
    P=[probs() for _ in range(h)]
    Q=[probs() for _ in range(h)]
    vals=list(product(range(3),repeat=h))
    px=[prod(P[i][x[i]] for i in range(h)) for x in vals]
    gamma=[(3*sum(p*p for p in v)-1)/2 for v in Q]
    delta=min(min(min(z) for z in P),min(min(z) for z in Q))
    result=F(0)
    for x,p in zip(vals,px):
        for y,q in zip(vals,px):
            z=[(x[i]-y[i])%3 for i in range(h)]
            right=[sum(A[i][j]*z[i] for i in range(h))%3 for j in range(h)]
            result+=p*q*prod(c if u else 1 for c,u in zip(gamma,right))
    assert result<=(1-delta*delta*(1-delta))**h
    ternary+=1

assert nonaff>30 and rankchecks>200
print("PASS",rankchecks,"exact rank/minor/purity checks;",probchecks,"exact product marginals;",
      mixedchecks,"mixed product marginals;",nonaff,"non-affine block supports;",affinechecks,"affine substitutions; seven sharp matching cases;",ternary,"ternary cut checks")
