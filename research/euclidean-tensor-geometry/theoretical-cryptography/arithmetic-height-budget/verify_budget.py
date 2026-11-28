"""Exact rational phase and cost-face formula fixtures."""
from fractions import Fraction as Q
from itertools import product
from math import comb, lcm
from collections import defaultdict

def evalpoly(P,x):
    total=0
    for ex,c in P.items():
        u=Q(c)
        for i,e in enumerate(ex): u*=x[i]**e
        total+=u
    return total
def evalterms(terms,x):
    acc=Q(0)
    for bases,p in terms:
        u=evalpoly(p,x)
        for b,n in zip(bases,x): u*=b**n
        acc+=u
    return acc
def height(x):
    return max(abs(x.numerator),x.denominator)
def baseprime(n):
    out=set(); n=abs(n); p=2
    while p*p<=n:
        while n%p==0:
            out.add(p)
            n//=p
        p+=1
    if n>1: out.add(n)
    return out
def vp(n,p):
    e=0
    while n%p==0:
        n//=p; e+=1
    return e
def absv(x,p):
    if p==0: return abs(x)
    return Q(p)**(vp(x.denominator,p)-vp(abs(x.numerator),p))
def subphase(P,r,q):
    Z=defaultdict(Q)
    for ex,c in P.items():
        for d in product(*(range(i+1) for i in ex)):
            a=Q(c)
            for j,k in enumerate(d): a*=comb(ex[j],k)*r[j]**(ex[j]-k)*q**k
            Z[d]+=a
    return {d:x for d,x in Z.items() if x}
def normalize(terms,w,D):
    # Over Q, only +/-1 are torsion. Taking q=2 throughout is allowed.
    q=2; k=len(w); rows=[]
    for r in product(range(q),repeat=k):
        groups=defaultdict(lambda:defaultdict(Q))
        for bases,P in terms:
            bf=tuple(b**q for b in bases)
            mul=Q(1)
            for j,e in enumerate(r): mul*=bases[j]**e
            for t,c in subphase(P,r,q).items(): groups[bf][t]+=mul*c
        prep=[(b,{t:x for t,x in P.items() if x}) for b,P in groups.items() if any(P.values())]
        rows.append((r,prep,tuple(q*w0 for w0 in w),D+sum(a*b for a,b in zip(w,r))))
    return rows
def rule(rows):
    L=lcm(*(x for _,_,w,_ in rows for x in w)); S={0}
    for _,ts,_,_ in rows:
        for b,_ in ts:
            for y in b: S|=baseprime(y.numerator)|baseprime(y.denominator)
    S=sorted(S)
    choices=[]; G=Q(1)
    for _,ts,w,_ in rows:
        if not ts: continue
        k=len(w)
        actual=ts+[((Q(1),)*k,{(0,)*k:Q(1)})]
        for I in product(range(len(actual)),repeat=len(S)):
            R=[Q(1)]*k
            for v,i in zip(S,I):
                for j in range(k): R[j]*=absv(actual[i][0][j],v)
            score=tuple(R[j]**(L//w[j]) for j in range(k))
            G=max(G,*score)
            choices.append((score,actual[I[0]][1]))
    E=0
    for vals,P in choices:
        J=[j for j,x in enumerate(vals) if x==G]
        if J: E=max(E,max(sum(e[j] for j in J) for e,c in P.items() if c))
    return G,L,E

def terms(*rows):
    return [(tuple(map(Q,b)),P) for b,P in rows]
one={(0,):Q(1)}
plane_one={(0,0):Q(1)}
testdata=[
  (terms(((2,),{(0,):Q(1,2)}),((-2,),{(0,):Q(1,2)}),((Q(1,3),),{(0,):Q(1,2)}),((Q(-1,3),),{(0,):Q(-1,2)})),(1,),Q(3),0),
  (terms(((2,2),{(0,0):1,(0,1):1,(1,0):1,(1,1):1}),((Q(1,3),Q(1,3)),plane_one)),(1,1),Q(6),2),
  (terms(((2,3),{(1,0):1}),((2,5),{(1,0):-1})),(1,50),Q(2),1),
  (terms(((Q(2,3),1),{(3,30):1,(0,0):1}),((1,Q(1,5)),plane_one)),(1,4),Q(3),0),
  (terms(((-1,1),{(3,2):1}),((1,-1),{(4,1):1})),(1,1),Q(1),5),
  (terms(((1,),one),((1,),{(0,):-1})),(4,),Q(1),0),
]
phase_checks=0; D=0
for ts,w,g,e in testdata:
    rows=normalize(ts,w,0)
    G,L,E=rule(rows)
    assert G==g**L and E==e,(G,L,E,g,e)
    for r,t,w2,off in rows:
        for x in product(range(5),repeat=len(w)):
            n=tuple(r[j]+2*x[j] for j in range(len(w)))
            assert off+sum(a*b for a,b in zip(w2,x))==sum(a*b for a,b in zip(w,n))
            assert evalterms(t,x)==evalterms(ts,n)
            phase_checks+=1
    D+=1
budget_checks=0
for N in range(33):
    X=max(height(evalterms(testdata[0][0],(e,))) for e in range(N+1))
    assert (3**max(0,N-2))<=X<=3**N
    Y=0
    for x in range(N+1):
        for y in range(N-x+1):
            value=evalterms(testdata[1][0],(x,y))
            Y=max(Y,height(value))
            budget_checks+=1
    assert Y==6**N*((N+2)**2//4)+1
# An apparently large root is gone at y=0; the fixed transverse specialization y=1 keeps its highest degree.
for n in range(1,31):
    ts=testdata[2][0]
    assert evalterms(ts,(n,0))==0
    assert height(evalterms(ts,(n,1)))==n*2**(n+1)
print("exact rational phase/cost formula models:",D,"; phase specialization checks:",phase_checks)
print("whole-budget and tied-face height points:",budget_checks,"; transverse-cancellation repairs:",30)
