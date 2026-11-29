#!/usr/bin/env python3
"""Exact masked rank jumps vs direct finite supports; singleton-mask count boundary."""
from itertools import product
from random import Random

def plus(dst,v,a,p):
    for i,z in v.items():
        y=(dst.get(i,0)+a*z)%p
        if y: dst[i]=y
        else: dst.pop(i,None)

def basis(vs,p):
    P={}
    for v in vs:
        v=dict(v)
        while v:
            k=min(v)
            if k in P: plus(v,P[k],-v[k],p)
            else:
                a=pow(v[k],-1,p)
                P[k]={j:a*z%p for j,z in v.items()}
                break
    return list(P.values())

def pair(row,c,p):
    return sum(row.get(i,0)*v for i,v in c.items())%p

def digs(n,b):
    w=[]
    while n:
        n,r=divmod(n,b)
        w.append(r)
    return tuple(w)

def value(w,b):
    n=0
    for r in reversed(w):
        n=b*n+r
    return n

def mask_edges(q,r):
    # q=0 has two successors on every symbol (parallel accepting paths).
    # The other successors differ across symbols, so support truly is masked.
    if q==0:
        return [1,2]
    if q==1:
        return [1] if r%2==0 else [2]
    return [1] if r%3==0 else [2]

def accepts(word):
    # Definition-side enumerator regards NFA paths as a SET of endpoints.
    qq={0,2}
    for r in word:
        qq={u for q in qq for u in mask_edges(q,r)}
    return bool(qq&{1})

def trie_model(tables,b,rk):
    init=[]
    edges=[]
    term=[{} for _ in range(rk)]
    labels=set()
    words={}
    for ad,table in enumerate(tables):
        pref={():len(words)}
        words[ad,()]=pref[()]
        for n,v in table.items():
            w=digs(n,b)
            for j in range(1,len(w)+1):
                u=w[:j]
                if u not in pref:
                    pref[u]=len(words)
                    words[ad,u]=pref[u]
            idx=3*pref[w]+1
            for k,a in enumerate(v):
                if a: term[k][idx]=a
        init.append([{3*pref[()]:1},{3*pref[()]+2:1}])
        for u,k in pref.items():
            if u:
                r=u[-1]
                h=pref[u[:-1]]
                labels.add(r)
                for q in (0,1,2):
                    for z in mask_edges(q,r):
                        edges.append((r,3*h+q,3*k+z))
    return init,edges,term,labels

def exact_prefix_rows(initial,edges,p):
    out=[basis(initial,p)]
    while out[-1]:
        rows=({j:row[i]} for _,i,j in edges for row in out[-1] if i in row)
        out.append(basis(rows,p))
    return out

def right(cols,edges,r,p):
    return basis(({i:v[j]} for rv,i,j in edges if rv==r for v in cols if j in v),p)

def hit(R,L,p):
    return any(pair(v,w,p) for v in R for w in L)

def clean_terminal(vs,cs,p):
    ans=[]
    for c in cs:
        z={}
        for i,v in c.items():
            plus(z,vs[i],v,p)
        if z: ans.append(z)
    return ans

def kernel_step(cs,read,p):
    vals=[pair(c,read,p) for c in cs]
    i=next(j for j,v in enumerate(vals) if v)
    ans=[]
    for j,c in enumerate(cs):
        if j!=i:
            v=dict(c)
            plus(v,cs[i],-vals[j]*pow(vals[i],-1,p),p)
            ans.append(v)
    return ans

def greedy(tables,p,b,rk):
    initial,edges,term,lab=trie_model(tables,b,rk)
    rows=[exact_prefix_rows(x,edges,p) for x in initial]
    cs=[{i:1} for i in range(rk)]
    addr=[]
    while cs:
        V=clean_terminal(term,cs,p)
        winners=[]
        for a,aa in enumerate(rows):
            length=next((i for i,R in enumerate(aa) if hit(R,V,p)),None)
            if length is None: continue
            L=V
            w=[]
            for j in range(length-1,-1,-1):
                for r in sorted(lab):
                    U=right(L,edges,r,p)
                    if hit(aa[j],U,p):
                        w.append(r)
                        L=U
                        break
                else: raise AssertionError("lost path")
            winners.append((length,tuple(w),a))
        if not winners: break
        l,w,a=min(winners)
        n=value(w[::-1],b)
        assert len(digs(n,b))==l and accepts(digs(n,b))
        rd={i:v for i,v in enumerate(tables[a][n]) if v}
        cs=kernel_step(cs,rd,p)
        addr.append((n,a))
    return addr,cs

def direct(tables,p,b,rk):
    reads=[]
    for a,x in enumerate(tables):
        for n,v in x.items():
            w=digs(n,b)
            if accepts(w):
                reads.append((len(w),w[::-1],a,n,v))
    reads.sort()
    selected=[]
    prior=[]
    for _,_,a,n,v in reads:
        row={i:y for i,y in enumerate(v) if y}
        nxt=basis([*prior,row],p)
        if len(nxt)>len(prior):
            selected.append((n,a))
            prior=nxt
    return selected,prior,len(reads)

def mask_rank_panels():
    rr=Random(2377887)
    cases=reads=rchanges=0
    for b in (2,3,13,2**85+73):
        for z in range(22):
            p=(2,3,5)[z%3]
            rk=rr.randrange(1,7)
            ntab=rr.randrange(1,5)
            tabs=[]
            for _ in range(ntab):
                x={}
                for j in range(rr.randrange(3,13)):
                    if z%5!=0:
                        k=rr.randrange(210)
                    else:
                        k=b**rr.randrange(25,52)+rr.randrange(5)*b**rr.randrange(1,20)+rr.randrange(4)
                    x[k]=tuple(rr.randrange(p) for _ in range(rk))
                tabs.append(x)
            g,C=greedy(tabs,p,b,rk)
            h,P,ct=direct(tabs,p,b,rk)
            assert g==h and len(C)+len(P)==rk
            assert all(pair(x,y,p)==0 for x in C for y in P)
            cases+=1
            reads+=ct
            rchanges+=len(g)
    return cases,reads,rchanges

def count_boundary():
    rr=Random(9512)
    panels=full=queries=0
    for m in range(1,9):
        for _ in range(12):
            weights=[rr.randrange(1,13) for _ in range(m)]
            explicit={}
            for ch in product((0,1),repeat=m):
                n=sum(a*b for a,b in zip(weights,ch))
                explicit[n]=explicit.get(n,0)+1
                full+=1
            # Unroll the Mahler chain by dilating the *current* polynomial.
            # Exponents remain as a finite dict, not an allocated Taylor prefix.
            P={0:1}
            for i in range(m-1,-1,-1):
                expo=2**(m-i)*weights[i]
                nxt={}
                for j,n in P.items():
                    for u in (2*j,2*j+expo):
                        nxt[u]=nxt.get(u,0)+n
                P=nxt
            for target in range(sum(weights)+2):
                n=target*2**m
                expected=explicit.get(target,0)
                for p in (2,3,5,7,11):
                    accepted=[c for c in range(p) if (P.get(n,0)-c)%p==0]
                    assert accepted==[expected%p]
                queries+=1
            panels+=1
    return panels,full,queries

if __name__=="__main__":
    print("Masked trie panels / actual accepted readings / exact greedy rank jumps:",*mask_rank_panels())
    print("Counting-boundary panels / explicit subsets / singleton-mask target sums:",*count_boundary())
