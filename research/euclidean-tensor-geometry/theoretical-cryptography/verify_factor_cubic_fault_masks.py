#!/usr/bin/env python3
"""Exact local and finite circuit checks for the cubic Fourier-mask route."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

assert __debug__

def entry(circuit,n,x):
    y=[0]*n
    s=j=0
    for g,*ls in circuit:
        a=ls[0]
        if g=="H":
            t=(x>>j)&1
            s^=y[a]&t
            y[a]=t
            j+=1
        elif g=="X": y[a]^=1
        elif g=="C": y[ls[1]]^=y[a]
        else:
            t=1
            for l in ls: t&=y[l]
            s^=t
    return sum(t<<i for i,t in enumerate(y)),s

def synth(values,h,degree):
    out=set()
    for k in range(degree+1):
        for js in combinations(range(h),k):
            v=sum(1<<j for j in js)
            z=0
            for ss in product([0,1],repeat=k):
                z^=values[sum((ss[i]<<j) for i,j in enumerate(js))]
            if z: out.add(v)
    return out

def qeval(F,d):
    return sum(q&d==q for q in F)&1

def qbias(q,h):
    """Elimination through average over a paired quadratic edge."""
    q=set(q)
    val=Q(1)
    while (e:=next((m for m in q if m.bit_count()==2),None)) is not None:
        i=e&-e;j=e^i
        A={a^i for a in q if a&i and not a&j}
        B={b^j for b in q if b&j and not b&i}
        T={c for c in q if not c&e}
        for a in A:
            for b in B: T.symmetric_difference_update({a|b})
        q=T; val/=2
    return Q(0) if any(q-{0}) else (-1)**(0 in q)*val

def connected(J,adj,root):
    seen={root}
    stack=[root]
    while stack:
        for u in adj[stack.pop()]:
            if u in J and u not in seen: seen.add(u);stack.append(u)
    return J<=seen

def components(F,L,h,read):
    G=[{i} for i in range(h)]
    for q in F|set(L):
        s={i for i in range(h) if q>>i&1}
        for i in s:G[i]|=s
    A=[set.union(*(G[j] for j in G[i])) for i in range(h)]+[set()]
    for i in range(h):
        if any(read>>j&1 for j in G[i]):A[-1].add(i);A[i].add(h)
    return A

rng=Random(704067123)
count=checked=nonzero=0
for case in range(180):
    n=rng.randint(1,5)
    circuit=[]
    for j in range(rng.randint(5,20)):
        gate=rng.choice(["H","H","H","Z","X","C","CZ","CCZ"])
        w={"H":1,"Z":1,"X":1,"C":2,"CZ":2,"CCZ":3}[gate]
        if w<=n:circuit.append((gate,*rng.sample(range(n),w)))
    h=sum(g=="H" for g,*_ in circuit)
    if h>8:continue
    N=1<<h
    tab=[entry(circuit,n,x) for x in range(N)]
    F=synth([s for _,s in tab],h,3)
    assert all(qeval(F,x)==s for x,(_,s) in enumerate(tab))
    L=[sum((1<<i) for i in range(h) if ((tab[1<<i][0]^tab[0][0])>>j)&1) for j in range(n)]
    assert all(y==(tab[0][0]^sum((1<<j) for j,p in enumerate(L) if (p&x).bit_count()&1)) for x,(y,_) in enumerate(tab))
    j=rng.randrange(n)
    A=components(F,L,h,L[j])
    f=[]; ident=[]
    for z in range(N):
        d=defaultdict(int)
        for x,(y,s) in enumerate(tab):d[y]+=(-1)**(s^((x&z).bit_count()&1))
        f.append(sum((-1)**((y>>j)&1)*a*a for y,a in d.items()))
        ident.append(sum(a*a for a in d.values()))
    assert set(ident)=={N}
    coeff=[]
    for d in range(N):
        if any((l&d).bit_count()&1 for l in L): p=Q(0)
        else:
            qvals=[s^tab[x^d][1]^((y>>j)&1) for x,(y,s) in enumerate(tab)]
            qr=synth(qvals,h,2)
            assert all(qeval(qr,x)==s for x,s in enumerate(qvals))
            p=qbias(qr,h)
            assert p==Q(sum((-1)**a for a in qvals),N)
        ind=Q(sum(a*(-1)**((i&d).bit_count()&1) for i,a in enumerate(f)),N*N)
        assert p==ind
        coeff.append(p)
        checked+=1
        if not p:continue
        nonzero+=1
        assert connected({i for i in range(h) if d>>i&1},A,h)
    assert sum(a*a for a in coeff)<=1
    eta=Q(rng.randrange(7),7)
    direct=sum(Q(a,N)*((1+eta)/2)**(h-z.bit_count())*((1-eta)/2)**z.bit_count() for z,a in enumerate(f))
    assert sum(a*eta**d.bit_count() for d,a in enumerate(coeff))==direct
    count+=1
print(count,"circuits,",checked,"exact Walsh and Gaussian coefficients,",nonzero,"rooted supports")

# Distillation: real signed amplitudes, common power-of-two normalization
# is irrelevant to column identity on each input sign assignment.
def apply(st,g,ls):
    out=defaultdict(int)
    a=ls[0]
    for x,v in st.items():
        if g=="H":
            y=x&~(1<<a)
            out[y]+=v
            out[y|(1<<a)]+=v*(-1)**((x>>a)&1)
        elif g=="C":
            y=x^(((x>>a)&1)<<ls[1]);out[y]+=v
        elif g=="err":out[x]+=v*(-1)**((x>>a)&1)
        else:out[x]+=v*(-1)**all(x>>j&1 for j in ls)
    return {x:v for x,v in out.items() if v}
for xs in product([0,1],repeat=3):
    r,u,v=xs
    st={x:(-1)**sum((x>>j&1)*xs[j] for j in range(3)) for x in range(8)}
    st=apply(st,"C",[1,0]);st=apply(st,"C",[2,0])
    st=apply(st,"H",[1]);st=apply(st,"H",[2])
    for errs in product([0,1],repeat=2):
        a=st.copy()
        for i,e in enumerate(errs,1):
            if e:a=apply(a,"err",[i])
        a=apply(a,"CCZ",[0,1,2])
        ref=((r^u)<<1)|((r^v)<<2)
        assert set(a)=={ref,ref|1} and a[ref|1]==a[ref]*(-1)**(sum(xs)>=2)
for p in [Q(1,4), Q(49,100), Q(1,9), Q(999,2000)]:
    expect=sum(p**sum(x)*(1-p)**(3-sum(x)) for x in product([0,1],repeat=3) if sum(x)>=2)
    assert expect==3*p*p-2*p*p*p and expect<p
    i=0
    while p>Q(1,4):
        p=3*p*p-2*p*p*p;i+=1
        assert i<80
        p=p.limit_denominator(2**80)
print("32 physical majority sectors, four exact majority polynomials")

# Teleportation using a mixed eigen-sign resource, including each measurement
# phase fault. Check the channel on the two basis columns and both outcomes;
# common normalization-independent signs must be independent of data input.
for e,m,z in product([0,1],repeat=3):
    coeff=[]
    for b in [0,1]:
        a={b:1,b|2:(-1)**e}
        a=apply(a,"CZ",[0,1]);a=apply(a,"H",[0])
        if z:a=apply(a,"err",[0])
        a=apply(a,"C",[0,1])
        col=[a[m],a[m|2]]
        assert col[1]==col[0]*(-1)**(e^b)
        coeff.append(col[0])
    assert coeff[0]==coeff[1]
print("16 noisy-H teleport columns PASS")
