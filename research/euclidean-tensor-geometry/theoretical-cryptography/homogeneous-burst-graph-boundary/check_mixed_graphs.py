# Exact trace multiplication under every three-, four-, and five-letter graph.
from collections import defaultdict
from itertools import combinations
from heapq import heappush,heappop

def normal(w,ind):
    E=[[] for _ in w]
    indeg=[0]*len(w)
    for i,a in enumerate(w):
        for j in range(i+1,len(w)):
            b=w[j]
            if a==b or tuple(sorted((a,b))) not in ind:
                E[i].append(j)
                indeg[j]+=1
    Q=[]
    for i,a in enumerate(w):
        if indeg[i]==0:
            heappush(Q,(a,i))
    out=[]
    while Q:
        a,i=heappop(Q)
        out.append(a)
        for j in E[i]:
            indeg[j]-=1
            if indeg[j]==0:
                heappush(Q,(w[j],j))
    return "".join(out)
def factor(B,ind):
    T=defaultdict(int,{"":1})
    for w in B:
        T[normal(w,ind)]+=1
    return tuple(sorted(T.items()))
def mul(X,Y,ind):
    T=defaultdict(int)
    for x,a in X:
        for y,b in Y:
            T[normal(x+y,ind)]+=a*b
    return T
G=C1=C2=0
for n in range(3,6):
    A="abcde"[:n]
    E=list(combinations(A,2))
    for mask in range(1,(1<<len(E))-1):
        I={r for i,r in enumerate(E) if (mask>>i)&1}
        abc=next((r for r in combinations(A,3) if 0<len(I&set(combinations(r,2)))<3),None)
        assert abc is not None
        S=I&set(combinations(abc,2))
        if len(S)==1:
            a,b=next(iter(S))
            c=next(x for x in abc if x not in (a,b))
            X,V,Z=a+c+b,b+c+a,a+c+a
            C1+=1
        else:
            b=next(v for v in abc if all(v in t for t in S))
            a,c=[v for v in abc if v!=b]
            X,V,Z=a+c,c+a,a+b
            C2+=1
        assert normal(Z+V,I)==normal(X+Z,I)
        assert normal(X,I)!=normal(V,I)
        u,v,r,s=factor([X],I),factor([V,Z],I),factor([X,Z],I),factor([V],I)
        assert set((u,v))!=set((r,s))
        T1,T2=mul(u,v,I),mul(r,s,I)
        assert T1==T2 and sum(T1.values())==6
        G+=1
print("mixed graphs / one-edge witnesses / two-edge witnesses:",G,C1,C2)
print("PASS exhaustive induced mixed-triple product identities")
