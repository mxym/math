#!/usr/bin/env python3
"""Integer certificate: no theta-zero, A=1, exchange-12 maximal-shore pair of clean 337s."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement

# p,q,C, then the 00,01,10,11 membership colors in each of Yp,Yq,Z.
N = (1,1,2,0,4,4,4,1,3,3,5,49,5,5,12)
B1 = (0,0,1)+(0,0,1,1)*3
B2 = (0,0,1)+(0,1,0,1)*3
P = (0,0,1)+(1,)*4+(0,)*8
Q = (0,0,1)+(0,)*4+(1,)*4+(0,)*4
V = tuple(i for i in range(15) if N[i])
PAIRS = tuple((i,j) for i,j in combinations_with_replacement(V,2)
              if i!=j or N[i]>1)

def edge(i,j):
    if i>j: return edge(j,i)
    if not N[i] or not N[j] or i==j and N[i]<2: return False
    if i in (0,1): return (P,Q)[i][j]==1
    if i==j==2: return False
    if (P[i] and P[j] or Q[i] and Q[j]) and (
            not (B1[i] or B1[j]) or not (B2[i] or B2[j])): return False
    return True

def triangle(t):
    if any(k>N[i] for i,k in Counter(t).items()): return False
    i,j,k=t
    if not edge(i,j) or not edge(i,k) or not edge(j,k): return False
    if 0 not in t and sum(P[i] for i in t)>=2: return False
    if 1 not in t and sum(Q[i] for i in t)>=2: return False
    a,b=sum(B1[i] for i in t),sum(B2[i] for i in t)
    if 3 in (a,b): return False
    if (0 in t or 1 in t) and 0 in (a,b): return False
    return True

TRI = set(t for t in combinations_with_replacement(V,3) if triangle(t))
NEXT = {(v,i):tuple(j for j in V if j>=i and tuple(sorted((v,i,j))) in TRI)
        for v in V for i in V}

@lru_cache(None)
def composition(d,n):
    if n==1: return ((d,),)
    return tuple((x,)+q for x in range(d+1) for q in composition(d-x,n-1))

def permissible(v,start,ds):
    return all(t<=N[j]-(v==j) and (not t or edge(v,j))
               for j,t in enumerate(ds,start))

def degree_vectors(v):
    if v in (0,1):
        yield tuple(n*d for n,d in zip(N,(P,Q)[v]))
        return
    x,y=P[v],Q[v]
    needs=[6+x+y-4*B[v] for B in (B1,B2)]
    for c in range(min(1,N[2]-(v==2))+1):
        for A in composition(2-x-c,4):
            if not permissible(v,3,A): continue
            for B in composition(2-y-c,4):
                if not permissible(v,7,B): continue
                pre=(x,y,c)+A+B
                q=14-sum(pre)
                a,b=[needs[i]-sum(t*W[j] for j,t in enumerate(pre))
                     for i,W in enumerate((B1,B2))]
                for h in range(max(0,a+b-q),min(a,b)+1):
                    tail=(q-a-b+h,b-h,a-h,h)
                    if not permissible(v,11,tail): continue
                    d=pre+tail
                    if B1[v]!=B2[v] and sum(d[i] for i in V
                         if (B1[i],B2[i])==(B1[v],B2[v]))>1:
                        continue
                    yield d

def star_scores(v,degree,triangle_score):
    d=list(degree)
    def rec(lo=0):
        i=next((i for i in V if d[i]),None)
        if i is None:
            yield 0
            return
        d[i]-=1
        for j in NEXT[v,i]:
            if j<lo or not d[j]: continue
            d[j]-=1
            z=triangle_score[v,tuple(sorted((v,i,j)))]
            for s in rec(j if d[i] else 0): yield z+s
            d[j]+=1
        d[i]+=1
    yield from rec()

def rhs(k):
    if k[0]=='count': return N[k[1]]
    if k[0]=='w':
        i,j=k[1:]
        return 2*N[i]*N[j] if i!=j else 2*N[i]*(N[i]-1)
    if k[0]=='far': return 255
    if k[0]=='mpos': return 4
    assert k[0] in ('e','t','m')
    return 0

CERT = [(('count', 0), -28),
 (('count', 1), -28),
 (('count', 2), -28),
 (('count', 4), -28),
 (('count', 5), -28),
 (('count', 6), -28),
 (('count', 7), -28),
 (('count', 8), -28),
 (('count', 9), -28),
 (('count', 10), -28),
 (('count', 11), 4175),
 (('count', 12), -28),
 (('count', 13), -28),
 (('count', 14), -28),
 (('w', 0, 4), -4194),
 (('w', 0, 7), 5735),
 (('w', 0, 10), 4159),
 (('w', 0, 12), -758),
 (('w', 1, 7), -4382),
 (('w', 1, 8), -924),
 (('w', 1, 12), -698),
 (('w', 1, 14), 2219),
 (('w', 2, 6), -983),
 (('w', 2, 7), -2787),
 (('w', 2, 9), -1117),
 (('w', 2, 10), -2169),
 (('w', 2, 12), 1964),
 (('w', 2, 13), 841),
 (('w', 4, 4), -649),
 (('e', 4, 5), 1849),
 (('w', 4, 6), 656),
 (('w', 4, 7), -435),
 (('e', 4, 9), 512),
 (('e', 4, 10), -2999),
 (('w', 4, 11), -177),
 (('e', 4, 11), 1394),
 (('e', 4, 12), 784),
 (('w', 4, 13), -98),
 (('e', 4, 13), -2947),
 (('e', 4, 14), -2141),
 (('w', 5, 5), -720),
 (('w', 5, 6), 1394),
 (('w', 5, 8), 1365),
 (('e', 5, 9), 10000),
 (('w', 5, 10), -573),
 (('e', 5, 10), -1604),
 (('e', 5, 11), 1673),
 (('w', 5, 12), -594),
 (('e', 5, 12), -4039),
 (('e', 5, 13), 3890),
 (('w', 5, 14), -520),
 (('e', 5, 14), 467),
 (('w', 6, 6), 650),
 (('w', 6, 7), -1676),
 (('e', 6, 7), -2586),
 (('w', 6, 8), -602),
 (('e', 6, 9), -974),
 (('w', 6, 10), -1437),
 (('e', 6, 10), -921),
 (('w', 6, 11), 20),
 (('e', 6, 11), 533),
 (('w', 6, 13), 1329),
 (('e', 6, 13), -2739),
 (('w', 6, 14), -553),
 (('w', 7, 8), 722),
 (('w', 7, 10), -697),
 (('e', 7, 10), -4431),
 (('w', 7, 11), -25),
 (('e', 7, 11), -2481),
 (('w', 7, 12), 1149),
 (('e', 7, 12), 1245),
 (('w', 7, 13), -155),
 (('w', 8, 9), -4),
 (('w', 8, 10), 1073),
 (('e', 8, 11), -641),
 (('w', 8, 12), 386),
 (('e', 8, 12), 6504),
 (('w', 8, 13), -1431),
 (('e', 8, 14), 2403),
 (('w', 9, 10), 292),
 (('e', 9, 11), -990),
 (('w', 9, 12), -596),
 (('e', 9, 12), 1901),
 (('w', 9, 13), -348),
 (('e', 9, 13), 1564),
 (('w', 9, 14), 253),
 (('e', 9, 14), 585),
 (('w', 10, 10), 893),
 (('w', 10, 11), -274),
 (('e', 10, 11), 188),
 (('w', 10, 12), 1768),
 (('w', 10, 14), 1303),
 (('e', 10, 14), -3074),
 (('w', 11, 11), -35),
 (('w', 11, 12), -73),
 (('w', 11, 13), 79),
 (('e', 11, 14), -489),
 (('w', 12, 13), -2061),
 (('e', 12, 13), 1543),
 (('w', 14, 14), 102),
 (('t', (0, 2, 4), 4), -4161),
 (('t', (0, 2, 5), 2), 3690),
 (('t', (0, 4, 6), 6), -3690),
 (('t', (0, 5, 6), 5), 894),
 (('t', (0, 5, 6), 6), 3267),
 (('t', (0, 6, 6), 6), 236),
 (('t', (1, 2, 8), 2), 980),
 (('t', (1, 2, 8), 8), 3161),
 (('t', (1, 2, 9), 9), 4141),
 (('t', (1, 2, 10), 2), 1704),
 (('t', (1, 7, 10), 7), -4141),
 (('t', (1, 8, 9), 8), 4465),
 (('t', (1, 8, 9), 9), -2028),
 (('t', (1, 10, 10), 10), -1218),
 (('t', (4, 8, 11), 11), 4000),
 (('t', (7, 14, 14), 14), -10000),
 (('t', (11, 14, 14), 14), -10000),
 (('t', (12, 13, 14), 14), -10000),
 (('m',), -4793),
 (('mpos',), 10000)]

def verify():
    W=dict(CERT)
    assert len(W)==len(CERT)
    get=lambda *k: W.get(k,0)
    assert sum(w*rhs(k) for k,w in CERT)==2481
    TScore={}
    for t in TRI:
        u=t[0]
        for v in set(t):
            score=get('far')*(u>=11)
            for j in set(t)-{u}:
                z=t.count(j) if v==u else -t.count(u) if v==j else 0
                score+=z*get('t',t,j)
            TScore[v,t]=score
    counts=Counter()
    mx=-1000000
    for v in V:
        for d in degree_vectors(v):
            base=get('count',v)
            for i,j in PAIRS:
                if i==j:
                    base+=get('w',i,i)*(d[i]*(d[i]-1)+(d[i] if v==i else 0))
                else:
                    base+=get('w',i,j)*(d[i]*d[j]+(d[j] if v==i else 0))
                    base+=get('e',i,j)*(d[j] if v==i else -d[i] if v==j else 0)
            if B1[v]!=B2[v]:
                q=sum(d[j] for j in V if B1[v]==B1[j] and B2[v]==B2[j])
                base+=get('m')*(q if B1[v] else -q)
                if B1[v]: base+=get('mpos')*q
            for tscore in star_scores(v,d,TScore):
                score=base+tscore
                assert score<=0
                counts[v]+=1
                mx=max(mx,score)
    assert tuple(counts[v] for v in V)==(13,22,81,689,689,225,2869,324,324,130,97768,1939,1939,81)
    assert sum(counts.values())==107093 and mx==0
    print('107093 exact local stars; max score 0; required weighted row total +2481.')

if __name__=='__main__':
    verify()