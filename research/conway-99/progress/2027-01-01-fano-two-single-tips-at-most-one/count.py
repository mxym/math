"""Conditional on the two-single, two-strong exclusion checked by verify.py."""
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
        if 99+2*a+b-d-z+3*(E-99-c-d+z)<4*h:continue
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
    assert not stat['ok']
    assert (stat['pop'],stat['wt'],stat['tab'])=={33:(13,85,29),34:(0,0,0)}[h]

from itertools import permutations,product
from math import comb
from itertools import combinations
P=list(combinations(range(5),2))
R=Counter()
for m in product((0,1,2),repeat=10):
    if m.count(2)!=2 or sum(m)!=9:continue
    if any(sum(x for x,e in zip(m,P) if i in e)>4 for i in range(5)):continue
    f=dict(zip(P,m))
    r=min(tuple(f[tuple(sorted((p[i],p[j])))]for i,j in P)for p in permutations(range(5)))
    R[r]+=1
print('orbits',len(R),sorted(R.values()))
assert len(R)==5
search(34)
search(33)
print('PASS: conditional on the local exclusion, neither aggregate layer survives.')

