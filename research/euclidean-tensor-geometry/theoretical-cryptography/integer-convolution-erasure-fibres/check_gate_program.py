#!/usr/bin/env python3
from itertools import product
from random import Random

G=((0,4),(0,1),(0,4,3),(0,4,3,1),(0,4,2))
def gate(a,t,row):
    return sum((1 if j==0 else -1)*(a[t-h] if 0<=t-h<len(a) else 0) for j,h in enumerate(G[row]))
def plan(w,T):
    N=max(1,T,sum(w)); v=[]; active=[]
    for i,num in enumerate(w):
        enc=bin(num)[2:]
        v.extend(((0,1),(0,0),(0,N),(0,N)));active.extend((None,None,1,0))
        for j,ch in enumerate(enc):
            v.extend(((0,1),(0,N),(0,N),(0,N)));active.extend((0,2+int(ch),1,0 if j<len(enc)-1 else 4))
    v[-1]=(T,T)
    v.extend(((0,0),)*4);active.extend((None,)*4)
    return N,v,active
def trajectories(w,T):
    N,v,A=plan(w,T); n=len(v)
    states=[[]]
    for t,((lo,hi),i) in enumerate(zip(v,A)):
        new=[]
        for seq in states:
            if i is None:
                assert hi-lo<=1
                vals=range(lo,hi+1)
            else:
                vals=(sum(seq[t-l] if t>=l else 0 for l in G[i][1:]),)
            for x in vals:
                if lo<=x<=hi:
                    q=seq+[x]
                    assert i is None or gate(q,t,i)==0
                    new.append(q)
        states=new
    result=[]
    for seq in states:
        h=[[-gate(seq,t,i) for i in range(5)] for t in range(n)]
        assert max(abs(x) for ht in h for x in ht)<=4*N
        assert all(a is None or h[t][a]==0 for t,a in enumerate(A))
        assert all(gate(seq,t,i)==0 for t in range(n,n+4) for i in range(5))
        b=[]; last=0
        for a in w:
            b.append(seq[last]);last+=4*(1+len(bin(a)[2:]))
        result.append(tuple(b))
    return sorted(result)

def digit_ss(n, cs):
    nW=[0]*n; nV=[0]*n
    def digit(j):return 10**j
    for i in range(n):nW[i]=nV[i]=digit(i)
    for j,c in enumerate(cs):
        for i,sgn in c:
            if sgn:nW[i]+=digit(n+j)
            else:nV[i]+=digit(n+j)
    weights=[a for pair in zip(nW,nV) for a in pair]
    for j in range(len(cs)):weights.extend([digit(n+j),2*digit(n+j)])
    target=sum(digit(i) for i in range(n))+sum(4*digit(n+j) for j in range(len(cs)))
    return weights,target

r=Random(30881)
nc=selections=longs=0
for weights in list(product(range(4),repeat=3))+[(0,),(0,0),(7,7,7,7),(1,3,7,15),(2**50+5,9,2**57+17,0)]:
    S=list(product((0,1),repeat=len(weights)))
    sums=[sum(a*x for a,x in zip(weights,b)) for b in S]
    targets=list(range(sum(weights)+2)) if sum(weights)<100 else [*sorted(set(sums)),sum(weights)+1]
    if sum(weights)>=100:longs+=len(targets)
    for T in targets:
        expected=sorted(b for b,v in zip(S,sums) if v==T)
        assert trajectories(weights,T)==expected
        nc+=1;selections+=len(expected)
formulas=truths=0
for k in range(1,4):
    for _ in range(18):
        c=tuple(tuple((r.randrange(k),r.randrange(2)) for _ in range(3)) for _ in range(r.randrange(3)))
        w,T=digit_ss(k,c)
        S=trajectories(w,T)
        sat={a for a in product((0,1),repeat=k) if all(any(a[i]==s for i,s in cl) for cl in c)}
        assert len(S)==len(sat)==len({tuple(b[::2][:k]) for b in S})
        assert {tuple(b[::2][:k]) for b in S}==sat
        formulas+=1;truths+=len(S)
print("subset programs / Boolean subset witnesses / long-word targets:",nc,selections,longs)
print("three-clause formulas / exact projected witnesses:",formulas,truths)
