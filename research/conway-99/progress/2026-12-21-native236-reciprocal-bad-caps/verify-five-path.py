#!/usr/bin/env python3
"""Exact structural and Farkas replay for the cap-graph five-vertex path."""
from itertools import combinations, product
from collections import Counter, defaultdict
from fractions import Fraction
from math import lcm
import json
import sys

ACT=tuple((i,j) for i in range(5) for j in range(5)
          if not(j<4 and i in(j,j+1)))
STAR=tuple(tuple(k for k,(i,w) in enumerate(ACT) if w==j and
                 (j==4 or j==0 and i in (3,4) or j==1 and i==4 or
                  j==2 and i==0 or j==3 and i in (0,1)))+(-1,) for j in range(5))
P28=(1<<10)-1+(15<<24)
NEG20=((1<<10)-1)<<10
NE28=((1<<28)-1)^P28
E=tuple(15<<(2*i) for i in range(4))
N=tuple(3<<(10+2*i) for i in range(4))
PAIRS=tuple(combinations(range(28),2))
R=tuple(tuple(sum(1<<(2*i+((v>>(i-1))&1))for i in (1,2,3)) + (1<<(2*edge+a))
              for v in range(8) for a in range(2)) for edge in (0,4))
Q=tuple(sum(1<<i for i in w) for w in combinations(range(10,18),4))

def add(M,i,j):
    M[i]|=1<<j
    M[j]|=1<<i

def adj(M,i,j):return M[i]>>j&1
def scalar(v,start,n):return sum(((v>>(start+i))&1)*4**i for i in range(n))

def pair_clear(M, masks=()):
    n=len(M)
    if any((a&b).bit_count()>2 for a,b in combinations(masks,2)):return False
    if any((M[i]&m).bit_count()+((m>>i)&1)>2 for m in masks for i in range(n)):return False
    return all((M[i]&M[j]).bit_count()+adj(M,i,j)+
               sum(((m>>i)&(m>>j)&1)for m in masks)<=2
               for i in range(n) for j in range(i))

def markings():
    for st in product(*STAR):
        S=set(st)-{-1}
        parent=list(range(10))
        def find(i):
            while parent[i]!=i:i=parent[i]
            return i
        free=[]
        for k,(i,j) in enumerate(ACT):
            x,y=find(i),find(j+5)
            if k not in S and x!=y:parent[x]=y
            else:free.append(k)
        for code in range(1<<len(free)):
            bit={k:(code>>z)&1 for z,k in enumerate(free)}
            M=[0]*20
            for i in range(10):add(M,2*i,2*i+1)
            for k,(i,j) in enumerate(ACT):
                a,b,t=2*i,10+2*j,bit.get(k,0)
                if k in S:
                    add(M,a+t,b);add(M,a+t,b+1)
                else:
                    add(M,a,b+t);add(M,a+1,b+1-t)
            yield st,code,M

def deck_records():
    counts=Counter()
    for st,code,M in markings():
        counts['marks']+=1
        if any((r&NEG20).bit_count()>5 for r in M[:10])or not pair_clear(M):continue
        counts['pair_marks']+=1
        n=sum((5-(r&NEG20).bit_count())*4**i for i,r in enumerate(M[:10]))
        a=[]
        for rr in R:
            bank=[t for t in rr if pair_clear(M,(t,))]
            a.append([(r,s,scalar(r,0,10)+scalar(s,0,10)) for s,r in combinations(bank,2)
                      if pair_clear(M,(r,s))])
        D1=sorted({(r,s,t,u)for r,s,x in a[0]for t,u,y in a[1]if x+y==n
                   and pair_clear(M,(r,s,t,u))})
        if not D1:continue
        counts['negative_deck']+=1
        bank=[t for t in Q if pair_clear(M,(t,))]
        a=defaultdict(list)
        for r,s in combinations(bank,2):
            if pair_clear(M,(r,s)):a[scalar(r,10,8)+scalar(s,10,8)].append((r,s))
        n=2*sum(4**i for i in range(8))
        D2=sorted({tuple(sorted(x+y)) for z,v in a.items() for x in v for y in a.get(n-z,())
                   if pair_clear(M,x+y)})
        if not D2:continue
        counts['both_decks']+=1
        for r,q in product(D1,D2):
            counts['deck_pairs']+=1
            H=M+[0]*8
            for i,v in enumerate(r+q):
                for j in range(20):
                    if v>>j&1:add(H,20+i,j)
            # All true decks pass this independent joint check as well.
            if not pair_clear(H):
                counts['joint_reject']+=1
                continue
            yield counts,(list(st),code,list(r),list(q)),H

def forms(M):
    fs=tuple(1 if P28>>i&1 else -1 for i in range(28))
    gs=[tuple(fs[i]+3*((N[k]>>i)&1)-(M[i]&N[k]).bit_count()for i in range(28))
        for k in range(4)]
    hs=[tuple(-fs[i]+3*((E[k]>>i)&1)-(M[i]&E[k]).bit_count()
                    -3*((N[k]>>i)&1)+(M[i]&N[k]).bit_count()for i in range(28))
        for k in range(4)]
    if any(g.count(1)!=7 or max(g)>1 or min(g)<-1 for g in gs):return 'gcore',None
    if any(h.count(1)!=5 or max(h)>1 or min(h)<-1 for h in hs):return 'hcore',None
    gp=tuple(sum(1<<i for i,b in enumerate(g)if b==1)for g in gs)
    dh=[]
    for g,p in zip(gs,gp):
        H=Counter((M[i]&p).bit_count()for i,z in enumerate(g)if z==-1)
        if any(k not in (1,2,3)for k in H)or H[1]>2 or H[2]>21 or H[3]>6:return 'dpos',None
        dh.extend([2-H[1],21-H[2],6-H[3]])
    pair_rhs=[2-adj(M,a,b)-(M[a]&M[b]).bit_count()for a,b in PAIRS]
    h_rhs=[]
    for f in gs+hs:
        h_rhs.extend(-4*f[i]-4-sum(f[j]for j in range(28)if M[i]>>j&1)for i in range(28))
    rhs=[71]+[14-m.bit_count()for m in M]+pair_rhs+[2]*4+h_rhs+dh
    return None,(rhs,gp)

def evaluate(M,gp,coef):
    # No Gram pruning is used: enumerate every balanced physical footprint
    # with the six-pair/shell restrictions that enter the separator.
    bad=[sum(1<<j for j in range(28)
             if j!=i and ((M[i]&M[j]).bit_count()+adj(M,i,j))==2)
         for i in range(28)]
    count=0
    def rec(m,w):
        nonlocal count
        if (m&P28).bit_count()==(m&NE28).bit_count():
            Z=[(m&v).bit_count()for v in N]
            L=[(m&v).bit_count()for v in E]
            if max(Z)<=1 and all(abs(a-b)<=1 for a,b in zip(Z,L)):
                d=[(m&v).bit_count()for v in gp]
                if all(1<=b<=3 if a else b<=1 for a,b in zip(Z,d)):
                    if all((m&r).bit_count()+((m>>i)&1)<=2 for i,r in enumerate(M)):
                        count+=1
                        z=[1]+[(m>>i)&1 for i in range(28)]
                        z.extend((m>>a)&(m>>b)&1 for a,b in PAIRS)
                        z.extend(int(a-b==1)for a,b in zip(Z,L))
                        for a in Z:z.extend(-a*((m>>j)&1)for j in range(28))
                        for a,b in zip(Z,L):z.extend((a-b)*((m>>j)&1)for j in range(28))
                        for a,b in zip(Z,d):z.extend(int(a and b==k)for k in (1,2,3))
                        assert sum(c*z[i]for i,c in coef)>=0
        while w:
            b=w&-w;w^=b;i=b.bit_length()-1
            mm=m|b
            if mm.bit_count()<=14:rec(mm,w&~bad[i])
    rec(0,(1<<28)-1)
    return count

def main(fn):
    records=json.load(open(fn))
    record={tuple((tuple(a),b,tuple(c),tuple(d))):(m,coeff)
            for a,b,c,d,m,coeff in records}
    counts=Counter()
    for sc,key,M in deck_records():
        reason,data=forms(M)
        if reason:
            counts[reason]+=1
            continue
        rhs,gp=data
        a,b,c,d=key
        m,raw=record.pop((tuple(a),b,tuple(c),tuple(d)))
        C=[(i,Fraction(v))for i,v in raw]
        den=lcm(*(v.denominator for _,v in C))
        coef=[(i,int(v*den))for i,v in C]
        assert sum(c*rhs[i]for i,c in coef)==-den
        got=evaluate(M,gp,coef)
        assert got==m
        counts['exact']+=1
        counts['masks']+=got
    assert not record
    print(sc,counts,flush=True)
    assert sc['marks']==55296 and sc['pair_marks']==2087 and sc['negative_deck']==134
    assert sc['both_decks']==19 and sc['deck_pairs']==336 and counts['exact']==65
    assert counts['dpos']==84 and counts['gcore']==187

if __name__=='__main__':main(sys.argv[1])

