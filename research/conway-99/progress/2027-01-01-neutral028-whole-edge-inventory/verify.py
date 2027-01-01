#!/usr/bin/env python3
from itertools import combinations,product
from math import comb

def diagram(n,edges):
    return [[int(tuple(sorted((i,j))) in edges) for j in range(n)] for i in range(n)]

def d(K,M):return [3*(v in K)-sum(M[v][i] for i in K) for v in range(len(M))]
def num(K,M):return 21*len(K)+2*len(K)**2-14*sum(M[i][j] for i,j in combinations(K,2))
def refl(q,f,K,M):return [a-b for a,b in zip(d(K,M),f)],len(K)-q
def cost(q,f,K,M,n):return num(K,M)+n-2*sum(7*f[i]+2*q for i in K)
def check(K,M,first,fi,q,n,new,nq,nn):
    a,q1=refl(q,fi,K,M)
    assert a==new and q1==nq and cost(q,fi,K,M,n)==nn
    b,q0=refl(q1,a,K,M)
    assert b==fi and q0==q and cost(q1,a,K,M,nn)==n
for j in range(1,7):
    n=2*4**2-3*4+51-14*j
    assert n<55 or (n==57 and j==1 and 55+2*2>n)
# Q=u,v,c where h is a pendant on c if present.
edges={(0,1),(0,2),(1,2)}
for neg in (-1,0):
    M=diagram(3,edges);z=[1,1,neg]
    if neg==-1:check([0,1],M,0,z,0,28,[1,1,-1],2,36)
    else:
        check([0,1,2],M,0,z,0,28,[0,0,1],3,39)
        check([0,1,2],M,0,z,2,36,[0,0,1],1,23)
M=diagram(4,edges|{(2,3)})
check([0,1,2,3],M,0,[1,1,0,1],0,28,[0,0,0,1],4,46)
for hits in (0,1,2):
    for h in (-1,0):
        z=-h-hits
        assert (-1<=z<=1)==(hits<=1 or h==-1)
        if z==1:assert not hits
# At a 339 isolated p, four zeros can form any partial matching.
# Give it r forced distinct unmatched middles; enumerate all matchings.
match=[]
pairs=list(combinations(range(4),2))
for bits in product(range(2),repeat=6):
    es=[e for e,on in zip(pairs,bits) if on]
    vs=[i for edge in es for i in edge]
    if len(vs)==len(set(vs)): match.append(es)
bounds={}
for mask in range(8):
    paid=[ij for k,ij in enumerate(combinations(range(3),2)) if mask>>k&1]
    upper=0
    for p in range(3):
        r=sum(p in ij for ij in paid)
        j=max(len(es) for es in match if all(min(e)>=r for e in es))
        assert j==(4-r)//2
        upper+=r+j
    bounds[len(paid)]=max(bounds.get(len(paid),0),upper)
assert bounds=={0:6,1:6,2:7,3:9}
assert max(2+2*max(len(es) for es in match if all(0 not in e for e in es)),2*max(map(len,match)))==4
# The induced cycle on alternating 339 positives and middles:
n=6;M=diagram(6,{tuple(sorted((i,(i+1)%6))) for i in range(6)})
K=list(range(6));f=[1,0]*3;h=[0,1]*3
check(K,M,0,f,3,39,h,3,39)
for y in (1,3,5):
    S=[(y-1)%6,y,(y+1)%6];T=sorted(set(K)-set(S))
    z,_=refl(3,f,S,M);w,_=refl(3,h,T,M)
    assert z==[-i for i in w] and cost(3,f,S,M,39)==28 and cost(3,h,T,M,39)==28
ext=sum(2-M[i][j]-sum(a*b for a,b in zip(M[i],M[j])) for i,j in combinations(K,2))
assert ext==18 and 6*12-2*ext==36 and 99-6-ext-36==39
for k in range(7):
    for a,b in product((-1,0),repeat=2):
        if a+b==-k: assert k<=2 and ((a,b)==(-1,-1) if k==2 else True)
assert 36+6==42
print('PASS triangle/pendant true-shell involutions, matchings',len(match),'339 cap',bounds,'446 cap 4; extremal six-cycle 18/36/39')
