#!/usr/bin/env python3
"""Integer certificate: no A=0, exchange-12 pair of 337s with common negatives."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement

# p,q,C, then the 00,01,10,11 membership colors in each of Yp,Yq,Z.
N = (1,1,2,0,4,4,4,0,4,4,4,50,4,4,13)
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
    if 2 in (i,j) and j in (4,5,8,9): return False
    if j==14 and i in (0,1,6,10,12,13,14): return False
    if (B1[i],B2[i])==(B1[j],B2[j]) in ((1,0),(0,1)) and i<11:
        return False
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
    if 3 in (a,b) and (sum(P[i] for i in t)!=1 or sum(Q[i] for i in t)!=1):
        return False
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
    def rec(lo=0,old1=0,old2=0):
        i=next((i for i in V if d[i]),None)
        if i is None:
            yield 0
            return
        d[i]-=1
        for j in NEXT[v,i]:
            if j<lo or not d[j]: continue
            a,b=B1[v]*B1[i]*B1[j],B2[v]*B2[i]*B2[j]
            if old1+a>1 or old2+b>1: continue
            d[j]-=1
            z=triangle_score[v,tuple(sorted((v,i,j)))]
            for s in rec(j if d[i] else 0,old1+a,old2+b): yield z+s
            d[j]+=1
        d[i]+=1
    yield from rec()

def rhs(k):
    if k[0]=='count': return N[k[1]]
    if k[0]=='w':
        i,j=k[1:]
        return 2*N[i]*N[j] if i!=j else 2*N[i]*(N[i]-1)
    if k[0]=='far': return 255
    if k[0]=='mpos': return 2
    assert k[0] in ('e','t','m')
    return 0

CERT = [(('count', 0), 13),
 (('count', 1), 17),
 (('count', 2), -22),
 (('count', 4), 18),
 (('count', 5), 18),
 (('count', 6), -22),
 (('count', 8), 18),
 (('count', 9), 18),
 (('count', 10), -22),
 (('count', 11), -22),
 (('count', 12), -22),
 (('count', 13), -22),
 (('count', 14), 18),
 (('w', 0, 1), -20),
 (('w', 0, 2), 20),
 (('e', 0, 2), 20),
 (('w', 0, 4), 20),
 (('e', 0, 4), -20),
 (('w', 0, 5), 20),
 (('e', 0, 5), -20),
 (('w', 0, 6), -20),
 (('e', 0, 6), 20),
 (('w', 0, 8), 20),
 (('w', 0, 9), 20),
 (('w', 0, 10), -20),
 (('w', 0, 11), 8),
 (('w', 0, 12), -20),
 (('w', 0, 13), -20),
 (('w', 0, 14), 20),
 (('w', 1, 2), 20),
 (('e', 1, 2), 20),
 (('w', 1, 4), 20),
 (('w', 1, 5), 20),
 (('w', 1, 6), -20),
 (('w', 1, 8), 20),
 (('e', 1, 8), -20),
 (('w', 1, 9), 20),
 (('e', 1, 9), -20),
 (('w', 1, 10), -20),
 (('e', 1, 10), 20),
 (('w', 1, 11), 13),
 (('w', 1, 12), -20),
 (('w', 1, 13), -20),
 (('w', 1, 14), 20),
 (('w', 2, 2), 20),
 (('w', 2, 4), -20),
 (('w', 2, 5), -20),
 (('w', 2, 6), -20),
 (('e', 2, 6), -20),
 (('w', 2, 8), -20),
 (('w', 2, 9), -20),
 (('w', 2, 10), -20),
 (('e', 2, 10), -20),
 (('w', 2, 11), 14),
 (('e', 2, 11), -13),
 (('w', 2, 12), 19),
 (('e', 2, 12), -20),
 (('w', 2, 13), 11),
 (('e', 2, 13), -20),
 (('w', 2, 14), -9),
 (('e', 2, 14), 20),
 (('e', 4, 5), -20),
 (('w', 4, 6), 20),
 (('e', 4, 6), -20),
 (('w', 4, 8), -20),
 (('w', 4, 9), -20),
 (('e', 4, 9), -20),
 (('w', 4, 10), 20),
 (('e', 4, 10), -20),
 (('w', 4, 11), 1),
 (('e', 4, 11), -20),
 (('w', 4, 13), 8),
 (('e', 4, 13), -20),
 (('w', 4, 14), -8),
 (('e', 4, 14), 20),
 (('w', 5, 5), 5),
 (('w', 5, 6), 20),
 (('e', 5, 6), 20),
 (('w', 5, 8), -20),
 (('e', 5, 8), 6),
 (('w', 5, 9), -10),
 (('w', 5, 10), 20),
 (('e', 5, 10), 10),
 (('w', 5, 11), 12),
 (('e', 5, 11), -6),
 (('w', 5, 12), 4),
 (('e', 5, 12), -20),
 (('w', 5, 13), -3),
 (('w', 5, 14), -17),
 (('e', 5, 14), 20),
 (('w', 6, 6), -20),
 (('w', 6, 8), 20),
 (('e', 6, 8), 1),
 (('w', 6, 9), 20),
 (('e', 6, 9), -20),
 (('w', 6, 10), -20),
 (('e', 6, 11), 20),
 (('w', 6, 12), -20),
 (('e', 6, 12), -20),
 (('w', 6, 13), -20),
 (('e', 6, 13), -20),
 (('w', 6, 14), 20),
 (('e', 8, 9), -18),
 (('w', 8, 10), 20),
 (('e', 8, 10), -20),
 (('w', 8, 11), 1),
 (('e', 8, 11), -10),
 (('w', 8, 13), 8),
 (('e', 8, 13), -20),
 (('w', 8, 14), -8),
 (('e', 8, 14), 20),
 (('w', 9, 9), 5),
 (('w', 9, 10), 20),
 (('e', 9, 10), 2),
 (('w', 9, 11), 12),
 (('e', 9, 11), -11),
 (('w', 9, 12), 4),
 (('e', 9, 12), -20),
 (('w', 9, 13), -3),
 (('w', 9, 14), -17),
 (('e', 9, 14), 20),
 (('w', 10, 10), -20),
 (('e', 10, 11), 20),
 (('w', 10, 12), -20),
 (('e', 10, 12), -20),
 (('w', 10, 13), -20),
 (('e', 10, 13), -20),
 (('w', 10, 14), 20),
 (('w', 11, 11), -2),
 (('w', 11, 12), -9),
 (('e', 11, 12), 20),
 (('e', 11, 13), -19),
 (('w', 11, 14), 1),
 (('e', 11, 14), 20),
 (('w', 12, 12), -20),
 (('w', 12, 13), -20),
 (('e', 12, 13), 7),
 (('w', 12, 14), 20),
 (('w', 13, 13), -20),
 (('w', 13, 14), 20),
 (('w', 14, 14), -20),
 (('t', (0, 2, 6), 2), 20),
 (('t', (0, 2, 6), 6), -20),
 (('t', (0, 4, 5), 4), -20),
 (('t', (0, 4, 5), 5), -20),
 (('t', (0, 4, 6), 4), -2),
 (('t', (0, 4, 6), 6), 20),
 (('t', (0, 5, 6), 5), -4),
 (('t', (0, 5, 6), 6), -15),
 (('t', (0, 6, 6), 6), 20),
 (('t', (1, 2, 10), 2), 20),
 (('t', (1, 2, 10), 10), -20),
 (('t', (1, 8, 9), 8), -20),
 (('t', (1, 8, 9), 9), -20),
 (('t', (1, 8, 10), 8), -7),
 (('t', (1, 8, 10), 10), 20),
 (('t', (1, 9, 10), 9), -20),
 (('t', (1, 9, 10), 10), 7),
 (('t', (1, 10, 10), 10), 20),
 (('t', (2, 11, 12), 12), -20),
 (('t', (2, 11, 13), 13), -20),
 (('t', (2, 11, 14), 11), 20),
 (('t', (2, 11, 14), 14), 20),
 (('t', (4, 9, 11), 9), 20),
 (('t', (4, 9, 11), 11), 10),
 (('t', (4, 9, 14), 9), 16),
 (('t', (4, 9, 14), 14), 20),
 (('t', (4, 10, 11), 10), 1),
 (('t', (4, 10, 11), 11), 10),
 (('t', (4, 10, 13), 10), 16),
 (('t', (4, 10, 13), 13), -20),
 (('t', (4, 11, 11), 11), -5),
 (('t', (4, 11, 13), 11), -5),
 (('t', (4, 11, 13), 13), -20),
 (('t', (4, 11, 14), 11), 15),
 (('t', (4, 11, 14), 14), -18),
 (('t', (4, 13, 13), 13), -20),
 (('t', (5, 8, 11), 8), 20),
 (('t', (5, 8, 11), 11), -5),
 (('t', (5, 8, 14), 8), -5),
 (('t', (5, 8, 14), 14), 20),
 (('t', (5, 10, 11), 10), -20),
 (('t', (5, 10, 11), 11), 15),
 (('t', (5, 10, 12), 10), -5),
 (('t', (5, 10, 12), 12), -20),
 (('t', (5, 11, 12), 12), -20),
 (('t', (5, 11, 14), 11), 20),
 (('t', (5, 11, 14), 14), -20),
 (('t', (5, 12, 12), 12), -20),
 (('t', (6, 8, 13), 13), -20),
 (('t', (6, 9, 11), 9), -4),
 (('t', (6, 9, 11), 11), 20),
 (('t', (6, 9, 12), 9), 12),
 (('t', (6, 9, 12), 12), -20),
 (('t', (6, 10, 11), 11), 20),
 (('t', (6, 10, 12), 10), 15),
 (('t', (6, 10, 12), 12), -18),
 (('t', (6, 10, 13), 10), 15),
 (('t', (6, 10, 13), 13), -15),
 (('t', (6, 11, 11), 11), 5),
 (('t', (6, 11, 12), 11), 5),
 (('t', (6, 11, 12), 12), -18),
 (('t', (6, 11, 13), 11), 5),
 (('t', (6, 11, 13), 13), -15),
 (('t', (6, 12, 13), 12), -18),
 (('t', (6, 12, 13), 13), -15),
 (('t', (8, 11, 11), 11), -20),
 (('t', (8, 11, 13), 11), -20),
 (('t', (8, 11, 13), 13), -20),
 (('t', (8, 11, 14), 14), -15),
 (('t', (8, 13, 13), 13), -20),
 (('t', (9, 11, 12), 12), -17),
 (('t', (9, 11, 14), 11), 20),
 (('t', (9, 11, 14), 14), -17),
 (('t', (9, 12, 12), 12), -17),
 (('t', (10, 11, 12), 12), -15),
 (('t', (10, 11, 13), 13), -15),
 (('t', (10, 12, 13), 12), -15),
 (('t', (10, 12, 13), 13), -15),
 (('t', (11, 11, 14), 14), -20),
 (('m',), 14),
 (('mpos',), -20),
 (('far',), 15)]

def verify():
    W=dict(CERT)
    assert len(W)==len(CERT)
    get=lambda *k: W.get(k,0)
    assert sum(w*rhs(k) for k,w in CERT)==189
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
    assert tuple(counts[v] for v in V)==(2,2,9,35,35,82,35,35,82,14953,108,108,14)
    assert sum(counts.values())==15500 and mx==0
    print('15500 exact local stars; max score 0; required weighted row total +189.')

if __name__=='__main__':
    verify()