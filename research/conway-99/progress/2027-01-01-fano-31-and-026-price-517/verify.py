"""Class tables for 31 Fano axes; see the accompanying argument and dependencies."""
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
    T=tuple(2*((i-1)*s+b)for i,s,b in zip(J,n,w))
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
    for d in range(k,36):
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
    for n in parts(61,J,[61//j for j in J]):
        a,b,c,d,z=n;D=sum(j*j*s for j,s in zip(J,n));tot=D+36-4*h
        if 367-D-2*h<99+c+d-z or tot<0 or 14*(D-h)-1296<6*c+30*d+72*z:continue
        if a+c+z<9:continue
        E=367-D-2*h
        if 99+2*a+b-d-z+3*(E-99-c-d+z)<4*h:continue
        stat['pop']+=1
        for w in parts(tot,J,[31*s for s in n]):
            w=tuple(w)
            if 4*a+w[0]+2*c+w[2]+w[4]<31:continue
            stat['wt']+=1
            for H in matrices(n,w):
                t=a+c+z
                s=t*(t-8)-sum(sum(r[::2])for r in H[::2])//2
                if s<0 or s%4:continue
                stat['tab']+=1
                if all(admissible(n,i,row)for i,row in enumerate(H)):
                    stat['ok']+=1
                    print('live',n,w,H)
    print('h',h,stat,flush=True)
    assert not stat['ok']
    return stat

if __name__=='__main__':
    assert not search(48)
    assert search(47)==dict(pop=40,wt=394,tab=6)
    def fee(F,h):return 292*(comb(F,2)-h)-18600*F
    bounds=[min(fee(F,min(comb(F,2),5*F//2)) for F in range(31)),fee(31,46),fee(32,32)]
    print('lower bounds',bounds)
    assert min(bounds)==-459712
    lb=1699435+min(bounds)
    lb2=1665582+964+min(bounds)
    assert lb>2399*516 and lb2>2399*503
    other=min(bounds[:2])
    assert 1699435+other>2399*519 and 1665582+other+964>2399*505
    def thresholds(n,m):
        c=(1699435 if n==0 else 1665582)+fee(32,0)+964*n
        return (c-2399*m+291)//292
    assert [thresholds(0,t) for t in (517,518,519)]==[31,22,14]
    for M,e in [(504,[25,28,31]),(505,[17,20,23,26,30])]:
        assert [thresholds(n,M) for n in range(1,len(e)+1)]==e
        assert thresholds(1+len(e),M)>32
    print('PASS',lb,lb2)

