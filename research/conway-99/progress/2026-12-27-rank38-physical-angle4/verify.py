#!/usr/bin/env python3
"""Rank 38: one unoriented physical Fano, all unoriented signed 016s. No solver."""
from itertools import combinations
from collections import Counter
from functools import lru_cache
from fractions import Fraction as Q

# 0,1: Fano shores. 2: its 15-point blind set. 3: its 70 other exterior points.
W = {'3:0222': 160, '3:0223': 83, '3:0233': 6, '3:0333': 10, '3:2223': 132, '3:2233': 60, '3:2333': 28, '3:3333': 40, '3:0122': 118, '3:0123': 41, '3:0133': 152}
T = {(j,t):v for j,t,v in [(2, (1, 23, 23), 59), (2, (23, 23, 23), 60), (2, (23, 23, 32), 24), (2, (23, 23, 33), 24), (2, (23, 32, 32), 6), (2, (23, 32, 33), 6), (2, (23, 33, 33), 6), (2, (32, 32, 32), 10), (2, (32, 32, 33), 10), (2, (32, 33, 33), 10), (2, (33, 33, 33), 10), (2, (10, 23, 23), 59), (3, (3, 23, 23), 59), (3, (13, 23, 23), 59), (3, (3, 13, 32), 76), (3, (3, 13, 33), 76), (3, (23, 23, 31), 24), (3, (23, 31, 32), 6), (3, (23, 31, 33), 6), (3, (31, 32, 32), 10), (3, (31, 32, 33), 10), (3, (31, 33, 33), 10), (3, (23, 23, 23), 60), (3, (23, 23, 32), 24), (3, (23, 23, 33), 24), (3, (23, 32, 32), 6), (3, (23, 32, 33), 6), (3, (23, 33, 33), 6), (3, (32, 32, 32), 10), (3, (32, 32, 33), 10), (3, (32, 33, 33), 10), (3, (23, 23, 30), 24), (3, (23, 30, 32), 6), (3, (23, 30, 33), 6), (3, (30, 32, 32), 10), (3, (30, 32, 33), 10), (3, (30, 33, 33), 10), (3, (23, 30, 31), 6), (3, (30, 31, 32), 10), (3, (30, 31, 33), 10)]}
def weight(g,neighbors):
    h = sorted(neighbors)
    def code(x,l): return str(x)+':'+''.join(str(v) for v in sorted(l))
    flip=(1,0,2,3)
    return W.get(min(code(g,h),code(flip[g],[flip[v] for v in h])),0)

# Every actual rooted quartet chooses four different spokes of the seven matched pairs.
# A transversal triple of literal tips at one physical vertex is in at most one 016 (rank 38).
stars=[
 (0,((1,3),)*4+((3,3),)*3,14),
 (2,((3,3),)*7,15),
 (3,((0,1),)+((2,3),)*3+((3,3),)*3,28),
 (3,((0,3),(1,3))+((2,3),)*3+((3,3),)*2,42)]
def star_tax():
    cost=0; quad_count=0; triple_count=0
    for j,(g,spokes,pop) in enumerate(stars):
        # First role also represents g=1 by shore exchange. All its weights vanish.
        ds=[e for b in spokes for e in b]; code=[10*v+ds[i^1] for i,v in enumerate(ds)]
        def tau(t):return T.get((j,tuple(sorted(code[i] for i in t))),0)
        for t in combinations(range(14),3):
            if len({i//2 for i in t})==3:cost+=pop*tau(t);triple_count+=1
        for q in combinations(range(14),4):
            if len({i//2 for i in q})!=4:continue
            assert sum(tau(t) for t in combinations(q,3)) >= weight(g,[ds[i] for i in q])
            quad_count+=1
    assert (cost,quad_count,triple_count)==(165900,2240,1120)
    return cost

# Every 016 has this signed C8-deck core, up to relabeling. Rows are one shore.
R=(53,77,83,106,154,166,169,212); n=16; ALL=(1<<16)-1
A=tuple(v<<8 for v in R)+tuple(sum(((v>>j)&1)<<i for i,v in enumerate(R)) for j in range(8))
def ids(m):
    while m:b=m&-m;yield b.bit_length()-1;m^=b
assert all(a.bit_count()==4 for a in A)
assert all(A[i]>>j&1==A[j]>>i&1 for i in range(16) for j in range(16))
nb=[0]*(ALL+1); ind=bytearray(ALL+1);ind[0]=1
for m in range(1,ALL+1):
    b=m&-m;i=b.bit_length()-1;r=m^b;nb[m]=nb[r]|A[i];ind[m]=int(ind[r] and not (A[i]&r))
def mass(m):return (m&255).bit_count()-(m>>8).bit_count()
I=[m for m in range(ALL+1) if ind[m] and m.bit_count()<=7]
def core_weights():
    minima={};counts=Counter();features=set()
    for h,x in enumerate(I):
        for y in I[h:]:
            if x&y:continue
            f=x|y;s=mass(f);a=abs(mass(x)-mass(y));k=(f.bit_count()-a)//2
            if abs(s)>1 or a>6 or a==5 or (a>=3 and k):continue
            if any((A[i]&x).bit_count()>1 or (A[i]&y).bit_count()>1 for i in ids(ALL^f)):continue
            free=ALL&~(f|nb[f]);w=free
            while True:
                if ind[w] and mass(w)==3*s and all((A[i]&w).bit_count()<=3 for i in ids(ALL^(w|f))):
                    colors=tuple(0 if x>>i&1 else 1 if y>>i&1 else 2 if w>>i&1 else 3 for i in range(16))
                    b=tuple(sorted(weight(colors[i],[colors[j] for j in ids(A[i])]) for i in range(16)))
                    v=sum(b)+396*(a==4)
                    key=a,k;counts[key]+=1;minima[key]=min(minima.get(key,999999),v);features.add((a,k,b))
                if not w:break
                w=(w-1)&free
    expected={(0,0):464,(1,0):464,(0,1):176,(2,0):176,(1,1):464,(3,0):464,(2,1):464,(4,0):464,(6,0):100,(0,2):352,(2,2):668}
    assert minima==expected and sum(counts.values())==2057
    for ak,v in minima.items():
        surcharge={(0,1):288,(2,0):288,(0,2):112,(6,0):364,(2,2):-204}.get(ak,0)
        assert v+surcharge>=464
    print('core colorings:',sum(counts.values()),'minima:',sorted(minima.items()))
    return counts

if __name__=='__main__':
    C=star_tax(); core_weights()
    for d,l,u in [(366,7,13),(366,8,18),(367,4,8),(367,5,17),(367,6,26),(367,7,32),(367,8,36)]:
        a=Q(464*d-C,396);a_min=-(-a.numerator//a.denominator)
        assert l*a_min>u
        print('D,L=',d,l,'per-Fano >=',a,'integer >=',a_min,'global >=',l*a_min,'vs previously certified <=',u)
    print('PASS: 165900 triple tax; all local inequalities integral.')
