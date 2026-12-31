"""Enumerate necessary weighted deficit tables for 32 axes, 34 strong pairs."""
from math import comb
if not __debug__:raise RuntimeError("enable assertions")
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
def search():
    stat=Counter()
    for n in parts(47,J,[47//j for j in J]):
        a,b,c,d,z=n;D=sum(j*j*s for j,s in zip(J,n));tot=D-147
        if 331-D-68<99+c+d-z or 2*(tot-a)<5*z or 14*(D-34)-1090<6*c+30*d+72*z:continue
        if a+c+z<9:continue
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
                    assert n==(5,7,0,2,4) and w==(18,0,0,0,0)
                    assert H==((6,0,0,0,4),(0,0,0,0,0),(0,0,0,0,0),(0,0,0,2,0),(4,0,0,0,4))
                    print('necessary',n,w,H)
    print(stat)
    assert stat==dict(pop=44,wt=237,tab=75,ok=1)
search()
# Independent local count using all 3^10 assignments of pair multiplicities.
from itertools import combinations,permutations,product
P=list(combinations(range(5),2))
orbit={}
for m in product(range(3),repeat=10):
    if sum(m)!=9 or m.count(2)<3:continue
    if any(sum(x for x,e in zip(m,P)if i in e)>4 for i in range(5)):continue
    d=dict(zip(P,m))
    key=min(tuple(d[tuple(sorted((pi[i],pi[j])))] for i,j in P)for pi in permutations(range(5)))
    orbit.setdefault(m.count(2),Counter())[key]+=1
print('labelled assignment orbit sizes:',{q:sorted(t.values()) for q,t in orbit.items()})
assert {q:len(t) for q,t in orbit.items()}=={3:4,4:1}
assert 4*34-(81+3+5*3+7*2)==23
print('PASS: one necessary defect table; at least 23 two-single sites with two strong pairs.')

