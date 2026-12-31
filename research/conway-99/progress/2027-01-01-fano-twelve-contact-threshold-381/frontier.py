"""Exact station accounting. See README for the three local enumeration inputs."""
from itertools import product
from math import comb

if not __debug__:raise RuntimeError('enable assertions')
B=(0,0,1,3,6,10,12,12)
cost=tuple(12*k+2*k*(7-k)-7*B[k]for k in range(8))
assert cost==(0,24,37,39,30,10,0,0)

def lower(f,h,n):
    p=comb(f,2)
    return max(0,2*h,f*(f-43)+4*h,p-14*f+h,
               (11*f*f-347*f+30*h+17)//18,
               (1460913+292*(p-h)-18600*f-30223*n+2398)//2399)
def counts(n):
    for f in range(46):
        for h in range(min(comb(f,2),4*f)+1):
            yield lower(f,h,n),f,h

def endpoint():
    for t,f,h in counts(0):
        if t>380:continue
        p=comb(f,2)
        for a in range(381-2*h):
            b=p-h-a
            if b<0 or b>14*f:continue
            s=2*(a-f*(f-43)-2*h)
            if not 0<=s<=6*(693-14*f):continue
            loss=12*14*f+2*s-14*b
            if loss<0:continue
            yield f,h,a,b,s,loss

def hist(f,h,a,b,s,loss):
    for v in product(*(range(loss//c+1)for c in cost[1:6])):
        price=loss-sum(k*c for k,c in zip(v,cost[1:6]))
        if price<0 or price%7:continue
        m6=s-sum(v[k-1]*k*(7-k)for k in range(1,6))
        if m6<0 or m6%6:continue
        m7=14*f-m6-sum(k*x for k,x in enumerate(v,1))
        if m7<0 or m7%7:continue
        m0=99-sum(v)-m6//6-m7//7
        if m0<0:continue
        yield (m0,*v,m6//6,m7//7),price//7

best=[min(counts(n))[0] for n in range(39)]
print('T+10N, T+11N, T+12N before histograms:',[min(t+c*n for n,t in enumerate(best))for c in (10,11,12)])
assert best[0]==380 and 12*39>380
assert min(t+12*n for n,t in enumerate(best) if n)>380
rows=list(endpoint())
print('N=0 and T<=380, candidate rows:',rows)
last=[]
for rec in rows:
    f,h,a,b,s,loss=rec
    for tab,short in hist(*rec):
        # A site with 6 or 7 axes and fewer than 12 two-contacts pays at least one unit.
        need=2*max(0,tab[6]+tab[7]-short)
        last.append((f,h,a,b,tab,short,need,4*h))
        assert need>4*h
print('histograms, loss units, local requirement, global supply:',last)
assert len(rows)==7 and last==[
    (43,46,287,570,(3,1,0,0,0,0,64,31),0,190,184),
    (44,26,327,593,(0,0,0,0,0,0,77,22),2,194,104)]
print('PASS: T+12N >= 381')

