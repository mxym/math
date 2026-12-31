"""Six and eight native Hoffman dependencies cannot coexist.  No solver."""
from collections import Counter,defaultdict
from itertools import combinations,combinations_with_replacement,permutations,product
from pathlib import Path
from math import gcd
import json

assert __debug__
root=Path(__file__).resolve().parent
I=range(14)

def bit(m,i):return (m>>i)&1
def signatures(kind):
    if kind=='B':return [15,240]
    return sorted([(1<<i)|(16<<j) for i in range(4) for j in range(4) if i!=j]+
                  [a|((15^a)<<4) for a in range(16) if a.bit_count()==2])
def high(kind):
    if kind=='B':
        d={0:17,15:3,240:3}
        for i,j in combinations(range(8),2):
            d[(1<<i)|(1<<j)]=5 if i//4==j//4 else 1
    else:
        d={0:17}
        for i,j in product(range(4),repeat=2):
            d[(1<<i)|(16<<j)]=1 if i==j else 6
        for a in range(16):
            if a.bit_count()==2:d[a|((15^a)<<4)]=1
    assert sum(d.values())==99
    return d

def maps(kind):
    for p,s in product(permutations(range(4)),range(2)):
        def change(i):return p[i%4]+4*((i//4)^s)
        yield {a:sum(1<<change(i) for i in range(8) if bit(a,i)) for a in signatures(kind)}
def images(kind,z):
    for p in maps(kind):
        a,b=[tuple(sorted(p[v] for v in h)) for h in (z[:3],z[3:])]
        yield a+b
        yield b+a

def diagrams(kind):
    by=defaultdict(list)
    for g in combinations_with_replacement(signatures(kind),3):
        by[tuple(sum(bit(v,i) for v in g) for i in range(8))].append(g)
    return {max(a,b)+min(a,b) for vec in by.values() for a in vec for b in vec}
def singleton(kind,z,i,j):
    if i==j:return False
    if i>j:return singleton(kind,z,j,i)
    if j<8:
        if kind=='B':return i//4!=j//4
        return i//4==j//4 or i%4==j%4
    if i<8:return bool(bit(z[j-8],i))
    return (i-8)//3==(j-8)//3
def gram(kind,z):
    U=[[22 if i==j else 1 if singleton(kind,z,i,j) else 8 for j in I] for i in I]
    H=[[(9*w-44)//7 for w in r] for r in U]
    return U,H
def psd_rank(A):
    # Integral positive-multiple Schur complements. An isolated zero is removed.
    r=0
    while A:
        if any(row[i]<0 for i,row in enumerate(A)):return -1
        a=A[0]
        if not a[0]:
            if any(a):return -1
            A=[row[1:] for row in A[1:]]
            continue
        r+=1
        D=[[a[0]*v-y[0]*u for v,u in zip(y[1:],a[1:])] for y in A[1:]]
        d=gcd(*(v for row in D for v in row)) or 1
        A=[[v//d for v in row] for row in D]
    return r

def price(kind,z,pack):
    cuts,weights=pack
    U,H=gram(kind,z)
    marginal=high(kind)
    # A column = any octad mark and any mark taking equally many on both triangles.
    columns=[a|(b<<8) for a in marginal for b in range(64)
             if (b&7).bit_count()==(b>>3).bit_count()]
    rows=[]
    for m,n in marginal.items():rows.append(('eq',255,m,1,n))
    for j in range(8,14):
        rows.append(('eq',1<<j,1<<j,1,22))
        for i in range(j):
            a=(1<<i)|(1<<j);rows.append(('eq',a,a,1,U[i][j]))
    rows+= [('eq',a,m,-1,-rhs) for _,a,m,_,rhs in rows]
    for i,j,k in combinations(I,3):
        if k>=8 and U[i][j]==U[i][k]==U[j][k]==8:
            a=(1<<i)|(1<<j)|(1<<k)
            rows.extend([('tri',a,a,1,4),('tri',a,a,-1,-3)])
    for k,d in cuts:
        assert k in I and len(d)==14 and d[k]==0 and all(type(v)==int for v in d)
        rhs=sum(d[i]*d[j]*(27*H[i][j]+H[k][i]*H[k][j]
                            +18*(U[k][i]+U[k][j])-88) for i in I for j in I)
        rows.append(('anchor',k,d,81,rhs))
    costs=[0]*len(columns);rhs=0
    for idx,w in weights:
        assert 0<=idx<len(rows) and type(w)==int and w>0
        mode,a,m,s,b=rows[idx]
        rhs+=w*b
        if mode=='anchor':
            for j,t in enumerate(columns):
                if bit(t,a):costs[j]+=w*s*sum(m[i] for i in I if bit(t,i))**2
        else:
            for j,t in enumerate(columns):
                if (t&a)==m:costs[j]+=w*s
    assert min(costs)>=0 and rhs<0
    return len(columns),len(weights),-rhs

def census(kind,file):
    prices=json.loads((root/file).read_text())
    seen=set();cnt=Counter();n=0;terms=0;minimum=None
    for z in sorted(diagrams(kind)):
        if z in seen:continue
        images0={max(v[:3],v[3:])+min(v[:3],v[3:]) for v in images(kind,z)}
        seen.update(images0)
        U,H=gram(kind,z)
        r=psd_rank(H)
        cnt[r]+=1
        if r<12:continue
        # A stored certificate may use any labeling in this orbit.
        names=[v for v in images0 if str(v) in prices]
        assert len(names)==1,(kind,z,r,names)
        zz=names[0]
        size,c,gap=price(kind,zz,prices.pop(str(zz)))
        n+=size;terms+=c;minimum=gap if minimum is None else min(minimum,gap)
    assert seen==diagrams(kind) and not prices
    print(kind,len(seen),'sorted diagrams; orbit ranks',dict(cnt),
          'priced columns',n,'terms',terms,'minimum strict excess',minimum)
    return n,terms,minimum

if __name__=='__main__':
    b=census('B','b6.json')
    k=census('K','k6flat.json')
    assert b[:2]==(1240,30) and k[:2]==(28520,950)
    # Consequences of the global short-weight exclusions.
    triples=[]
    for a,b,c in combinations_with_replacement(range(15),3):
        if a+b+c>14:continue
        w=[a+b,a+c,b+c]
        if not all(t in (6,8) or t>=12 for t in w):continue
        if 6 in w and (w.count(6)>1 or 8 in w):continue
        if w.count(8)>1 and a>2:continue
        triples.append((a,b,c))
    assert triples==[(2,6,6)]
    for n,want in ((14,13),(18,16),(19,17),(21,18),(22,19),(24,20)):
        # If the binary rank were at most want-1, projection off one six
        # would give dimension >= n-want and length n-6.
        assert sum((9+(1<<j)-1)//(1<<j) for j in range(n-want))>n-6
    print('PASS: no six with eight; unique tight plane and projected rank bounds')
