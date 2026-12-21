#!/usr/bin/env python3
"""Exact replay for the reciprocal-three-cap triangle, Python standard library."""
from itertools import combinations, product
from collections import Counter
from math import gcd

SQUARES = tuple(tuple(6*i+j for j in range(6)) for i in range(3))
# in each prism: P0,P1,N0,N1,W0,W1; then X0..X2,C0..C2.
WSETS = tuple((6*i+4,6*i+5) for i in range(3))
PAIR = tuple(combinations(range(3),2))
CROSS = tuple(combinations(tuple(product(range(2),repeat=2)),2))
N24 = 24

def add(M,a,b):
    M[a] |= 1<<b
    M[b] |= 1<<a

def adj(M,a,b):
    return M[a]>>b&1

def pair_ok(M, n=None):
    n=len(M) if n is None else n
    return all((M[i]&M[j]).bit_count()+adj(M,i,j)<=2
               for i in range(n) for j in range(i))

def base(ch,xm=0):
    M=[0]*N24
    for i,(p0,p1,n0,n1,w0,w1) in enumerate(SQUARES):
        for a,b in ((p0,p1),(n0,n1),(p0,n0),(p1,n1),(w0,w1),
                    (p0,w0),(n0,w0),(p1,w1),(n1,w1),
                    (p0,18+i),(p1,18+i)):
            add(M,a,b)
        j,k=[j for j in range(3) if j!=i]
        add(M,n0,18+j)
        add(M,n1,18+k)
    for z,((i,j),choice) in enumerate(zip(PAIR,ch)):
        for a,b in CROSS[choice]:
            add(M,WSETS[i][a],WSETS[j][b])
        if xm>>z&1:
            add(M,18+i,18+j)
    return M

def cap_decks():
    V=tuple(product(range(2),repeat=3))
    out=[]
    for step in (1,2):
        for bits in V:
            T=[tuple((0,1) if j==i else (bits[i],) if j==(i+step)%3 else ()
                     for j in range(3)) for i in range(3)]
            W={}
            for i,j in PAIR:
                k=3-i-j
                u=[l for l in range(3)if l!=i].index(k)
                v=[l for l in range(3)if l!=j].index(k)
                W[i,j]=Counter({
                    (a,b):2-int((a,b)==(u,v))-sum(a in t[i] and b in t[j] for t in T)
                    for a,b in product(range(2),repeat=2)
                })
            for ext in combinations(V,5):
                if all(Counter((y[i],y[j])for y in ext)==W[i,j]for i,j in PAIR):
                    out.append((step,bits))
    assert out==[(1,(0,1,1)),(2,(0,0,1))]
    return out

ZC=tuple(a for w in WSETS for a in w)+(21,22,23)
OPTS=[]
for p in product(range(2),repeat=3):
    row=[]
    b=sum(1<<(6*i+a)for i,a in enumerate(p))
    for c in product(range(4),repeat=3):
        m=b;t=0
        for i,a in enumerate(c):
            if a:
                for j in ([2*i+(1-p[i])] if a&1 else [])+([6+i] if a&2 else []):
                    m |= 1<<ZC[j]
                    t |= 1<<j
        R=tuple(i for i in range(N24)if m>>i&1)
        row.append((m,t,R))
    OPTS.append(row)

def has_outer_negative_cover(M):
    # zero-cap sites W: exactly that many external F-negatives as known
    # C-contacts. Each C_i has exactly one external F-negative neighbor.
    target=sum(1<<i for i,j in enumerate(ZC) if i>=6 or M[j] & (7<<21))
    bad=[sum(1<<j for j in range(N24)
             if j!=i and (M[i]&M[j]).bit_count()+adj(M,i,j)==2)
         for i in range(N24)]
    seen={0}
    for row in OPTS:
        permitted=set()
        for m,t,verts in row:
            if t & ~target:continue
            if any(bad[i]&m for i in verts):continue
            if any((M[i]&m).bit_count()+int(bool(m&(1<<i)))>2
                   for i in range(N24)):continue
            permitted.add(t)
        seen={a|b for a in seen for b in permitted if not(a&b)}
        if not seen:return False
    return target in seen

def psd(M):
    # Integer positive-pivot Schur complements, removing global positive
    # content only to keep the intermediate integers small.
    H=[[28 if i==j else 1-9*adj(M,i,j) for j in range(N24)]
       for i in range(N24)]
    for step in range(N24):
        p=H[0][0]
        if p<0:return False
        if not p:
            if any(H[0]):return False
            H=[row[1:]for row in H[1:]]
            continue
        H=[[p*H[i][j]-H[i][0]*H[0][j] for j in range(1,len(H))]
           for i in range(1,len(H))]
        g=0
        for row in H:
            for v in row:g=gcd(g,v)
        if g>1:H=[[v//g for v in row]for row in H]
    return True

def replay():
    decks=cap_decks()
    stats=Counter()
    for ch in product(range(6),repeat=3):
        if not pair_ok(base(ch),18):continue
        stats['W']+=1
        for xm in range(8):
            bs=base(ch,xm)
            for step,bits in decks:
                for c in product(range(4),repeat=3):
                    stats['core']+=1
                    M=bs.copy()
                    for i,m in enumerate(c):
                        j=(i+step)%3;k=3-i-j
                        add(M,21+i,6*i+2)
                        add(M,21+i,6*i+3)
                        add(M,21+i,6*j+2+bits[i])
                        for u in range(2):
                            if m>>u&1:add(M,21+i,WSETS[k][u])
                    if not pair_ok(M):
                        stats['pair_reject']+=1
                    elif not has_outer_negative_cover(M):
                        stats['cover_reject']+=1
                    elif not psd(M):
                        stats['PSD_reject']+=1
                    else:
                        stats['survivor']+=1
    print(stats,flush=True)
    assert stats==Counter(W=16,core=16384,pair_reject=5376,cover_reject=10752,PSD_reject=256)

if __name__ == '__main__':
    replay()

