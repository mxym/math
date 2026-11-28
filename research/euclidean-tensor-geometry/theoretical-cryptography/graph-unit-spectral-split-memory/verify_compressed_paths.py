#!/usr/bin/env python3
"""Constrained exact-length word spans without enumerating large lengths."""
from fractions import Fraction as F
from math import lcm


def mat(*rows):
    return rows


I=mat((1,0,0),(0,1,0),(0,0,1))
D=mat((-1,0,0),(0,1,0),(0,0,-1))
A=mat((1,1,0),(0,1,0),(0,0,1))
B=mat((1,0,0),(0,1,1),(0,0,1))
E=[(0,0,D),(0,1,I),(1,0,A),(1,1,B),(1,0,D)]


def mul(A,B):
    return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*B)) for row in A)


def entries(A):
    return A[0]+A[1]+A[2]


def independent(data, key):
    pivots={}
    picked=[]
    for item in data:
        row=list(map(F,key(item)))
        for p,v in sorted(pivots.items()):
            b=row[p]
            row=[a-b*c for a,c in zip(row,v)]
        for p,a in enumerate(row):
            if a:
                pivots[p]=tuple(v/a for v in row)
                picked.append(item)
                break
    return picked


def rank(R):
    return len(independent(R,lambda x:x))


def trace(A):
    return sum(A[i][i] for i in range(3))


def basis_alg():
    curr=[I]
    while True:
        nxt=independent(curr+[mul(M,X) for M in (A,B,D) for X in curr],entries)
        if len(nxt)==len(curr):
            return curr
        curr=nxt


def mm(P,Q):
    return {(u,v):independent((mul(B,A) for w in range(2)
                              for A in P[u,w] for B in Q[w,v]),entries)
            for u in range(2) for v in range(2)}


U={(u,v):[I] if u==v else [] for u in range(2) for v in range(2)}
S={(u,v):[M for a,b,M in E if (a,b)==(u,v)] for (u,v) in U}


def powers(t):
    x,y=U,S
    while t:
        if t&1:
            x=mm(x,y)
        t//=2
        if t:
            y=mm(y,y)
    return x


def literal(u,t):
    if not t:
        return [(u,I)]
    return [(v,mul(P,M)) for a,b,M in E if a==u for v,P in literal(b,t-1)]


def eq_spans(A,B,key):
    C=independent(A,key)
    D=independent(B,key)
    assert len(C)==len(D)==len(independent(C+D,key))


def joint_checks():
    C=basis_alg()
    G=[[trace(mul(A,B)) for B in C] for A in C]
    assert len(C)==5 and rank(G)==2
    units=[tuple(tuple(int(a==i and b==j) for b in range(3)) for a in range(3))
           for i,j in ((0,1),(1,2),(0,2))]
    for M in units:
        assert len(independent(C+[M],entries))==len(C)
        assert all(not trace(mul(M,N)) for N in C)
    assert mul(units[0],units[1])==units[2]
    assert all(not any(entries(mul(M,units[2]))) and not any(entries(mul(units[2],M))) for M in units)
    tests=0
    for k in range(11):
        for u in range(2):
            T=literal(u,k)
            P=powers(k)
            for v in range(2):
                eq_spans(P[u,v],[X for w,X in T if w==v],entries)
                tests+=1
    return len(C),rank(G),tests


def rowprofile(P,M0,M1):
    profs=[]
    for i in range(3):
        b=[tuple(int(j==i) for j in range(3))]
        Q={0:[],1:b}
        for t in range(7):
            Q={u:independent((mul((r,),M)[0] for w in range(2) for r in Q[w] for M in P[u,w]),lambda x:x)
               for u in range(2)}
            if t>1:
                for u in range(2):
                    if u==0: H=M0
                    else: H=M1
                    eq_spans(Q[u],[mul((x,),H)[0] for x in Q[u]],lambda x:x)
        checks=[tuple(rank([r[:3-j] for r in Q[u]]) for j in range(3)) for u in range(2)]
        assert checks[0]==checks[1]
        profs.append(checks[0])
    assert profs==[(3,2,1),(2,1,0),(1,0,0)]
    return profs


print("trace-algebra dimension, Gram rank, and literal path-span comparisons:",*joint_checks())
L=lcm(*range(1,19))
print("common loop length, compressed partial grade profiles:",L,
      rowprofile(powers(L),I,mat((1,0,0),(0,1,L),(0,0,1))))
T=10**35
P=powers(T)
widths=[len(P[u,v]) for u,v in P]
bits=max(abs(x).bit_length() for X in P.values() for M in X for x in entries(M))
assert widths==[5]*4 and bits<2*T.bit_length()+5
print("huge length bit width and retained word bit width:",T.bit_length(),bits,widths)

u,r=divmod(T,3)
word=mat((1,u,u*(u+1)//2),(0,1,u+r),(0,0,1))
eq_spans(P[1,1],P[1,1]+[word],entries)
assert word[0][2].bit_length()==229
print("explicit legal repeated path certificate bit width:",word[0][2].bit_length())
