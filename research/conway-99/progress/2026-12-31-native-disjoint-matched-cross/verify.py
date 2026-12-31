"""Exact enumeration of disjoint nonconcurrent matched native octads."""
from itertools import permutations,product,combinations
from collections import Counter
from pathlib import Path
from math import gcd
import json

assert __debug__
q={0:17}
q.update({1<<i|16<<j:1 if i==j else 6 for i,j in product(range(4),repeat=2)})
q.update({i|16*(15^i):1 for i in range(16) if i.bit_count()==2})
signs=[x for x,n in q.items() if n==6 or x.bit_count()==4]
assert len(signs)==18
P=[{x&((1<<j)-1) for x in signs} for j in range(9)]
def matrices():
    def rec(t,rows,cols):
        if t==8:
            yield rows
            return
        for v in signs:
            c=[]
            for j,w in enumerate(cols):
                a=w|(((v>>j)&1)<<t)
                if a not in P[t+1]:break
                c.append(a)
            if len(c)==8:yield from rec(t+1,rows+(v,),c)
    return set(rec(0,(),[0]*8))
perms=[tuple(p[i%4]+4*((i//4)^s) for i in range(8))
       for p,s in product(permutations(range(4)),range(2))]
ren=[{m:sum(((m>>j)&1)<<i for i,j in enumerate(p)) for m in signs} for p in perms]
def trans(r):
    return tuple(sum(((v>>j)&1)<<i for i,v in enumerate(r)) for j in range(8))
def orbit(r):
    out=set()
    for rows in (r,trans(r)):
        for d in ren:
            a=[d[x] for x in rows]
            for p in perms:out.add(tuple(a[i] for i in p))
    return out
def numbers(r):return sum(x<<(8*j) for j,x in enumerate(r))
def pair(r,i,j):
    if i==j:return 22
    if i>j:return pair(r,j,i)
    if i//8==j//8:return 1 if i//4==j//4 or i%4==j%4 else 8
    return 1 if (r[i]>>(j-8))&1 else 8
def rank(M):
    r=0
    while M:
        if any(x[i]<0 for i,x in enumerate(M)):return -1
        a=M[0]
        if a[0]==0:
            if any(a):return -1
            M=[x[1:] for x in M[1:]]
            continue
        T=[[a[0]*y-x[0]*v for y,v in zip(x[1:],a[1:])]for x in M[1:]]
        d=gcd(*(y for x in T for y in x)) or 1
        M=[[y//d for y in x]for x in T];r+=1
    return r
I=range(16)
cells=[a|(b<<8) for a,b in product(q,repeat=2)]
def flag(*indices):
    v=sum(1<<j for j in indices)
    return [int(x&v==v) for x in cells]
def verify(U,H,prices):
    rows=[([int(x&255==a) for x in cells],c) for a,c in q.items()]
    rows.extend(([int(x>>8==a) for x in cells],c) for a,c in q.items())
    rows.extend((flag(i,j),U[i][j]) for i,j in product(range(8),range(8,16)))
    rows+=[([-x for x in row],-rhs) for row,rhs in rows]
    for i,j,k in combinations(I,3):
        if i<8<=k and U[i][j]==U[i][k]==U[j][k]==8:
            t=flag(i,j,k)
            rows.extend([(t,4),([-x for x in t],-3)])
    cuts,weights=prices
    for k,d in cuts:
        assert k in I and len(d)==16 and d[k]==0 and all(type(x)==int for x in d)
        top=sum(d[i]*d[j]*(27*H[i][j]+H[k][i]*H[k][j]+18*(U[k][i]+U[k][j])-88)
                for i in I for j in I)
        rows.append(([81*((m>>k)&1)*sum(d[i]for i in I if m>>i&1)**2 for m in cells],top))
    totals=[0]*len(cells);value=0
    for i,w in weights:
        assert type(w)==int and w>0 and 0<=i<len(rows)
        col,bound=rows[i];value+=w*bound
        totals=[y+w*x for x,y in zip(col,totals)]
    assert min(totals)>=0 and value<0
    return len(weights),-value

def main():
    prices=json.loads(Path(__file__).with_name('disjoint.json').read_text())
    todo=matrices();assert len(todo)==63090
    stats=Counter();remain=[];terms=0;gaps=[]
    while todo:
        r=next(iter(todo));group=orbit(r)
        assert group<=todo
        todo-=group
        reps=[v for v in group if str(numbers(v)) in prices]
        if reps:
            assert len(reps)==1
            r=reps[0]
        U=[[pair(r,i,j) for j in I] for i in I]
        H=[[(9*t-44)//7 for t in row] for row in U]
        d=rank(H)
        if d<14:
            assert not reps
            stats[d]+=1
        elif reps:
            n,g=verify(U,H,prices.pop(str(numbers(r))))
            terms+=n;gaps.append(g);stats['price']+=1
        else:
            remain.append((d,len(group),min(group)))
    assert not prices
    print('63,090 arrays:',stats,'terms',terms,'min gap',min(gaps))
    print('remaining',remain)
    assert len(remain)==1
    model=(195,165,90,60,60,90,165,195)
    assert remain[0][2]==min(orbit(model))
if __name__=='__main__':main()
