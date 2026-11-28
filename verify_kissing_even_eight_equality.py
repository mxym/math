#!/usr/bin/env python3
"""Solver-free, arbitrary-integer verification of both D4 exclusions for eight-point quartic equality."""
from itertools import combinations, permutations, product
from fractions import Fraction as F
from math import isqrt, prod
from pathlib import Path
import json, zlib, base64
if not __debug__:
    raise RuntimeError("Run without -O: certificate checks use assert.")
K=4096; DEN=4*K**4
E=list(combinations(range(8),2))
ix={p:k for k,p in enumerate(E)}
R=[[ix[(j,4+i)] for j in range(4)] for i in range(4)]
S=[[2,1,-1,0],[1,2,0,1],[-1,0,2,1],[0,1,1,2]]

def det(a):
    if len(a)==1:return a[0][0]
    return sum((-1)**j*t*det([[v for k,v in enumerate(r) if k!=j] for r in a[1:]]) for j,t in enumerate(a[0]))

def gram_census():
    canon=set()
    for a,b,c,d in product((-1,0,1),repeat=4):
        if min(a,b,c,d)>=0:continue
        g=[[2,1,a,b],[1,2,c,d],[a,c,2,1],[b,d,1,2]]
        if any(det([[g[i][j]for j in v]for i in v])<0 for t in range(1,5) for v in combinations(range(4),t)):continue
        canon.add(min((a,b,c,d),(b,a,d,c),(c,d,a,b),(d,c,b,a),(a,c,b,d),(b,d,a,c),(c,a,d,b),(d,b,c,a)))
    expected=[(-1,-1,-1,-1),(-1,-1,-1,0),(-1,-1,0,0),(-1,-1,0,1),(-1,0,0,-1),(-1,0,0,0),(-1,0,0,1),(-1,0,1,1)]
    assert sorted(canon)==expected and det(S)==4

def triangle_refine(lo,hi):
    # Q is a matrix of lower bounds for the signed list (s,u,-s,-u).
    n=8;Q=[[-K]*16 for _ in range(16)]
    for i in range(16):Q[i][i]=K
    for k,(i,j) in enumerate(E):
        for a,b,c in [(i,j,lo[k]),(8+i,8+j,lo[k]),(i,8+j,-hi[k]),(8+i,j,-hi[k])]:
            Q[a][b]=Q[b][a]=c
    for v in range(16):
        row=Q[v][:]
        for i in range(16):
            a=row[i]
            for j in range(i,16):
                b=row[j]
                if a+b<0:continue
                z=(K*K-a*a)*(K*K-b*b);s=isqrt(z);s+=s*s<z
                h=(a*b-s)//K
                if h>Q[i][j]:Q[i][j]=Q[j][i]=h
    l=[Q[i][j]for i,j in E];h=[-Q[i][8+j]for i,j in E]
    return l,h

def major(l,h,m,b):
    # Integer variable x=K*inner product; bound 4x^4-K^2 x^2 by m*x+b.
    def H(x):return m*x+b-4*x**4+K*K*x*x
    def H1(x):return m-16*x**3+2*K*K*x
    def H2(x):return 2*K*K-48*x*x
    def rec(a,c,d):
        A=H(a);B=H(c);assert A>=0 and B>=0
        if a==c or (a>=0 and 24*a*a>=K*K) or (c<=0 and 24*c*c>=K*K):return
        e=c-a
        if min(12*A+3*e*H1(a),12*A+6*e*H1(a)+e*e*H2(a),12*B-3*e*H1(c))>=0:return
        assert d<24
        mid=F(a+c,2);rec(a,mid,d+1);rec(mid,c,d+1)
    pts=sorted(set([l,h,*[l+(h-l)*j//4 for j in (1,2,3)],*([0]if l<0<h else [])]))
    if l==h:assert H(l)>=0
    for a,c in zip(pts,pts[1:]):rec(a,c,0)

def root_box(anchor):
    lo=[-K//2]*28;hi=[K]*28
    for k,(i,j)in enumerate(E):
        if j<4:lo[k]=hi[k]=K*S[i][j]//2
        elif i>=4:hi[k]=K//2
    lo[ix[(4,5)]]=-K;hi[ix[(4,5)]]=-K//2
    for i,group in enumerate(((0,1),(2,3),(1,3),(1,3))):
        for j in range(4):
            k=R[i][j]
            if j in group:lo[k]=K//2
            elif i<2:hi[k]=K//2
    for k in R[anchor]:hi[k]=min(hi[k],(199*K+199)//200)
    return lo,hi

def check(anchor,data):
    trace=iter(data);count=[0,0]
    def walk(lo,hi):
        count[0]+=1
        lo,hi=triangle_refine(lo,hi)
        assert all(l<=h for l,h in zip(lo,hi))
        node=next(trace)
        if node[0]=='s':
            k,t=node[1:];assert 0<=k<28 and lo[k]<t<hi[k]
            l=lo[:];l[k]=t;walk(l,hi)
            h=hi[:];h[k]=t;walk(lo,h)
            return
        assert node[0]=='d';count[1]+=1
        const=0;coef=[0]*28
        for r,w,lines in node[1]:
            assert 0<=r<4 and type(w) is int and w>=0 and len(lines)==4
            const-=w*3*DEN//4
            for k,(m,b) in zip(R[r],lines):
                major(lo[k],hi[k],m,b);const+=w*b;coef[k]+=w*m
        for a,v in node[2]:
            assert type(a) is int and a>=0 and len(v)==8 and all(type(x)is int for x in v)
            const+=a*DEN*sum(x*x for x in v)
            for k,(i,j)in enumerate(E):coef[k]+=a*2*v[i]*v[j]*(DEN//K)
        assert const+sum(c*(h if c>=0 else l) for c,l,h in zip(coef,lo,hi))<0
    walk(*root_box(anchor));assert next(trace,None) is None
    return count

def run(data):
    gram_census()
    f=lambda t:F(t)**4-F(t)**2/4
    assert (f(1)-f(F(199,200)))*100>F(173,100)
    assert F(5,4)+F(2,10)+F(1,100)+F(1,4)<F(173,100)
    for anchor,text in zip((0,2),data,strict=True):
        trace=json.loads(zlib.decompress(base64.b85decode(text)))
        count=check(anchor,trace);assert count==[127,64]
        print('D4 anchor',anchor,':',count[0],'closed nodes,',count[1],'integer dual leaves')
    print('PASS: 8 marked Gram classes; both nonlocal obstructions; local deficit positive.')
if __name__=='__main__':
    run(json.loads(Path(__file__).with_name('kissing_even_eight_equality_witness.json').read_text()))
