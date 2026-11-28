#!/usr/bin/env python3
"""Exact finite inversion and centred area distributions."""
from collections import Counter, defaultdict
from math import comb

def add_shift(out, q, t):
    for i, a in enumerate(q):
        out[i+t] += a

def inversion_samples():
    cur=[[1]]
    recorded=[]
    for n in range(1,65):
        nxt=[]
        for k in range(n+1):
            row=[0]*(k*(n-k)+1)
            # Last letter is a shear: every previous translation adds one.
            if k>0:
                add_shift(row,cur[k-1],n-k)
            # Last letter is a translation: no new inversions.
            if k<n:
                add_shift(row,cur[k],0)
            nxt.append(row)
            assert all(q>0 for q in row)
            total=sum(row)
            assert total==comb(n,k)
            mean2=k*(n-k)
            second4=sum((2*j-mean2)**2*c for j,c in enumerate(row))
            assert 3*second4==total*k*(n-k)*(n+1)
        cur=nxt
        if n in (8,16,32,64):
            peak=max(map(max,cur))
            guessed=sum(map(max,cur))
            assert n*n//4+1==max(map(len,cur))
            # Exact comparisons to both entropy scales, no floating tests.
            assert (1<<n)//2 <= n*n*peak <= 4*(1<<n)
            assert (1<<(2*n)) <= n**3*guessed**2 <= 100*(1<<(2*n))
            recorded.append((n,peak,guessed,max(map(len,cur))))
    return recorded

def centred_samples():
    steps=((1,0),(-1,0),(0,1),(0,-1))
    C=Counter({(0,0,0):1})
    recorded=[]
    for n in range(1,15):
        D=Counter()
        for (x,y,z),v in C.items():
            for a,b in steps:
                D[x+a,y+b,z+x*b]+=v
        C=D
        total=4**n
        assert sum(C.values())==total
        assert sum(x*x*v for (x,y,z),v in C.items())*2==n*total
        assert sum((2*z-x*y)**2*v for (x,y,z),v in C.items())*2==comb(n,2)*total
        peaks=defaultdict(int)
        for (x,y,z),v in C.items():
            if v>peaks[x,y]:
                peaks[x,y]=v
        if n in (4,8,12,14):
            peak=max(C.values())
            guessed=sum(peaks.values())
            assert total//4 <= n*n*peak <= 8*total
            assert total//2 <= n*guessed <= 12*total
            recorded.append((n,len(C),peak,guessed))
    return recorded

if __name__=="__main__":
    print("biased two-letter exact samples:",inversion_samples())
    print("centred two-step exact samples:",centred_samples())
