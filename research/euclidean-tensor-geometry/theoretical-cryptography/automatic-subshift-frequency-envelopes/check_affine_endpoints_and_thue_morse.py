#!/usr/bin/env python3
"""Exact endpoint and substitution-density checks independent of factor-equality DFA."""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache

def greedy(T,A,b,small):
    q=len(T)
    # From some accessible SCC-cycle one can still reach a final state.
    Z=set(A)
    while True:
        W=Z|{i for i in range(q) if any(j in Z for j in T[i])}
        if Z==W:break
        Z=W
    W=Z
    while True:
        Z={i for i in W if any(j in W for j in T[i])}
        if W==Z:break
        W=Z
    assert 0 in W
    x=0; seen={}; stem=[]
    order=range(b) if small else range(b-1,-1,-1)
    while x not in seen:
        seen[x]=len(stem)
        d=next(d for d in order if T[x][d] in W)
        stem.append(d);x=T[x][d]
    k=seen[x]
    return sum(F(d,b**(i+1)) for i,d in enumerate(stem[:k]))+sum(F(d,b**(i+1)) for i,d in enumerate(stem[k:]))/b**k/(1-F(1,b**(len(stem)-k)))

def finite(T,A,b,n):
    # Offline integer recursion with no productivity tests.
    D={i:(0,0) for i in A}
    for k in range(n):
        vals={}
        for i,row in enumerate(T):
            opt=[(d*b**k+D[j][0],d*b**k+D[j][1]) for d,j in enumerate(row) if j in D]
            if opt: vals[i]=(min(x for x,y in opt),max(y for x,y in opt))
        D=vals
    return tuple(F(x,b**n) for x in D[0]) if 0 in D else ()

G1=((4,1,2),(1,3,2),(1,2,3),(4,4,4),(4,4,4))
G2=((0,1),(0,3),(4,2),(4,4),(4,4))
lex=0
for T,A,b,bounds in [(G1,{3},3,(F(1,3),F(5,6))),(G2,{3},2,(F(0),F(2,3)))]:
    res=tuple(greedy(T,A,b,flag) for flag in (True,False))
    assert bounds==res,(res,bounds)
    for n in range(8,42):
        got=finite(T,A,b,n)
        if got:
            # Interior endpoint prefix can need up to a bounded (here two digit) append for acceptance.
            assert all(abs(u-v)<=F(b*b,b**n) for u,v in zip(got,bounds))
            lex+=1

def exact_table(T,A,b,small):
    # Length-phase DFA -> affine-power endpoints on refined length residues.
    z=frozenset(A); seen={}; history=[]
    while z not in seen:
        seen[z]=len(history); history.append(z)
        z=frozenset(i for i,row in enumerate(T) if any(j in z for j in row))
    h=seen[z]; P=len(history)-h
    def tail(n):
        return history[n] if n<h else history[h+(n-h)%P]
    def periodic(res):
        return tail(h+(res-h)%P)
    def digits_value(prefix,cycle):
        return sum(F(x,b**(i+1)) for i,x in enumerate(prefix))+sum(F(x,b**(i+1)) for i,x in enumerate(cycle))/b**len(prefix)/(1-F(1,b**len(cycle)))
    out=[]
    digits=list(range(b) if small else range(b-1,-1,-1))
    for mod in range(P):
        if 0 not in periodic(mod): continue
        phase=(0,mod); ii={}; path=[]; ds=[]
        while phase not in ii:
            ii[phase]=len(path); path.append(phase)
            q,r=phase
            move=next(d for d in digits if T[q][d] in periodic(r-1))
            ds.append(move);phase=T[q][move],(r-1)%P
        a=ii[phase]; p=len(path)-a
        assert p%P==0
        alpha=digits_value(ds[:a],ds[a:])
        for residue in range(mod,p,P):
            j=a+((residue-h-a)%p)
            suffix=0; q=path[j][0]
            for n in range(h-1,-1,-1):
                move=next(d for d in digits if T[q][d] in tail(n))
                suffix=suffix*b+move; q=T[q][move]
            assert q in A
            t=ds[j:]+ds[a:j]
            beta=F(suffix)-b**h*digits_value([],t)
            out.append((p,residue,h+a,alpha,beta))
    return out

from random import Random
rng=Random(49980)
systems=[(((x,y),(z,w)),{i for i in range(2) if f>>i&1},2)
         for x,y,z,w in product(range(2),repeat=4) for f in range(1,4)]
for _ in range(50):
    z=rng.randrange(3,8); b=rng.randrange(2,5)
    T=tuple(tuple(rng.randrange(z) for d in range(b)) for i in range(z))
    A={i for i in range(z) if rng.randrange(4)==0}
    systems.append((T,A,b))
fixed=0
for T,A,b in systems:
    lo,hi=(exact_table(T,A,b,small) for small in (True,False))
    cut=max([len(T)**2]+[v[2] for row in [lo,hi] for v in row])
    for n in range(cut,cut+27):
        record=finite(T,A,b,n)
        got=[]
        for row in (lo,hi):
            v=[c+d/F(b**n) for p,s,h,c,d in row if n%p==s]
            assert len(v)<=1
            got.extend(v)
        assert tuple(got)==record, (T,A,b,n,got,record)
        fixed+=1

def subst(w):
    return ''.join(('01','10')[int(x)] for x in w)
@lru_cache(None)
def direct(n):
    t=1;a=0
    while t<n:t*=2;a+=1
    c={};mass={'00':F(1,6),'01':F(1,3),'10':F(1,3),'11':F(1,6)}
    for u,v in mass.items():
        for _ in range(a):u=subst(u)
        for j in range(t):
            w=u[j:j+n]
            c[w]=c.get(w,F(0))+v/t
    assert sum(c.values())==1
    return set(c.values())
@lru_cache(None)
def recurrence(N):
    if N==1:return {F(1,6),F(1,3)}
    if N==2:return {F(1,6)}
    if N==3:return {F(1,12),F(1,6)}
    return {f/2 for f in recurrence(N//2)|recurrence((N+1)//2)}
def formula(N):
    k=N.bit_length()-2
    return {F(1,6*2**k)} if N==2**(k+1) else {F(1,6*2**k),F(1,12*2**k)}
assert direct(1)=={F(1,2)}
for n in range(2,167):
    assert direct(n)==recurrence(n-1)
closed=0
for N in range(2,22000):
    assert recurrence(N)==formula(N)
    closed+=1
for k in range(4,14):
    t=2**k
    assert min(formula(2*t+2))*F(2*t+2,2)==F(1,12)+F(1,12*t)
    assert max(formula(4*t-2))*F(4*t-2,2)==F(1,3)-F(1,6*t)
    assert F(2*t,2)*min(formula(2*t))==F(1,6)
print("regular infinite endpoint lengths / initial factor-frequency sets / recurrences:",lex,165,closed)
print("exact eventually affine-power endpoint checks:",len(systems),fixed)
print("Thue-Morse centered upper / lower density and Hausdorff / radius packing masses:",F(1,3),F(1,12),3,12)
