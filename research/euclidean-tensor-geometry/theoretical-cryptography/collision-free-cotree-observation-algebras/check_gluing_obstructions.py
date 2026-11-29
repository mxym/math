"""Independent coefficient obstruction, modular fibres, and a completion identity."""
from collections import defaultdict
from itertools import combinations, permutations, product
from functools import lru_cache
from math import prod


def comps(n,d):
    if n==1:
        yield (d,)
    else:
        for k in range(d+1):
            for a in comps(n-1,d-k):
                yield (k,)+a


def plus(*args):
    out=defaultdict(int)
    for p in args:
        for k,x in p.items():
            out[k]+=x
    return {k:x for k,x in out.items() if x}


def scale(x,p):
    return {k:x*y for k,y in p.items() if x*y}


def mul(p,q):
    out=defaultdict(int)
    for a,x in p.items():
        for b,y in q.items():
            out[tuple(i+j for i,j in zip(a,b))]+=x*y
    return {k:z for k,z in out.items() if z}


def term(*v):
    return {v:1}


def pattern(w):
    S=tuple(i for i,k in enumerate(w) if k)
    edges={(1,2),(1,3)}
    return min((tuple(w[a] for a in p),
                tuple(int(tuple(sorted((a,b))) in edges)
                      for a,b in combinations(p,2))) for p in permutations(S))


@lru_cache(None)
def patterns(d):
    a=defaultdict(dict)
    for v in comps(4,d):
        a[pattern(v)][v]=1
    return list(a.values())


POWER=[scale(2,term(0,0,0,0)),term(0,0,1,0)]
for k in range(2,6):
    POWER.append(plus(mul(POWER[-1],term(0,0,1,0)),
                      scale(-1,mul(POWER[-2],term(0,0,0,1)))))


def abcd_to_absu(P):
    z={}
    for (a,b,c,d),x in P.items():
        if c<d:
            assert P[(a,b,d,c)]==x
            continue
        if c==d:
            p=term(a,b,0,c)
        else:
            assert P[(a,b,d,c)]==x
            p=mul(term(a,b,0,d),POWER[c-d])
        z=plus(z,scale(x,p))
    return z


def check(L,a):
    return sum(c*a.get(k,0) for k,c in L.items())


L4={(0,1,3,0):-1,(1,0,3,0):-2,(1,1,2,0):1,
    (2,0,2,0):2,(2,1,1,0):-1,(0,1,1,1):-1,(0,2,0,1):1}
L5={(1,0,4,0):2,(2,0,3,0):-1,(0,3,0,1):1,(1,0,2,1):1,
    (1,2,0,1):-1,(2,0,1,1):-1,(2,1,0,1):1,(0,1,0,2):1}
A={d:[abcd_to_absu(p) for p in patterns(d)] for d in range(1,6)}
J={d:[abcd_to_absu(p) for p in patterns(d) if all(max(v)<=1 for v in p)]
   for d in range(1,5)}
assert [len(A[d]) for d in range(1,6)]==[1,3,6,11,18]
assert [len(J[d]) for d in range(1,5)]==[1,2,3,1]
x=J[1][0]
e,f=J[2]
ten=[mul(mul(x,x),mul(x,x)),mul(mul(x,x),e),mul(mul(x,x),f),
     mul(e,e),mul(e,f),mul(f,f),*map(lambda p:mul(x,p),J[3]),J[4][0]]
assert len(ten)==10 and all(check(L4,p)==0 for p in ten)
assert check(L4,term(0,2,0,1))==1 and term(0,2,0,1) in A[4]
twentynine=[mul(p,q) for i,j in ((1,4),(2,3)) for p in A[i] for q in A[j]]
assert len(twentynine)==29 and all(check(L5,p)==0 for p in twentynine)
assert check(L5,term(0,3,0,1))==1 and term(0,3,0,1) in A[5]
print('Coefficient tests at orders four and five / repeated degree dimensions:',
      len(ten),len(twentynine),[len(A[d]) for d in range(1,6)])

fp=0
nf=[]
for p in (2,3,5,7):
    fibres={}
    reverse={}
    for w in product(range(p),repeat=4):
        sig=tuple(sum(prod(x**k for x,k in zip(w,v)) for v in b)%p
                  for d in range(1,5) for b in patterns(d)
                  if all(max(v)<=1 for v in b))
        pat=pattern(w)
        assert fibres.get(sig,pat)==pat
        fibres[sig]=pat
        assert reverse.get(pat,sig)==sig
        reverse[pat]=sig
        fp+=1
    nf.append(len(fibres))
print('Raw finite-field profiles / isometric-support fibres:',fp,nf)

panels=0
for c in range(1,6):
    for trial in range(25):
        ws=[[((13*j+11*a+a*j*trial+trial*trial) % 13)-6
             for a in range(1,2+((trial+j)%4))] for j in range(c)]
        s=[sum(w) for w in ws]
        u=[sum(prod(x) for x in combinations(w,2)) for w in ws]
        def elem(a,k):return sum(prod(x) for x in combinations(a,k))
        C01=sum(u)
        C11=sum(s[i]*u[j] for i in range(c) for j in range(c) if i!=j)
        C21=sum(s[i]*s[j]*u[k] for i,j in combinations(range(c),2)
                for k in range(c) if k not in (i,j))
        prolong=(elem(s,2)**2-2*elem(s,1)*elem(s,3)+2*elem(s,4)
                 -2*(elem(s,1)*C11-elem(s,2)*C01-C21)+4*elem(u,2))
        assert prolong==sum(sum(x*x for x in ws[i])*sum(y*y for y in ws[j])
                            for i,j in combinations(range(c),2))
        panels+=1
print('Universal two-height signed completion panels:',panels)
