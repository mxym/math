#!/usr/bin/env python3
"""Exact low-peak centered rank-two elliptic exclusion in dimension twelve."""
from itertools import combinations, product

N=(31,15,15,15)
M=1024
P=tuple(combinations(range(4),2))

def chi(i,j):
    return -1 if (i&j).bit_count()%2 else 1

def real_profiles():
    for w in product((-12,-4,4,12),*((-16,-8,0,8,16),)*3):
        parts=[sum(chi(i,j)*w[j] for j in range(4)) for i in range(4)]
        if any(x%4 for x in parts): continue
        c=tuple(x//4 for x in parts)
        if c[0] not in (-9,-1,7): continue
        if any(abs(x)>n or x%4!=n%4 for x,n in zip(c,N)): continue
        if any(abs(c[0])+abs(x)>16 for x in c[1:]): continue
        yield c

def mono(powers):
    a,b,d,e=powers
    return lambda c:(c[0]**a)*(c[1]**b)*(c[2]**d)*(c[3]**e)

def one(i,j):
    return mono(tuple(j if x==i else 0 for x in range(4)))

def two(i,j,k):
    return mono(tuple(k if x in (i,j) else 0 for x in range(4)))

def slot(s):
    i,j=[i for i in (1,2,3) if i!=s]
    return lambda c:c[0]*c[s]+c[i]*c[j]

def cubic(c):
    return c[0]*(c[1]**2+c[2]**2+c[3]**2)+2*c[1]*c[2]*c[3]

def make(case):
    assert case in (0,1,2,3)
    rows=[]
    def eq(a,v,f):
        if a: rows.append((a,v,f,False))
    def upper(a,v,f):
        assert a>=0
        if a: rows.append((a,v,f,True))
    scalar={0:(254856,-51,1963008),1:(2189667,-582,11370240),
            2:(965598,-303,3559680),3:(965598,-303,3559680)}[case]
    eq(scalar[0],1023,mono((0,0,0,0)))
    eq(scalar[1],M*(3*31**2-2*31)-31**4,one(0,4))
    eq(scalar[2],527,lambda c:int(c[0]==-1))
    for i in (1,2,3):
        f=int(i<=case)
        if case==0: w=(9984,-70304,533,0)
        elif case==1 and i==1: w=(-183300,-494390,4355,7020)
        elif case==1: w=(-40300,-493090,4225,4420)
        else: w=(-84240,-170560,1495,3120)
        n=N[i]
        eq(w[0],M*f-n,one(i,1))
        eq(w[1],M*n-n*n,one(i,2))
        eq(w[2],M*(3*n*n-2*n)-n**4,one(i,4))
        if f: eq(w[3],M*(3*n-2)-n**3,one(i,3))
        else: upper(w[3],6*M*5-n**3,one(i,3))
    for i,j in P:
        if case==0: a=1014
        elif case==1: a=7800 if (i,j) in ((0,1),(2,3)) else 7020
        else: a=2730
        n,m=N[i],N[j]
        eq(a,M*n*m-n*n*m*m,two(i,j,2))
    eq((3432,26520,10920,10920)[case],-31*15**3,mono((1,1,1,1)))
    for s in (1,2,3):
        k=M-31*15-15**2
        a=2496 if case==0 else ((45240 if s==1 else 29640) if case==1 else 18720)
        upper(a,k,slot(s))
    upper((1248,7800,1560,1560)[case],2*M*25-(3*31*15**2+2*15**3),cubic)
    return rows

def main():
    assert __debug__
    PTS=list(real_profiles())
    assert len(set(PTS))==len(PTS)==124
    out={}
    for case in (0,1,2,3):
        rows=make(case)
        assert all(w>=0 for w,_,_,u in rows if u)
        vals=[sum(w*f(c) for w,_,f,_ in rows) for c in PTS]
        rhs=sum(w*v for w,v,_,_ in rows)
        assert min(vals)==0
        assert rhs==(-12060672,-120407040,-56309760,-101038080)[case]
        print(case,len(PTS),len(rows),min(vals),rhs)
    print("Exact scope: size 76 and m11=46, total XOR zero, rank-two elliptic with zero radical restriction, with one real A31 of cap9 <=20. Excluded.")

if __name__=="__main__":
    main()
