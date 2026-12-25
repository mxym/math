"""Exact arithmetic. No external packages/data; cf. accompanying proof."""
from fractions import Fraction as F
from itertools import combinations,combinations_with_replacement
from math import comb
from collections import Counter

# Nondegenerate q-block eigenrank for a GQ(2,t); two-distance absolute bound.
good=[]
for t in range(1,11):
    d=8-F(12,t+2)
    if d.denominator==1 and 3+6*t<=d*(d+3)//2:good.append(t)
assert good==[1,2,4]
def ovcap(t):
    m=1+2*t
    dproj=F(16,30)+(m*F(28,3)**2+2*m*F(14,3)**2)/(14*(t+2))
    return dproj,14//(dproj-8)
assert ovcap(1)==(F(148,15),7) and ovcap(2)==(F(61,5),3)

# In GQ(2,2), if ANY ovoid O exists, its 5 u-vectors form a basis.
# Every other point has three low neighbours in O. Rebuild all fifteen.
grams=[]
for i in range(5):
    grams.append([F(56 if i==j else 14,3) for j in range(5)])
for tr in combinations(range(5),3):
    grams.append([F(-28 if i in tr else 14,3) for i in range(5)])
# O Gram=14(I+J/3), inverse=(I-J/8)/14.
def pair(x,y):return (sum(a*b for a,b in zip(x,y))-sum(x)*sum(y)/8)/14
Q=[[pair(x,y) for y in grams]for x in grams]
assert {Q[i][j]for i in range(15)for j in range(i)}=={F(-28,3),F(14,3)}
assert {Q[i][i]for i in range(15)}=={F(56,3)}
ovo=[o for o in combinations(range(15),5) if all(Q[i][j]==F(14,3)for i,j in combinations(o,2))]
assert len(ovo)==6 and all(len(set(o)&set(v))==1 for o,v in combinations(ovo,2))
# GQ(2,1) ovoids are six permutation matrices with 3 per parity.
from itertools import permutations
per=list(permutations(range(3)))
def parity(p):return sum(x>y for x,y in combinations(p,2))%2
assert Counter(map(parity,per))=={0:3,1:3}
assert all(any(a==b for a,b in zip(p,s))==(parity(p)!=parity(s))for p,s in combinations(per,2))
# In a four-pair windmill none of the 16 selectors can coexist with its
# Hamming-distance-three mate, by toggling first three positions.
assert len({tuple(sorted((s,s^7)))for s in range(16)})==8
# In any closed pure sector, every 5-triangle is of one listed kind.
def upper(n):
    # Pure triangle-free graph.
    vals={'no triangle':n*n//4}
    # Single isolated q-line: whole graph is complete tripartite on low edges.
    v=0
    for i in range(1,n):
        for j in range(i,n-i):
            k=n-i-j
            if k<j:break
            if sum(F(s,s+1) for s in (i,j,k))<=F(7,3):v=max(v,i*j+i*k+j*k)
    vals['one line']=v
    # Grid, up to 7 external vertices per ovoid; each external vertex has 6 low grid neighbours;
    # potential low pairs of external vertices occur only between distinct ovoids in one parity class.
    if 9<=n<=51:
        v=n-9
        vals['grid']=18+6*v+min((v*v)//3,6*7*7)
    # Remaining GQs have at most 33 / 27 points in the FULL sector.
    if 15<=n<=33:vals['GQ22']=min(comb(n,2),45+10*(n-15)) # any two external ovoids meet, or coincide
    if n==27:vals['GQ24']=135 # no external point
    # Degenerate common-centre q-lines. p=h, a=type A, b=type B.
    for h in range(2,(n-1)//2+1):
        for a in range(n-2*h):
            b=n-1-2*h-a
            proj=F(17+35*h,10)+F(63*a,10*(a+5))
            cap=14//(proj-8)
            if b:
                if proj>22 or h>5:continue
                choices=8 if h==4 else 2**h
                if b>choices*cap:continue
            low=(a+1)*(2*h+b)+h+h*b+min(b*b//4,cap*b//2)
            vals['windmill']=max(vals.get('windmill',0),low)
    return min(comb(n,2),max(vals.values())),vals
for n in (47,48,49,50,51,52,53):
    print('n',n,upper(n))
assert [upper(n)[0]for n in range(48,54)]==[588,612,637,663,689,715]
def cover(n,m,t):return upper(n-t)[0]+comb(n,2)-comb(n-t,2)-m
for n,e in [(51,741),(52,771)]:
    for m in range(4):
        b=max(cover(n,m,t)for t in range(m+1))
        assert b<e
        print('sector',n,'middle edges',m,'intersection-five cap',b)
print('PASS: closed pure-sector GQ/windmill prices, four 52/771 and two 51/741 aggregate sectors obstructed.')
