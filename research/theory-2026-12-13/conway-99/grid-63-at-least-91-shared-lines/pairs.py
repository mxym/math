"""Integer verification of the two path families A and B."""
from itertools import combinations, combinations_with_replacement as mult, permutations, product
from collections import Counter
from functools import lru_cache
from pathlib import Path
import json
if not __debug__:
    raise RuntimeError('run with assertions enabled')
V=range(7)
J=range(3)
K=tuple(combinations(V,2))
D=(1,2,3,4,6)
high=(3,4,6)
matrix=(2,3,4)
universe=[]
cols={d:set() for d in matrix}
rows={d:set() for d in matrix}
def add(t,entries):
    universe.append((t,{k:v for k,v in entries.items() if v}))
def corner(d,e,m):
    return ('edge',min(d,e),max(d,e),int(m))
def letter(d,e,m):
    if e==1:return 1
    if not m:return 2 if e==2 else 5
    return 6 if e>=3 else 3
def write(zone,d,w):
    s=tuple(sorted(w))
    (cols if zone=='column' else rows)[d].add(s)
    return (zone,d,s)
patterns=(((0,1),(0,2),(0,3),(1,4),(1,6),(2,5)),
          ((0,1),(0,2),(0,3),(1,2),(1,3),(4,5)))
forbidden={frozenset(tuple(sorted((p[i],p[j])))for i,j in P)
           for p in permutations(range(7)) for P in patterns}
def points():
    for g in range(11):
        for E in combinations(K,g):
            d=[0]*7
            for i,j in E:d[i]+=1;d[j]+=1
            if d!=sorted(d,reverse=True) or 5 in d or (d[0]==6 and g>7):continue
            adj=[0]*7
            for i,j in E:adj[i]|=1<<j;adj[j]|=1<<i
            if any(d[i]==4 and adj[i]==adj[j] for i,j in K):continue
            if d==[4,3,3,3,3,3,1] and any(all(adj[i]>>j&1 for i in X for j in Y)
                             for X in combinations(V,3) for Y in combinations(set(V)-set(X),3)):continue
            tri=[(1<<a)|(1<<b)|(1<<c) for a,b,c in combinations(V,3)
                 if (adj[a]>>b)&(adj[a]>>c)&(adj[b]>>c)&1]
            if any((p&q).bit_count()<=1 for p,q in combinations(tri,2)):continue
            if any(all((adj[i]>>j)&1 for i,j in combinations(X,2)) for X in combinations(V,4)):continue
            c=Counter({'points':1})
            F=frozenset(E)
            # KF denotes the single zero-bound row for T and the diamond plus edge.
            c['KF']=int(len(E)>=6 and any(B<=F for B in forbidden))
            f=sum(t in high for t in d)
            for i,t in enumerate(d):
                if t>1:
                    c['kind',t]-=1
                if t in matrix:
                    c[write('column',t,[letter(t,d[j],adj[i]&adj[j])
                                       for j in V if adj[i]>>j&1])]+=1
            for i,j in E:c[corner(d[i],d[j],bool(adj[i]&adj[j]))]+=1
            c['all']=2*g*f-6*len(tri)
            add(('p',tuple(d),tuple(E)),c)
def marks(u,v):
    yield ()
    p=u.count(1)+v.count(1)
    for flip in (False,True):
        x,y=(v,u) if flip else (u,v)
        for i in J:
            if x[i]==1:continue
            for k in (1,2):
                for S in combinations([j for j in J if y[j]>1],k):
                    if p==2 and (k!=2 or any(y[j]!=2 for j in S)):continue
                    yield tuple((j,i) if flip else (i,j) for j in S)
def grids():
    for u,v in mult(list(mult(D,3)),2):
        p,q=sorted((u.count(1),v.count(1)))
        if not p and q<3:continue
        for m in marks(u,v):
            if any(6 in (u[i],v[j]) and (min(u[i],v[j])>2 or ((i,j)in m)!=(min(u[i],v[j])==2))
                   for i in J for j in J):continue
            c=Counter({'grids':-1})
            for i,j in product(J,repeat=2):c[corner(u[i],v[j],(i,j) in m)]-=1
            for flip in (False,True):
                x,y=(v,u) if flip else (u,v)
                for i,t in enumerate(x):
                    if t in matrix:
                        c[write('row',t,[letter(t,y[j],((j,i) if flip else (i,j)) in m)
                                         for j in J])]+=1
                k=sum(t in high for t in y)
                for i,t in enumerate(x):
                    b=sum(e-1 for j,e in enumerate(y) if ((j,i) if flip else (i,j)) not in m)
                    s=sum(e>=3 for j,e in enumerate(y) if ((j,i) if flip else (i,j)) not in m)
                    if t>1:c['hit',x,k,t,b,s]+=1;seenE.add((x,k,t,b,s))
            add(('g',u,v,m),c)
@lru_cache(None)
def perms(x):return sorted(set(permutations(x)))
def lines():
    for d in matrix:
        for p,q,r in mult(sorted(cols[d]),3):
            seen=set()
            for a,b in product(perms(q),perms(r)):
                R=tuple(sorted(tuple(sorted(j))for j in zip(p,a,b)))
                if R in seen or not set(R)<=rows[d]:continue
                seen.add(R)
                c=Counter()
                for w in (p,q,r):c['column',d,w]-=1
                for w in R:c['row',d,w]-=1
                c['patt',d,tuple(sorted(sum(v in (5,6)for v in row)for row in R))]+=1
                add('matrix',c)
    def key(E,k,d):
        return (sum(t in high for t in E)-int(d in high),k)
    cache={}
    for d in (2,3,4,6):
        units=sorted({(*key(E,k,d),s) for E,k,t,b,s in seenE if d==t})
        for W in mult(units,d):
            A=sum(m+k for m,k,s in W)
            U=sum(2*m for m,k,s in W)
            c=Counter({('kind',d):3,'nh':int(d>=3),'all':-4*d*int(d>=3)})
            if d!=6:c['patt',d,tuple(sorted(k for m,k,s in W))]-=1
            for M in W:
                c['service',d,M,A,U]+=1
                cache.setdefault((d,M),set()).add((A,U))
            add(('line',d,W),c)
    for E,k,d,b,s in sorted(seenE):
        M=(*key(E,k,d),s);m,_,_=M
        for A,U in sorted(cache[d,M]):
            c=Counter({('hit',E,k,d,b,s):-1,('service',d,M,A,U):-1})
            r=sum(e-1 for e in E)-d+1
            c['all']=2*r*(int(d>=3)+A-m-k)+b*(U-2*m)
            add(('slot',E,k,d,A),c)
seenE=set()
points();grids();lines()
print('counts',len(universe),flush=True)
def model(goal):
    upper={'grids':-goal,'all':0}
    upper['KF']=0
    out=[]
    for kind,c0 in universe:
        c=Counter(c0)
        c['all']-=2*goal*c.pop('nh',0)
        out.append({k:v for k,v in c.items() if v})
    keys=sorted({k for c in out for k in c}|set(upper),key=repr)
    index={k:i for i,k in enumerate(keys)}
    return ([upper.get(k,99 if k=='points' else 0)for k in keys],
            [k in upper for k in keys],
            [{index[k]:v for k,v in c.items()} for c in out])
cases=(66,65)
def verify(cert):
    assert len(cert)==len(cases)
    for key,x in zip(cases,cert):
        b,signs,A=model(key)
        assert len(x)==len(b) and all(type(t)is int for t in x)
        assert all(not s or u>=0 for s,u in zip(signs,x))
        rhs=sum(t*u for t,u in zip(b,x))
        low=min(sum(x[i]*v for i,v in c.items())for c in A)
        assert low>=0 and rhs<0
        print(key,len(b),low,rhs)
if __name__=='__main__':
    verify(json.loads(Path('pairs-certificate.json').read_text()))
