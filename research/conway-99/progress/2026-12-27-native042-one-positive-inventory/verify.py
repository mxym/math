#!/usr/bin/env python3
"""Finite capacity checks for actual 125 receipts. Python 3.10+ stdlib only."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product,combinations

def sq(t,n):
    q,r=divmod(t,n)
    return n*q*q+r*(2*q+1)

@lru_cache(None)
def residual(m,e,w=(2,3,2,3)):
    if not w:return 0 if not e else 10**18
    return min(sq(m*w[0]-a,5)+a*a+residual(m,e-a,w[1:]) for a in range(e+1))

def margin0(m,e):
    return 13*m*m-residual(m,e)-sq(2*m+e,6)-sq(m-e,33)-8*m*(m-1)

def margin1(m,nn):
    return 13*m*m-sum(sq(m*w,n)for w,n in zip((2,3,2,3,3),tuple(nn)+(7,)))-8*m*(m-1)

def det(M):
    if not M:return 1
    return sum((-1)**i*v*det([r[:i]+r[i+1:]for r in M[1:]])for i,v in enumerate(M[0])if v)

def gram8(inc):
    a=[[8*int(i!=j)for j in range(8)]for i in range(8)]
    for i,j,k in inc:a[i][j]+=k;a[j][i]+=k
    return [[a[i][0]+a[j][0]-a[i][j]for j in range(1,8)]for i in range(1,8)]

def main():
    assert [max(margin0(m,e)for e in range(m+1))for m in (8,9,10)]==[4,0,-6]
    signs=((5,5),(5,6),(6,5))
    caps={}
    for a,b in product(signs,repeat=2):
        n=tuple(a+b)
        # Elimination by subset: the first impossible size is enough.
        h=next(m for m in range(2,12)if margin1(m,n)<0)-1
        caps[a,b]=h
    assert max(caps.values())==8
    assert max(margin1(8,x+y)for x,y in caps)==4
    loc={}
    for sameS,sameF in product((False,True),repeat=2):
        if sameS and sameF:continue
        def opts(same):return ((6,5),(6,5))if same else ((5,5),(5,6))
        xx=[caps[p,q]for p,q in product(opts(sameS),opts(sameF))]
        loc[sameS,sameF]=sum(xx),sum(min(z,7)for z in xx)
    assert max(a for a,b in loc.values())==25 and max(b for a,b in loc.values())==24
    assert [det(gram8(el))%7 for el in [[],[(1,2,2)]]]==[1,2]
    print('PASS b=1: each isolated X root <=36 pairs or <=28 in rank38 without true018; each degree-one X root <=25 (<=24 there).',loc)
    pats=[]
    for bits in product((0,1),repeat=9):
        rows=[sum(bits[3*i:3*i+3])for i in range(3)];co=[sum(bits[i::3])for i in range(3)]
        if max(rows+co)>2:continue
        t=sum(bits);a=bits[0];beta=sum(bits[i]for i in (4,5,7,8))
        q=8-2*t+rows[0]+co[0]
        assert q-(8-t)==a-beta
        if beta<=a:pats.append((t,a,beta))
    assert max(t for t,a,b in pats)==4
    print('PASS all dark nine-cell incidence profiles; on b=0 every common negative has <=4 X-neighbors.')
if __name__=='__main__':main()
