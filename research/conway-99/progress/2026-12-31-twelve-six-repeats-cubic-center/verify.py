"""Reconstruct every ten-site kernel and every exterior neighbor row. Standard library only."""
import json
from pathlib import Path
from collections import Counter
from itertools import combinations,product
from math import comb
N=10; pairs=list(combinations(range(N),2))
bits=lambda m,i:m>>i&1
def bitids(m):return [i for i in range(N) if bits(m,i)]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def canon(prev,k):
    cls={}
    for i in range(5):cls.setdefault(tuple(bits(m,i) for m in prev),[]).append(i)
    groups=[cls[key] for key in sorted(cls)]
    for counts in product(*(range(len(g)+1) for g in groups)):
        if sum(counts)==k:yield sum(1<<i for g,t in zip(groups,counts) for i in g[:t])
def cores():
    stat=Counter();valid=[]
    for c,u,v,eta in product(range(2,5),range(3,6),range(3,6),range(2)):
        if u>v:continue
        x=(1<<(8-2*c))-1
        for a in canon([x],10-2*u+eta):
          for b in canon([x,a],10-2*v+eta):
            ee=24-2*(c+u+v)+eta
            for em in combinations(range(10),ee) if 0<=ee<=10 else []:
                A=[0]*10
                edges=[(8,9),(8,0),(9,0),(8,1),(9,2)]+([(1,2)] if eta else [])
                for j,s in enumerate((x,a,b)):
                    edges.extend((j,3+i) for i in bitids(s))
                tp=list(combinations(range(3,8),2));edges.extend(tp[j] for j in em)
                for i,j in edges:A[i]|=1<<j;A[j]|=1<<i
                jj=[4+(s&7).bit_count()-(s&248).bit_count() for s in A[3:8]]
                if any(h<0 or h%2 for h in jj):stat['parity']+=1;continue
                J=[c,u,v]+[h//2 for h in jj]+[0,0]
                assert sum(J[3:8])==c+u+v
                cut=[2-bits(A[i],j)-(A[i]&A[j]).bit_count() for i,j in pairs]
                if min(cut)<0:stat['codegrees']+=1;continue
                valid.append((A,J,cut));stat['valid']+=1
    assert stat=={'parity':14577,'codegrees':906,'valid':45};return valid
def check(core,y):
    A,J,cap=core; values=[-1,0,0,-1,-1,-1,-1,-1,0,0]
    def apply(v):return [sum(v[j] for j in bitids(s)) for s in A]
    b=[19,22,48]+[14-s.bit_count() for s in A]+cap+J
    b += [38-j-g for j,g in zip(J,apply(J))]
    b += [-4*v-12-g for v,g in zip(values,apply(values))]
    b += [2*comb(19,2)-sum(comb(g,2) for g in J)]
    assert len(b)==89
    demand=sum(b[i]*v for i,v in y);upper=0;n=0
    for s in range(1024):
        x=[bits(s,i) for i in range(10)]
        if any((s&A[i]).bit_count()>2-x[i] for i in range(10)):continue
        pp=[x[i]*x[j] for i,j in pairs]
        if any(q>c for q,c in zip(pp,cap)):continue
        wing=x[8]+x[9];nt=sum(x[3:8])
        for ri,role in enumerate((-2,-1,0)):
            if wing!=int(role==-1):continue
            if wing:
                if x[0]:continue
                twice=6+x[1]+x[2]-nt
            else:
                dk=4-sum(x[:3])+nt
                if role==-2 and dk!=4:continue
                twice=0 if role==-2 else 12-dk
            if twice%2 or not 0<=twice<=14:continue
            d=twice//2
            C=[int(k==ri) for k in range(3)]+x+pp+[j*int(role==-2) for j in x]
            C += [j*d for j in x]+[j*role for j in x]+[comb(d,2)]
            h=min([b[ri]]+[v for v,l in zip(cap,pp) if l])
            upper+=h*max(0,sum(C[i]*v for i,v in y));n+=1
    return n,demand-upper
def families():
    assert 16*99+1309+9*96-8*231-24*44-6*126==97
    assert 46*(-1)+2*2==-42 and 19*(-1)+20*2==21
    assert 19*6+2*6==7*18
    assert 20*21-2*(7**2//4)>8*7**2
    # Exhaust the entire unlabelled weight condition on six vertices by checking all labels.
    P=list(combinations(range(6),2)); hist=Counter()
    for s in range(32768):
        if s.bit_count()<8:continue
        A=[0]*6
        for k,(i,j) in enumerate(P):
            if bits(s,k):A[i]|=1<<j;A[j]|=1<<i
        if any(A[i]&A[j] for i,j in P if bits(A[i],j)):continue
        hist[s.bit_count(),tuple(sorted(t.bit_count() for t in A))]+=1
        if s.bit_count()==9:
            for i,j in P:
                if not bits(A[i],j):assert any(z!=i and z!=j and not bits(A[i]|A[j],z) for z in range(6))
    assert hist=={(8,(2,2,3,3,3,3)):90,(8,(2,2,2,2,4,4)):15,(9,(3,3,3,3,3,3)):10}
    return dict(hist)
if __name__=='__main__':
    print('six-field triangle-free graph labels',families())
    cards=cores();proof=json.loads((Path(__file__).with_name('prices.json')).read_text())
    assert len(cards)==len(proof)==45;total=0;gaps=[]
    for card,(gap,y) in zip(cards,proof):
        assert len({i for i,v in y})==len(y) and all(type(i)==type(v)==int and 0<=i<89 for i,v in y)
        n,real=check(card,y);assert real==gap>0;total+=n;gaps.append(gap)
    print('PASS 15528 = 14577 parity + 906 codegrees + 45 priced; rows',total,'minimum gap',min(gaps))
