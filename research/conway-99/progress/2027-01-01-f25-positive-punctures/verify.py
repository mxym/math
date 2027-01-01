"""All positive-deficit diagrams in a selected 25-Fano family with 28 strong pairs."""
from itertools import combinations, product, chain
from pathlib import Path
from collections import Counter
from fractions import Fraction
from math import prod
import sys,runpy

def bareiss(a):
    a=[v[:] for v in a]; d=1
    for i in range(len(a)-1):
        t=a[i][i]; assert t>0  # all leading principal minors are positive
        for j in range(i+1,len(a)):
            for k in range(i+1,len(a)):
                u=a[j][k]*t-a[j][i]*a[i][k];assert u%d==0
                a[j][k]=u//d
        d=t
    assert a[-1][-1]>0
    return a[-1][-1]

def sqclass(n):
    r=1;p=2
    while p*p<=n:
        e=0
        while n%p==0:n//=p;e^=1
        if e:r*=p
        p+=1
    return r*n

def patterns(groups,rows,g,h):
    V=groups[g];W=groups[h]
    if g==h:
        rem={u:rows[u][h] for u in V}
        def rec(i,edges):
            if i==len(V):yield tuple(edges);return
            u=V[i];c=rem[u]
            if c<0:return
            for t in combinations([v for v in V[i+1:] if rem[v]>0],c):
                for v in t:rem[v]-=1
                yield from rec(i+1,edges+[(u,v) for v in t])
                for v in t:rem[v]+=1
    else:
        rem={v:rows[v][g] for v in W}
        def rec(i,edges):
            if i==len(V):
                if all(z==0 for z in rem.values()):yield tuple(edges)
                return
            u=V[i]
            for t in combinations([v for v in W if rem[v]>0],rows[u][h]):
                for v in t:rem[v]-=1
                yield from rec(i+1,edges+[(u,v) for v in t])
                for v in t:rem[v]+=1
    yield from rec(0,[])

def shape(V,E):
    G={x:set() for x in V}
    for x,y in E:
        if x in G and y in G:G[x].add(y);G[y].add(x)
    rem=set(V); out=[]
    def key(x,y):
        return '('+''.join(sorted(key(v,x) for v in G[x] if v!=y))+')'
    while rem:
        c={next(iter(rem))};s=c.copy()
        while s:
            t=set.union(*(G[x] for x in s))-c;c|=t;s=t
        rem-=c
        deg=sum(len(G[x]) for x in c)
        if deg==2*len(c)-2:out.append(min(key(x,None) for x in c))
        else:
            assert all(len(G[x])==2 for x in c);out.append('C'+str(len(c)))
    return tuple(sorted(out))

def determinant(V,E):
    e={tuple(sorted((u,v))) for u,v in E};n=len(V)
    a=[[27*int(x==y)-9*int(tuple(sorted((x,y))) in e)+1 for y in V] for x in V]
    det=Fraction(bareiss(a),63**n)
    # det(K+J)/det(K) = 1 + 1^T K^{-1}1.  Here K=63 P_V.
    d0=bareiss(a)
    plus=[[v+1 for v in row] for row in a]
    invsum=63*(Fraction(bareiss(plus),d0)-1)
    tau=Fraction(44,9)+Fraction(4,81)*invsum
    return sqclass(det.numerator*det.denominator),tau

def main(src):
    s=runpy.run_path(str(src));result=[]
    for p in s['candidates'](28):
        for rr in s['feasible_totals'](p,38):
            rows=[];delta=[];groups={}
            for g,row in sorted(rr):
                groups[g]=list(range(len(rows),len(rows)+len(row)))
                rows.extend(row);delta.extend([g]*len(row))
            X=[i for i,g in enumerate(delta) if g%2]
            V=list(range(len(rows)));U=sorted(X+[i for i,g in enumerate(delta) if g==4 and rows[i][0]==0])
            assert (sum((4-delta[i])+rows[i][0]//delta[i] for i in X))%2==0
            m=25-sum((4-delta[i])+rows[i][0]//delta[i] for i in X)//2
            choices=[list(patterns(groups,rows,g,h)) for g in groups for h in groups if g<=h]
            counters=Counter();sh=set()
            for pats in product(*choices):
                E=tuple(chain.from_iterable(pats))
                sk=(shape(U,E),shape(V,E));counters[sk]+=1
                if sk not in sh:
                    sh.add(sk);cls,cs=zip(determinant(U,E),determinant(V,E))
            assert len(sh)==1
            item=(p,m,len(U),44-len(U),cls[0],len(V),44-len(V),cls[1],sum(counters.values()))
            print(item,cs,flush=True);result.append(item)
    assert [(m,u,du,n,dn) for p,m,u,ru,du,n,rn,dn,count in result]==[
        (19,13,2338,15,3535),(17,13,22,15,14),
        (21,12,109,14,6131),(21,12,805,15,42),(18,14,7539,16,3990)]
    print('PASS',sum(x[-1] for x in result),'labelled positive-deficit completions')
if __name__=='__main__': main(Path(sys.argv[1]))
