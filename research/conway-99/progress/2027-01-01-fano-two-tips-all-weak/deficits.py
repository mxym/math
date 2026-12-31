"""Conditional on the two-single, one-strong exclusion checked by verify.py."""
if not __debug__:raise RuntimeError("enable assertions")
from math import comb
from collections import Counter
from functools import lru_cache

def parts(t,weights,caps):
    if not weights:
        if t==0:yield ()
        return
    a=weights[0]
    for j in range(min(t//a,caps[0])+1):
        for r in parts(t-j*a,weights[1:],caps[1:]):
            yield (j,)+r

def convex(n,t):
    if not n:return 0 if t==0 else 10**8
    q,r=divmod(t,n)
    return n*comb(q,2)+q*r

J=tuple(range(1,6))
def matrices(n,w):
    H=[[0]*5 for i in J]
    T=tuple(2*((i-2)*s+b)for i,s,b in zip(J,n,w))
    def recurse(k,t):
        if k<0:
            yield tuple(map(tuple,H))
            return
        caps=tuple(n[i]*n[k]for i in range(k))+(comb(n[k],2),)
        for row in parts(t[k],J[:k]+(2*(k+1),),caps):
            nxt=tuple(t[i]-(k+1)*row[i] for i in range(k))
            if any(x<0 for x in nxt):continue
            for i in range(k):H[i][k]=H[k][i]=row[i]
            H[k][k]=row[k]*2
            col=H[k];external=14*n[k]-sum(col)
            if external<0:continue
            if sum(convex(r,s)for r,s in zip(n,col))+convex(99-sum(n),external)>2*comb(n[k],2)-row[k]:continue
            yield from recurse(k-1,nxt)
    yield from recurse(4,T)
def admissible(n,k,row):
    if not n[k]:return not any(row)
    caps=tuple(min(row[i],n[i]-(i==k))for i in range(5))
    pats=[]
    for d in range(max(0,k-1),36):
        for u in parts(2*d,J,caps):
            if sum(u)<=14:pats.append(u)
    @lru_cache(None)
    def go(a,t,lo):
        if not a:return not any(t)
        for i in range(lo,len(pats)):
            if all(x<=y for x,y in zip(pats[i],t)):
                if go(a-1,tuple(y-x for x,y in zip(pats[i],t)),i):return True
        return False
    return go(n[k],row,0)
def search(h):
    stat=Counter()
    for n in parts(47,J,[47//j for j in J]):
        a,b,c,d,z=n;D=sum(j*j*s for j,s in zip(J,n));tot=D-11-4*h
        if 331-D-2*h<99+c+d-z or 2*(tot-a)<5*z or 14*(D-h)-1090<6*c+30*d+72*z:continue
        if a+c+z<9:continue
        E=331-D-2*h
        if 3*a+2*b+c+4*(E-99-c-d+z)<4*h:continue
        stat['pop']+=1
        for w in parts(tot-a,J,[32*s for s in n]):
            w=(a+w[0],)+w[1:]
            if 4*a+w[0]+2*c+w[2]+w[4]<32:continue
            stat['wt']+=1
            for H in matrices(n,w):
                t=a+c+z
                s=t*(t-8)-sum(sum(r[::2])for r in H[::2])//2
                if s<0 or s%4:continue
                stat['tab']+=1
                if all(admissible(n,i,row)for i,row in enumerate(H)):
                    stat['ok']+=1
                    print('live',n,w,H)
    print('h',h,stat)

    return stat

# Independent labelled enumeration of the possible overlap matrices.
from itertools import combinations, permutations, product
pairs=list(combinations(range(5),2))
orbits=Counter()
for L in product(range(3),repeat=10):
    if sum(L)!=9 or L.count(2)!=1:continue
    if any(sum(x for p,x in zip(pairs,L) if i in p)>4 for i in range(5)):continue
    d=dict(zip(pairs,L))
    code=min(tuple(d[tuple(sorted((p[i],p[j])))]for i,j in pairs) for p in permutations(range(5)))
    orbits[code]+=1
assert len(orbits)==2
print('labelled orbit sizes',sorted(orbits.values()))
assert not search(32)
assert search(31)==dict(pop=3,wt=28,tab=4)
assert search(30)==dict(pop=76,wt=794,tab=150,ok=6)
fee=292*(comb(32,2)-30)-18600*32
assert fee==-459128 and 1749321+fee+964>538*2399
print('PASS: h<=30, T+13N>=539 conditional on the one-strong pencil test.')

