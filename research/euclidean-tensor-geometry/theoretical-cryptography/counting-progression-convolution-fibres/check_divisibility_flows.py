from collections import defaultdict
from functools import lru_cache
from itertools import permutations
from math import factorial, prod
from random import Random

def times(P,Q):
    out=defaultdict(int)
    for x,a in P.items():
        for y,b in Q.items():
            out[x+y]+=a*b
    return dict(out)

def factor_step(C,a,m):
    W=len(C)+a*(m-1); out=[0]*W
    for r in range(min(a,W)):
        val=0
        for j in range(r,W,a):
            if j<len(C):
                val+=C[j]
            if 0<=j-a*m<len(C):
                val-=C[j-a*m]
            out[j]=val
    assert sum(out)==m*sum(C)
    return out

def flow_direct(s,t,restricted=None):
    E=sorted(set(s)|{d for n in t for d in range(1,n+1) if n%d==0})
    d={m:1 for m in t};d.update({m:-1 for m in s})
    out=[tuple(j for j,b in enumerate(E) if a<b and not b%a and
          (restricted is None or b//a in restricted)) for a in E]
    @lru_cache(None)
    def go(i,incoming):
        if i==len(E):
            return {0:1}
        need=incoming[0]-d.get(E[i],0)
        if need<0:
            return {}
        if need==0:
            return go(i+1,incoming[1:])
        if not out[i]:
            return {}
        z=list(incoming[1:]); result=defaultdict(int)
        def push(k,unused):
            if k==len(out[i]):
                if unused==0:
                    for j,v in go(i+1,tuple(z)).items():
                        result[j+need]+=v
                return
            h=out[i][k]-i-1
            for v in range(unused+1):
                z[h]+=v;push(k+1,unused-v);z[h]-=v
        push(0,need)
        return dict(result)
    return go(0,(0,)*len(E))

rng=Random(2271)
B={1:{1:1},2:{1:1,2:2},3:{1:1,2:6,3:6}}
primes=[2,3,5,7,11,13,17,19,23,29]
panels=representations=polynomials=coeffs=0
for n in range(2,5):
    for j in range(14):
        # The fixed cycle gives two perfect matchings (n>=3); optional extra edges
        # are accepted only if they do not introduce a four-cycle.
        G=[{i,(i+1)%n} if n>2 else {i} for i in range(n)]
        for a,b in [(rng.randrange(n),rng.randrange(n)) for _ in range(5)]:
            H=[p.copy() for p in G]; H[a].add(b)
            if max(len(row) for row in H)<=3 and all(len(H[i]&H[j])<2 for i in range(n) for j in range(i)):
                G=H
        PM=[p for p in permutations(range(n)) if all(p[i] in G[i] for i in range(n))]
        assert PM
        S=primes[:n]
        neigh=[[i for i in range(n) if j in G[i]] for j in range(n)]
        T=[primes[n+j]*prod(S[i] for i in Q) for j,Q in enumerate(neigh)]
        assert len(set(S+T))==2*n
        mults={t//s for s in S for t in T if not t%s}
        got=flow_direct(S,T)
        exp={0:len(PM)}
        for Q in neigh:
            exp=times(exp,B[len(Q)])
        assert got==exp
        assert flow_direct(S,T,mults)=={n:len(PM)}
        prime_mults=set(primes[:2*n])
        assert flow_direct(S,T,prime_mults)=={sum(map(len,neigh)):len(PM)*prod(factorial(len(Q)) for Q in neigh)}
        assert min(got)==n and got[n]==len(PM)
        exact=None
        for p in PM:
            arr=[1]
            for i,j in enumerate(p):
                arr=factor_step(arr,S[i],T[j]//S[i])
            if exact is None:
                exact=arr
            assert arr==exact
            polynomials+=1
        panels+=1;representations+=sum(got.values());coeffs+=len(exact)
print("flow panels / representations / direct matching products / total coefficient slots:",panels,representations,polynomials,coeffs)
