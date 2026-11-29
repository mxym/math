#!/usr/bin/env python3
"""Exact checks of two-list collision diversion and tree fiber transport."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random

if not __debug__:
    raise RuntimeError("Run with normal Python, not -O")
rnd=Random(102881)

def words(rs): return list(product(*(range(r) for r in rs)))
def add(x,y,rs): return tuple((a+b)%r for a,b,r in zip(x,y,rs))
def mixed(K,z,rs): return [add(a,z,rs) for a in K]
def distribution(K):
    out=defaultdict(Q)
    for x in K: out[x]+=Q(1,len(K))
    return out

def choose_offsets(rs,J,C):
    U=words(rs)
    U2=len(U)**2
    goals=[()] * J
    def objective(T):
        return sum(sum(C[x,y] for x in T[j] for y in T[k]) / (len(T[j])*len(T[k]))
                   for j in range(J) for k in range(J) if j!=k)
    E0=objective([U]*J)
    probes=0
    for j in range(J):
        for i,r in enumerate(rs):
            S=[[u for u in U if u[:len(z)]==z] for z in goals]
            old=objective(S)
            vals=[]
            for a in range(r):
                z=goals[j]+(a,)
                new=S[:]
                new[j]=[u for u in U if u[:len(z)]==z]
                vals.append(objective(new))
                probes+=1
            assert sum(vals)/r==old
            c=min(range(r), key=lambda c: vals[c])
            assert vals[c]<=old
            goals[j]+=(c,)
    E=objective([[x] for x in goals])
    assert E<=E0
    return goals,E,E0,probes

def label_g(x):
    return sum(2*i*a+a*a for i,a in enumerate(x))%13
def ga(x,y):
    return (x[0]+y[0],x[1]+y[1])
def gx(x,c):
    return (x[0]*c,x[1]*c)
def a2(x):
    return x[0]**2+x[1]**2
def vv(x,y,c=Q(1)):
    w=dict(x)
    for g,v in y.items(): w[g]=ga(w.get(g,(0,0)),gx(v,c))
    return w
def sq(A):
    return sum(a2(a) for a in A.values())
def second(X):
    assert X
    return sum(sq(x) for x in X)/len(X)
def avg(X):
    w={}
    for y in X: w=vv(w,y,Q(1,len(X)))
    return w
def shifted_table(V,H,rs):
    return [avg([V[add(x,a,rs)] for a in H]) for x in words(rs)]

firsts=seconds=queries=ignored=0
for rs in [(2,2),(3,2),(2,3),(2,2,2)]:
    U=words(rs)
    r=rs[0]
    tail=rs[1:]
    Y=words(tail)
    K=U+[(0,)*len(rs)]
    V=Y+[(0,)*len(tail)]
    S=len(K)
    J=3
    J2=3
    for z in range(4):
        if z==0:
            f=lambda x: (Q(3) if not any(x) else Q(0),Q(0))
        else:
            table={x:(Q(rnd.randrange(-4,5),3),Q(rnd.randrange(-4,5),4)) for x in U}
            f=lambda x: table[x]
        v={x:{label_g(x):f(x)} for x in U}
        f2={x:a2(f(x)) for x in U}
        R0=sum(f2.values())/len(U)

        C={}
        for s in U:
            for t in U:
                L=mixed(K,s,rs)
                M=mixed(K,t,rs)
                C[s,t]=sum(f2[add(x,a,rs)]*f2[add(x,b,rs)] for x in U for a in L for b in M)/(S*S*len(U))
        tags,cross,expected,p=choose_offsets(rs,J,C)
        assert expected==J*(J-1)*R0**2
        assert cross/(J*J)<=R0**2
        blocks=[mixed(K,x,rs) for x in tags]
        L=sum(blocks,[])
        A=len(L)
        Cs=[{x:avg([v[add((c,)+x,a,rs)] for a in L]) for x in Y} for c in range(r)]
        Rs=[{x:sum(f2[add((c,)+x,a,rs)] for a in L)/A for x in Y} for c in range(r)]
        Rc=[sum(w.values())/len(Y) for w in Rs]
        Top=[]
        for c in range(r):
            wc=sum(second([avg([v[add((c,)+x,a,rs)] for a in B]) for x in Y]) for B in blocks)/J**2
            assert 0<=wc<=Rc[c]/J
            ignored+=1
            Top.append(wc)
        # The second list must cover arbitrary pairs of child digits and first-list shifts.
        summed={x:sum(Rs[c][x] for c in range(r)) for x in Y}
        C2={}
        for s in Y:
            for t in Y:
                X1=mixed(V,s,tail)
                X2=mixed(V,t,tail)
                C2[s,t]=sum(summed[add(x,a,tail)]*summed[add(x,b,tail)]
                            for x in Y for a in X1 for b in X2)/(len(V)**2*len(Y))
        tags2,cr2,E2,p2=choose_offsets(tail,J2,C2)
        assert E2==J2*(J2-1)*sum(Rc)**2
        assert cr2/J2**2<=sum(Rc)**2
        blocks2=[mixed(V,x,tail) for x in tags2]
        B2=sum(blocks2,[])
        for c in range(r):
            qs=Cs[c]
            dd={x:vv(Cs[c][x],avg([Cs[e][x] for e in range(r)]),-1) for x in Y}
            tau1=second(shifted_table(qs,B2,tail))
            tau2=second(shifted_table(dd,B2,tail))
            same=[sum(second(shifted_table(H,B,tail)) for B in blocks2)/J2**2 for H in (qs,dd)]
            M=max(Rc)
            assert 0<=same[0]<=M/J2 and 0<=same[1]<=4*M/J2
            rootmean=sq(avg(list(qs.values())))
            dropmean=sq(avg(list(dd.values())))
            bias=Q(1,len(V))
            assert 0<=tau1-rootmean<=bias*bias*second(list(qs.values()))
            assert 0<=tau2-dropmean<=bias*bias*second(list(dd.values()))
            # Explicitly verify each secondary cross collision, including same first-list blocks.
            for i,xs in enumerate(blocks2):
                for j,ys in enumerate(blocks2):
                    if i==j: continue
                    s,z=xs[0],ys[-1]
                    for a,b in [(L[0],L[0]),(L[0],L[-1]),(L[-1],L[-1])]:
                        for e in range(r):
                            corr=sum(f2[add((c,)+add(x,s,tail),a,rs)]*
                                     f2[add((e,)+add(x,z,tail),b,rs)] for x in Y)/len(Y)
                            assert corr<=A*A*len(B2)**2*sum(Rc)**2
                            queries+=1
            ignored+=2
        firsts+=1
        seconds+=1
        queries+=p+p2

# Base message pruning and bottom-up telescoping at the level of whole words.
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def tensor(xs): return tuple(prod(x) for x in product(*xs)) if xs else (Q(1),)
def mv(A,x): return tuple(dot(row,x) for row in A)
def root_labels(ch,ds,D,L,g,h):
    n=len(ch);G=367
    allwords=words(ds)
    # Each L has average Frobenius square <=1, hence canonical row covariance <=I.
    for d,Lv in zip(ds,L):
        assert sum(sum(z*z for row in A for z in row) for A in Lv)/d<=1
    trans=[]
    term=[]
    masks=[]
    for v,C in enumerate(ch):
        H=defaultdict(lambda: [Q(0)]*D[v])
        for x in range(ds[v]):
            for tup in product(*(trans[c].items() for c in C)):
                a=(g[v][x]+sum(b for b,_ in tup))%G
                u=mv(L[v][x],tensor([z for _,z in tup]))
                for i,z in enumerate(u): H[a][i]+=z/ds[v]
        retained={k:val for k,val in H.items() if dot(val,val)>=h*h}
        masks.append(set(retained))
        trans.append(retained)

    for x in allwords:
        vals=[];labs=[]
        for v,C in enumerate(ch):
            vals.append(mv(L[v][x[v]],tensor([vals[c] for c in C])))
            labs.append((g[v][x[v]]+sum(labs[c] for c in C))%G)
        term.append((vals[-1][0],labs))
    def at(k):
        Z=defaultdict(Q)
        for z,labs in term:
            if all(labs[v] in masks[v] for v in range(k)): Z[labs[-1]]+=z/len(term)
        return Z
    root=at(0)
    prev=root
    steps=0
    for k in range(1,n+1):
        Z=at(k)
        maxerr=max((abs(Z[x]-prev[x]) for x in set(Z)|set(prev)),default=0)
        assert maxerr**2<=h*h*D[k-1]
        prev=Z
        steps+=1
    assert all((trans[-1].get(k,[0])[0])==prev[k] for k in set(trans[-1])|set(prev))
    E=[abs(root[k]-prev[k]) for k in set(root)|set(prev)]
    assert sum(E)<=1
    assert (sum(x*x for x in E))**2<=n*n*h*h*max(D)
    return len(allwords),steps

trees=numwords=masks=0
for ch in [[(),(),(0,1)], [(),(),(0,1),(),(),(3,4),(2,5)], [(),(0,),(1,),(),(2,3)]]:
    n=len(ch)
    for t in range(8):
        D=[rnd.randrange(1,4) for v in ch];D[-1]=1
        ds=[2]*n
        if t%3==1: ds[-1]=1
        L=[]
        for v,C in enumerate(ch):
            W=prod(D[c] for c in C)
            L.append([[[Q(rnd.randrange(-4,5),5*D[v]*W) for j in range(W)]
                       for i in range(D[v])] for _ in range(ds[v])])
        g=[[rnd.randrange(367) for x in range(d)] for d in ds]
        w,s=root_labels(ch,ds,D,L,g,Q(1,9+t*2))
        trees+=1;numwords+=w;masks+=s

print("PASS first lists, second lists, exact objectives/collisions, omissions",
      firsts,seconds,queries,ignored)
print("PASS sparse tree transport, words, telescoping masks",trees,numwords,masks)
