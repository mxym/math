"""Canonical component generation and necessary 11-blank field/moment tests."""
from itertools import combinations
from collections import Counter
from math import comb
def ns(w):
    while w:
        v=w&-w;yield v.bit_length()-1;w^=v
def rooted(g,i,allowed):
    return '('+''.join(sorted(rooted(g,j,allowed^(1<<i)) for j in ns(g[i]&allowed)))+')'
def treecode(g):
    m=(1<<len(g))-1
    return min(rooted(g,i,m) for i in range(len(g)))
def cycle(g):
    m=(1<<len(g))-1
    while True:
        rm=sum(1<<i for i in ns(m) if (g[i]&m).bit_count()<=1)
        if not rm:return m
        m^=rm
def unicyc(g):
    m=cycle(g); q=next(ns(m));left=m^(1<<q);r=[]
    while True:
        r.append(rooted(g,q,((1<<len(g))-1)^m^(1<<q)))
        w=g[q]&left
        if not w:break
        q=next(ns(w));left^=1<<q
    assert len(r)==m.bit_count()
    return min(tuple(s[k:]+s[:k]) for s in [r,r[::-1]] for k in range(len(r)))
def trees():
    t=[[()],[(0,)]]
    for n in range(2,11):
        nxt={}
        for g in t[-1]:
            for i in range(n-1):
                h=list(g)+[1<<i];h[i]|=1<<(n-1);h=tuple(h)
                nxt.setdefault(treecode(h),h)
        t.append(list(nxt.values()))
    assert list(map(len,t[1:]))==[1,1,1,2,3,6,11,23,47,106]
    return t
def admiss(g):
    return all((g[i]&g[j]).bit_count()<=2-((g[i]>>j)&1) for i,j in combinations(range(len(g)),2))
def sizecap(g):
    c=cycle(g).bit_count();return len(g)<=({3:5,4:5,5:6}.get(c,100))
def mincost(s,n,a): # scalar contributions (hit-a)(hit-a+1)
    q,r=divmod(s,n);return (n-r)*(q-a)*(q-a+1)+r*(q+1-a)*(q+2-a)
def syst(g,e):
    n=11;deg=[z.bit_count() for z in g]
    for m in range(1,1<<n):
        k=m.bit_count();v=sum(deg[i] for i in ns(m));h=[(r&m).bit_count() for r in g]
        a=sum(h[i] for i in ns(m))//2
        Q=10-k;N=172+2*k*k-19*k-14*a
        pre=sum((x-3*((m>>i)&1))*(x+1-3*((m>>i)&1)) for i,x in enumerate(h))
        z=pre+mincost(v,7,2)+mincost(6*k,24,2)+mincost(8*k-2*v,36,1)
        if z>N-11*Q:return False
    return True
def graphunion(group):
    a=[]
    for g in group:
        k=len(a);a.extend(z<<k for z in g)
    return tuple(a)
def atlas():
    t=trees();C=[]
    for n in range(1,11):
        for g in t[n]:
            if max(z.bit_count() for z in g)<=4:C.append((n,n-1,g,0))
        if n>9:continue
        uc={}
        for g in t[n]:
            for i,j in combinations(range(n),2):
                if g[i]>>j&1:continue
                h=list(g);h[i]|=1<<j;h[j]|=1<<i;h=tuple(h)
                if max(z.bit_count() for z in h)<=4 and admiss(h):
                    uc.setdefault(unicyc(h),h)
        for g in uc.values():C.append((n,n,g,cycle(g).bit_count()))
    def gen(start,n,e,group):
        if n==0:
            if e==0:yield tuple(group)
            return
        if e<0:return
        for j in range(start,len(C)):
            a,b,g,c=C[j]
            if a>n:break
            if b<=e:yield from gen(j,n-a,e-b,group+[g])
    return gen

def main():
    # The 4 or fewer sites necessary to produce a bicycle are forbidden by lambda.
    for n in range(1,5):
        pairs=list(combinations(range(n),2))
        for w in range(1<<len(pairs)):
            if w.bit_count()<=n:continue
            g=[0]*n
            for j,(a,b) in enumerate(pairs):
                if w>>j&1:g[a]|=1<<b;g[b]|=1<<a
            assert not admiss(g)
    for k in range(5,9):
        N=172+2*k*k-19*k-14*(k+1);q=10-k
        assert N<11*q or (k,N,q)==(8,22,2)
    assert [172+2*k*k-33*k-11*(10-k) for k in (5,6)]==[2,2]
    assert 36+39+2*3*(-7+4)==57 and 99-2*55+57==46
    assert 57+39-2*3*(2*5)==36
    assert 42*2//3==28 and 12*(5//2)==24
    for v in (-1,0,1):
        for h in (0,1):
            H=v-h
            J=-1-H
            assert -1-J+h==v
            if H==-2:assert (v,h)==(-1,1)
            if H==1:assert (v,h)==(1,0)
            # General 446 -> raw236. Genuine except positive misses or double touches.
    for j in (-2,-1,0,1):
        for h in (0,1):
            y=-1-j+h
            assert (abs(y)>1)==((j,h) in ((1,0),(-2,1)))
    gen=atlas()
    for e in (0,1,2):
        count=[0]*3;hist=Counter()
        for grp in gen(0,11,7+e,[]):
            G=graphunion(grp)
            if e==1 and max(x.bit_count() for x in G)>3:continue
            count[0]+=1
            if not all(sizecap(g) for g in grp):continue
            count[1]+=1
            if not syst(G,e):continue
            count[2]+=1;hist[sum(bool(cycle(g)) for g in grp)]+=1
        assert count==([127,90,86],[188,127,118],[621,295,169])[e],count
        assert [hist[k] for k in range(4)]==([57,26,3,0],[65,44,9,0],[85,65,18,1])[e],hist
        print('D edges; pseudoforests / short-cycle caps / all subset minima:',e,count,'by cycle count',sorted(hist.items()),flush=True)
if __name__=='__main__':main()

