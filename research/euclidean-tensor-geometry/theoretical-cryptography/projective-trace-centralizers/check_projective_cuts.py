#!/usr/bin/env python3
"""Check the complete projective ideal lattice against exhaustive exact rank-one cuts."""
from collections import Counter, defaultdict
from itertools import combinations, product
import random
A=range(3); PAIRS=list(combinations(A,2)); PRIME=2

def counts(word):
    return tuple(word.count(a) for a in A)
def key(word,D):
    return counts(word),tuple(tuple(a for a in word if a in e) for e in sorted(D))
def bits(word,D):
    seen=[0]*len(A); pos={}; placed=[]
    for a in word:
        x=(a,seen[a]); seen[a]+=1; pos[x]=len(pos); placed.append(x)
    labels=sorted(placed)
    return tuple(labels),{(i,j):int(pos[labels[i]]<pos[labels[j]])
        for i,j in combinations(range(len(labels)),2)
        if labels[i][0]==labels[j][0] or tuple(sorted((labels[i][0],labels[j][0]))) in D}

def poly_mul(p,q):
    o=defaultdict(int)
    for a,x in p.items():
        for b,y in q.items():
            # two disjoint bit planes hold exponents 0, 1, 2
            o[(a^b,a&b)]+=x*y
    return {a:c%PRIME for a,c in o.items() if c%PRIME}
def derivative(p,b):
    return {a^b:v for a,v in p.items() if a&b}

def graph(law,D):
    B=[bits(w,D)[1] for w,_ in law]; L=len(law[0][0]); names=sorted(B[0])
    vals=[[b[e] for b in B] for e in names]
    adj=[set() for _ in range(L)]
    active=[]
    for e,(i,j) in enumerate(names):
        if 1 in vals[e]: adj[i].add(j)
        if 0 in vals[e]: adj[j].add(i)
        if len(set(vals[e]))==2: active.append(e)
    P=Counter()
    for k,(_,weight) in enumerate(law):
        P[sum(1<<i for i,e in enumerate(active) if vals[e][k]!=vals[e][0])]+=weight
    deriv=[derivative(P,1<<i) for i in range(len(active))]
    for i,j in combinations(range(len(active)),2):
        if poly_mul(P,derivative(deriv[i],1<<j))!=poly_mul(deriv[i],deriv[j]):
            # Use a root in each edge-pair union; components of this graph
            # generate all pair-endpoint equivalences.
            v=names[active[i]]+names[active[j]]
            root=v[0]
            for t in set(v[1:])-{root}: adj[root].add(t); adj[t].add(root)
    return adj

def restrict(word,labs,chosen):
    cur=[0]*len(A); keep={labs[i] for i in chosen}; res=[]
    for a in word:
        ix=(a,cur[a]); cur[a]+=1
        if ix in keep: res.append(a)
    return tuple(res)

def independent_cut(law,D,S):
    labs=bits(law[0][0],D)[0]; T=set(range(len(labs)))-S
    if any(j in S and i not in S and labs[i][0]==labs[j][0]
           for i,j in combinations(range(len(labs)),2)): return False
    joint=Counter(); row=Counter(); col=Counter()
    for word,w in law:
        u=restrict(word,labs,S); v=restrict(word,labs,T)
        x,y=key(u,D),key(v,D)
        if key(u+v,D)!=key(word,D): return False
        joint[x,y]+=w; row[x]+=w; col[y]+=w
    (x0,y0),v0=next(iter(joint.items()))
    return all((joint[x,y]*v0-joint[x,y0]*joint[x0,y])%PRIME==0 for x in row for y in col)

def sccs(adj):
    components=[]; left=set(range(len(adj)))
    def reach(v):
        got={v}; todo=[v]
        while todo:
            for x in adj[todo.pop()]:
                if x not in got: got.add(x);todo.append(x)
        return got
    R=[reach(v) for v in range(len(adj))]
    while left:
        v=min(left); C={u for u in R[v] if v in R[u]}
        components.append(C); left-=C
    return components

def slice_at_pivot(law,D,S):
    labs=bits(law[0][0],D)[0]
    T=set(range(len(labs)))-S
    pivot=key(restrict(law[0][0],labs,T),D)
    return [(restrict(word,labs,S),z) for word,z in law
            if key(restrict(word,labs,T),D)==pivot]

def product_table(lists,D):
    t=defaultdict(int)
    for picks in product(*lists):
        word=sum((w for w,z in picks),())
        q=1
        for w,z in picks: q=q*z%PRIME
        t[key(word,D)]=(t[key(word,D)]+q)%PRIME
    return {w:c for w,c in t.items() if c}

def topo(C,adj):
    C=list(C); out=[]
    while C:
        j=next(j for j,t in enumerate(C) if not any(v in t for i,s in
          enumerate(C) if i!=j for u in s for v in adj[u]))
        out.append(C.pop(j))
    return out

def monic(t):
    v=pow(t[max(t)],-1,PRIME)
    return {w:z*v%PRIME for w,z in t.items()}


case_n=cut_n=ideal_n=atom_n=rank_n=zero_aug=0
rng=random.Random(20261129)
for PRIME,mode in product((2,3,5),range(8)):
    D={e for i,e in enumerate(PAIRS) if (mode>>i)&1}
    levels=defaultdict(dict)
    for l in range(1,5):
      for w in product(A,repeat=l):
        levels[counts(w)][key(w,D)]=w
    for shape,tab in sorted(levels.items()):
        W=sorted(tab.values()); size=len(W); L=sum(shape)
        if size<=5:
            masks=list(range(1,1<<size))
        else:
            masks=sorted({(1<<size)-1,1,(1<<size)-2,*[rng.randrange(1,1<<size) for _ in range(28)]})
        for m in masks:
            wts=[rng.randrange(1,PRIME) if (m>>i)&1 else 0 for i in range(size)]
            law=[(w,z) for w,z in zip(W,wts) if z]
            adj=graph(law,D); C=sccs(adj); case_n+=1
            zero_aug+=sum(q for _,q in law)%PRIME==0
            # All SCC ideals equal actual feasible independent cuts.
            for mask in range(1<<L):
                S={i for i in range(L) if (mask>>i)&1}
                ideal=not any(i not in S and any(j in S for j in adj[i]) for i in range(L))
                brute=independent_cut(law,D,S)
                assert ideal==brute,(mode,law,S,adj,ideal,brute)
                cut_n+=1; ideal_n+=ideal
            for c in C:
                own=slice_at_pivot(law,D,c); rank_n+=len(own)
                assert len(c)==len(own[0][0])
                for sub in range(1,(1<<len(c))-1):
                    assert not independent_cut(own,D,{i for i in range(len(c)) if sub>>i&1})
                atom_n+=1
            actual={key(w,D):v for w,v in law}
            assert monic(product_table([slice_at_pivot(law,D,q) for q in topo(C,adj)],D))==monic(actual)
print("listed laws / all occurrence cuts / normalized prefix ideals:",case_n,cut_n,ideal_n)
print("projective SCC atoms / summed slice supports / zero augmentation:",atom_n,rank_n,zero_aug)
