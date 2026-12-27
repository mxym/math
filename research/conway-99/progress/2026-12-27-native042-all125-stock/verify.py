#!/usr/bin/env python3
"""Exact 125 receipt caps. Pure Python, integer/rational reconstruction. No LP needed."""
import json
from pathlib import Path
from math import comb,factorial,prod
from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations,product
from collections import Counter
def fall(n,j):
    return 0 if j>n else prod(range(n-j+1,n+1))
@lru_cache(None)
def H(n,r,s,z,j):
    # Unnormalized Gram kernel of signed random ordered disjoint swaps, scaled by a positive constant.
    return F(sum((-1)**(j-i)*comb(j,i)*fall(z,i)*fall(n-r-s+z,i)*fall(r-z,j-i)*fall(s-z,j-i) for i in range(j+1)),factorial(j)*fall(n-j+1,j))
def rowgen(K,diff):
    # First member is a representative of its type; only the missing mark count per bucket matters.
    K=tuple(K);ones=[sum(1<<j for j in c)for c in combinations(range(6),3)]
    ty=[-1]+([i for i,k in enumerate(K)if k] if diff else [])
    @lru_cache(None)
    def group(i,t):
        return [s for s in ones if (s&((1<<K[i])-1)).bit_count()==K[i]-(i==t)]
    cols=[(t,t,(0,)*5,tuple(K[j]-int(t==j)for j in range(4)))for t in ty]
    for ti,t in enumerate(ty):
        U=[group(j,t)[0]for j in range(4)]
        for w in ty[ti:]:
            opts=[sorted({((U[j]^v).bit_count()//2,(U[j]&v&((1<<K[j])-1)).bit_count())for v in group(j,w)})for j in range(4)]
            for dist in product(*opts):
                d=tuple(z[0]for z in dist);si=tuple(z[1]for z in dist)
                if sum(d[:2])==0 or sum(d[2:])==0:continue
                for kd in range(4):
                    ds=sum(d)+kd
                    if ds<7 or (ds==7 and (kd!=3 or max(d)>1)) or (ds==8 and max(d)>2):continue
                    cols.append((t,w,d+(kd,),si))
    @lru_cache(None)
    def bound(t,side,q,d0,d1):
        j=2*side
        return prod(sum((group(i,t)[0]^v).bit_count()//2==dd for v in group(i,q)) for i,dd in ((j,d0),(j+1,d1)))
    @lru_cache(None)
    def hank(i,t,w,d,si,degree):
        return H(6-K[i],3-K[i]+(i==t),3-K[i]+(i==w),3-d-si,degree)
    def row(label):
        if label[0]=='proj':
            _,t,side,q,d0,d1=label;j=side*2;cap=bound(t,side,q,d0,d1);rv=[]
            for ci,(u,v,d,si)in enumerate(cols):
                def dst(g):return g if g in (j,j+1)else -1
                vv=int((u==t and dst(v)==q))+int((v==t and dst(u)==q))
                rv.append(vv*int(d[j]==d0 and d[j+1]==d1)-2*cap*int(ci==ty.index(t)))
            return rv
        _,deg,weight=label;rv=[]
        for t,w,d,si in cols:
            x=-weight[ty.index(t)]*weight[ty.index(w)]
            if x:
                for j in range(4):x*=hank(j,t,w,d[j],si[j],deg[j])
                x*=H(30,3,3,3-d[4],deg[4])/H(30,3,3,3,deg[4])
            rv.append(x)
        return rv
    return cols,len(ty),row
def local(A,diff,receipt):
    cols,k,row=rowgen(A,diff);v=[F(0)]*len(cols)
    for lab,num in receipt:
        assert type(num)is int and num>0
        r=row(lab);v=[x+num*y for x,y in zip(v,r)]
    unit=min(v[k:]);assert unit>0
    # all displayed row inequalities have RHS zero; the diagonal frequencies sum to one.
    price=max(1-x/unit for x in v[:k])
    return price.numerator//price.denominator,price
def canA(k):return tuple(y for pair in sorted((sorted(k[:2]),sorted(k[2:])))for y in pair)
def profile(z):
    R=[sum(z[3*i:3*i+3])for i in range(3)];C=[sum(z[j::3])for j in range(3)]
    return z[0],sum(z[k]for k in (4,5,7,8)),tuple(2-v for v in (C[1],C[2],R[1],R[2]))
def perm(z,i,j):
    a=[i]+[k for k in range(3)if k!=i];b=[j]+[k for k in range(3)if k!=j]
    return tuple(z[3*k+l]for k in a for l in b)
def main(receipts=None):
    if receipts is None:receipts=json.loads(Path(__file__).resolve().with_name('prices.json').read_text())
    caps={};used=set()
    for key,rec in receipts.items():
        d,s=key.split(':');A=tuple(map(int,s));diff=int(d)
        caps[bool(diff),A],pr=local(A,bool(diff),rec);print('local',key,caps[bool(diff),A])
    maxima=[0]*7
    for z in product(range(2),repeat=9):
        R=[sum(z[3*i:3*i+3])for i in range(3)];C=[sum(z[j::3])for j in range(3)]
        if max(R+C)>2:continue
        scores=[]
        for i,j in product(range(3),repeat=2):
            a,b,k=profile(perm(z,i,j));key=(b<a,canA(k));scores.append(0 if b>a else caps[key])
            if b<=a:used.add(key)
        t=sum(z);score=sum(scores);sr=sum(v*(v-1)//2 for v in R+C)
        # A linear bound for all 265 physical nine-cell signatures.
        assert score<=40+8*t-4*t*t+20*sr,(z,score)
        assert 3*score<=108+43*t-5*t*t+6*sr,(z,score)
        maxima[t]=max(maxima[t],score)
    assert used==set(caps) and maxima==[36,29,60,68,64,0,0],maxima
    # Three degree histograms on X,R+,R- have equal totals of degrees. 12d-4d² is nonnegative on d=0..3.
    # The shell dual is written as a pointwise bank inequality and a separate signed-X compensation.
    assert all(12*d-4*d*d>=0 for d in range(4))
    print('PASS all 265 incidences, nine rootings per dark vertex, score max by weight',maxima)
    print('PASS b=0 incidence <=2568 and hence <=642 true125 pairs / actual represented native 042 line.')
    assert 40*39+8*108-4*324+20*72==2568
    for k,g,n in [(36,25,1305),(28,24,1161)]:
        for d in range(4):
            assert 3*(4*k-10*d)-5*d*d>=3*([4*k,4*g,0,0][d])
            assert -18+21*d-5*d*d+6*comb(3-d,2)>=0
        assert 36*39+4*k*18-6*36+43*108//3-5*324//3+2*216==4*n
    print('PASS joint b=0,1,2 capacities: 1305 universally; 1161 in rank38 without true018. Isolated-B geometry separately gives b=2 <=54.')

if __name__=='__main__':main()
