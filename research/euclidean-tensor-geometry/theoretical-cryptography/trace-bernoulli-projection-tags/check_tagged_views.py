"""Trace projection synchronisation with repeated exact odds labels."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

A="abc"
pairs=list(combinations(A,2))
primes=(5,7,11)

def view(w,e):
    return "".join(a for a in w if a in e)
def counts(w):return tuple(w.count(a) for a in A)
def tr(w,D):return counts(w),tuple(view(w,e) for e in D)
def cat(x,y):
    return tuple(a+b for a,b in zip(x[0],y[0])),tuple(a+b for a,b in zip(x[1],y[1]))
def commute(x,y):
    return all(a+b==b+a for a,b in zip(x[1],y[1]))
def tag(c):
    t=1
    for p,e in zip(primes,c):t*=p**e
    return t
def decode(q):
    out=[]
    for p in primes:
        n=0
        while q.numerator%p==0:q/=p;n+=1
        assert q.denominator%p
        out.append(n)
    return tuple(out),q
def poly(S,one,join):
    P={one:F(1)}
    for w,q in S:
        R=dict(P)
        for u,a in P.items():
            z=join(u,w);R[z]=R.get(z,0)+a*q
        P=R
    return P
def orders(V,E):
    out=[]; V=set(V)
    while V:
        x=min(v for v in V if not any((u,v) in E for u in V))
        V.remove(x);out.append(x)
    return out
def annotate(S):
    count=Counter()
    out=[]
    for u,q in S:
        t=(u[0],q); count[t]+=1
        out.append((t,count[t]))
    return out
def graph(S,labs):
    return {(labs[i],labs[j]) for i in range(len(S)) for j in range(i+1,len(S)) if not commute(S[i][0],S[j][0])}

def sync(S,D,rng):
    labs=annotate(S)
    words={a:[""]*len(D) for a in labs}; E=set()
    P=poly(S,tr("",D),cat)
    swaps=0;same=0
    for h,e in enumerate(D):
        seq=[(u[1][h],q*tag(u[0])) for u,q in S if u[1][h]]
        target={}
        for u,x in P.items():
            w=u[1][h];target[w]=target.get(w,0)+x*tag(u[0])
        assert poly(seq,"",lambda a,b:a+b)=={w:x/target[""] for w,x in target.items()}
        for _ in range(len(seq)*10):
            if len(seq)<2:break
            j=rng.randrange(len(seq)-1)
            x,y=seq[j:j+2]
            if x[0]+y[0]==y[0]+x[0]:
                same+=x==y;swaps+=1
                seq[j:j+2]=y,x
        count=Counter(); sub=[]
        for w,Q in seq:
            t=decode(Q);count[t]+=1
            a=(t,count[t]);assert a in words
            words[a][h]=w; sub.append((a,w))
        for i,(a,w) in enumerate(sub):
            for b,v in sub[i+1:]:
                if w+v!=v+w:E.add((a,b))
    assert E==graph(S,labs)
    recovered={a:(a[0][0],tuple(v)) for a,v in words.items()}
    assert recovered==dict(zip(labs,[u for u,q in S]))
    Q=poly([(recovered[a],a[0][1]) for a in orders(labs,E)],tr("",D),cat)
    assert Q==P
    return swaps,same,len(E)

T=["".join(w) for k in (1,2,3) for w in product(A,repeat=k)]
rng=Random(1809)
tests=0; swaps=0; same=0; edges=0; repeats=0
for mask in range(8):
    D=[e for i,e in enumerate(pairs) if mask>>i&1]
    candidates=list({tr(w,D) for w in T})
    candidates.sort()
    for z in range(150):
        U=tr(rng.choice(T),D)
        S=[(rng.choice(candidates),rng.choice([F(1),F(2),F(3,2),F(4,9)])) for _ in range(rng.randrange(1,7))]
        if z%3==0:S=[(U,F(4,9))]+S+[(U,F(4,9))]
        a,b,c=sync(S,D,rng);tests+=1;swaps+=a;same+=b;edges+=c
        repeats+=len({x[0] for x in annotate(S)})<len(S)
    # Explicit repeated annotation, only some projections can distinguish:
    S=[(tr(w,D),F(3,2)) for w in ("cab","acb","bca","abc")]
    a,b,c=sync(S,D,rng);tests+=1;swaps+=a;same+=b;edges+=c;repeats+=1

# Full polynomial collisions are compared to the dependence order; this
# checker enumerates the input lists rather than using the recovery algorithm.
lists=0; collisions=0
for mask in (0,1,3,7):
    D=[e for i,e in enumerate(pairs) if mask>>i&1]
    W=sorted({tr(w,D) for w in T if len(w)<=2})
    Fset=list(product(W,[F(1),F(2)]))
    seen={}
    for S in product(Fset,repeat=3):
        P=tuple(sorted(poly(S,tr("",D),cat).items()))
        labs=annotate(S)
        sig=tuple(sorted(zip(labs,(u for u,q in S)))),tuple(sorted(graph(S,labs)))
        if P in seen:
            assert seen[P]==sig;collisions+=1
        else:seen[P]=sig
        lists+=1
print("tagged views / repeated-label panels / commuting swaps / identical-label swaps / recovered edges:",tests,repeats,swaps,same,edges)
print("ordered trace lists / exact polynomial collisions:",lists,collisions)
