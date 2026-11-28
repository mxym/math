#!/usr/bin/env python3
"""Direct nonflat tensor quotients versus incoming cyclic-module weights."""
from itertools import product
from collections import Counter
from random import Random

def rank(cols,p):
    B={}
    for x in cols:
        d={i:v%p for i,v in x.items() if v%p}
        while d:
            i=min(d);a=d[i]
            if i not in B:
                B[i]={j:v*pow(a,-1,p)%p for j,v in d.items()}
                break
            for j,c in B[i].items():
                h=(d.get(j,0)-a*c)%p
                if h:d[j]=h
                elif j in d:del d[j]
    return len(B)

def nil_jordan(vertices,steps,p):
    slots={x:j for j,x in enumerate(vertices)}
    columns=[{j:1} for j in range(len(vertices))]
    sizes=[len(vertices)]
    for power in range(1,len(vertices)+1):
        fresh=[]
        for c in columns:
            counts=Counter()
            for j,n in c.items():
                for y in steps(vertices[j]):
                    if y in slots:counts[slots[y]]+=n
            fresh.append({j:w%p for j,w in counts.items() if w%p})
        columns=fresh
        s=rank(columns,p);sizes.append(s)
        if not s:break
    assert sizes[-1]==0
    sizes.append(0)
    ans=Counter({j:sizes[j-1]-2*sizes[j]+sizes[j+1]
                 for j in range(1,len(sizes)-1)
                 if sizes[j-1]-2*sizes[j]+sizes[j+1]})
    assert sum(k*c for k,c in ans.items())==len(vertices)
    return ans

def side(e,bs,p):
    # Ring with monomial x^a z^b, z^len(bs)=0; x exponent < bs[b].
    assert all(1<=L<=e for L in bs) and list(bs)==sorted(bs,reverse=True)
    vertices=[(i,j) for j,L in enumerate(bs) for i in range(L)]
    x=lambda p:((p[0]+1,p[1]),)
    claimed=Counter(bs)
    assert nil_jordan(vertices,x,p)==claimed
    return claimed

def fixture(e,f,xa,yb,ideal,p):
    u,v=side(e,xa,p),side(f,yb,p)
    bag=[(i,j) for i,j in product(range(e),range(f))
         if all(i<i0 or j<j0 for i0,j0 in ideal)]
    T=[(i,j,u0,v0) for (i,j),u0,v0 in product(bag,range(len(xa)),range(len(yb)))
       if i<xa[u0] and j<yb[v0]]
    def shift(y):
        i,j,*suffix=y
        return [(i+1,j,*suffix),(i,j+1,*suffix)]
    truth=nil_jordan(T,shift,p)
    out=Counter()
    for a,b in product(u,v):
        piece=[(i,j) for i,j in bag if i<a and j<b]
        for k,c in nil_jordan(piece,shift,p).items():out[k]+=c*u[a]*v[b]
    assert truth==out
    return out,len(T)

def fan():
    # Every variable must stay connected after grouping equal child scopes.
    B={"x","y","z"}; kids=[]
    groups=[{"x"},{"y","z"},set(),{"x","y"},{"x","y","z"}]
    for k,U in enumerate(groups):
        for i in range(3+k):kids.append((k,U|{"p"+str(k)+"_"+str(i)}))
    bags=[B];edges=[]
    def build(parent,U,ks):
        if len(ks)==1:
            edges.append((parent,len(bags)));bags.append(ks[0])
        else:
            node=len(bags);bags.append(set(U));edges.append((parent,node))
            h=len(ks)//2;build(node,U,ks[:h]);build(node,U,ks[h:])
    for k,U in enumerate(groups):build(0,U,[a for r,a in kids if r==k])
    for x in set.union(*bags):
        ids={i for i,b in enumerate(bags) if x in b}
        assert sum(i in ids and j in ids for i,j in edges)==len(ids)-1
    assert sum(i==0 for i,j in edges)==len(groups)
    assert {frozenset(bags[i]&bags[j]) for i,j in edges}=={frozenset(U) for U in groups}
    return len(edges)

if __name__=="__main__":
    random=Random(729016);total=0;max_len=0
    for p in (2,3,5):
        for _ in range(16):
            e=random.randrange(2,5);f=random.randrange(2,5)
            a=sorted([random.randrange(1,e+1) for i in range(1+random.randrange(4))],reverse=True)
            b=sorted([random.randrange(1,f+1) for i in range(1+random.randrange(4))],reverse=True)
            ideal=[(1,1)] if random.randrange(2) else [(e-1,f-1)]
            out,n=fixture(e,f,a,b,ideal,p);total+=1;max_len=max(max_len,n)
    # The same quotient is distinctly sensitive to characteristic.
    z=fixture(2,2,(2,),(2,),[],2)[0]; d=fixture(2,2,(2,),(2,),[],3)[0]
    assert z=={2:2} and d=={1:1,3:1}
    print(total+2,"direct nonflat transfers;",max_len,"largest quotient dimension;",
          fan(),"fan separators; characteristic-sensitive blocks PASS")
