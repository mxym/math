"""Exact six/eight...'337 fields' colouring for fixed delta and a 020-clique."""
from collections import Counter
from itertools import permutations,combinations_with_replacement,product
from functools import lru_cache
def mother(m,up,um,j):
    assert m>=3 and max(up,um)<=1 and 0<=j<=4
    n=2*m; C=Counter()
    def add(number,row,loc):
        if number<0:raise ValueError('impossible size')
        if number:C[(loc,tuple(row))]+=number
    # loc: 0 common positive, 1 its neighbor, 2 far
    add(1,[1]*n,0)
    I=[0]*m;N=[-1]*m
    add(j,I+N,1);add(j,N+I,1)
    for i in range(m):
        nei=N[:];nei[i]=0;add(4-j,nei+nei,1)
    add(14-2*j-m*(4-j),N+N,1)
    k=up+um
    if up:add(1,[1]*m+N,2)
    if um:add(1,N+[1]*m,2)
    for side in range(2):
        sig=(up,um)[side];opp=(um,up)[side]
        small=[I,N] if not side else [N,I]
        # increasing/decreasing singleton, respectively; sole opposite nonnegative at v_i
        add(22-3*sig-opp-j-m*(1-sig),sum(small,[]),2)
        if not sig:
            for i in range(m):
                s=I[:];t=N[:];s[i]=1;t[i]=0
                add(1,s+t if not side else t+s,2)
    for i in range(m):
        a=I[:];a[i]=-1;add(4+j+k,a+a,2)
    add(99-sum(C.values()),I+I,2)
    V=sorted(C);nn=[C[v] for v in V];L=[x[0] for x in V];F=[x[1] for x in V]
    assert sum(nn)==99 and sum(t for i,t in enumerate(nn)if L[i]==1)==14
    for i in range(m*2):
        assert sum(z*f[i] for z,f in zip(nn,F))==-33
        assert sum(z*f[i]*f[i] for z,f in zip(nn,F))==37
        for a in range(i):
            expect=10 if a//m==i//m else 22 if a%m==i%m else 32
            assert sum(z*f[i]*f[a] for z,f in zip(nn,F))==37-expect
    group=[]
    for trans in (range(2) if up==um else range(1)):
        for pi in permutations(range(m)):
            p=[pi[i%m]+m*((i//m)^trans) for i in range(2*m)]
            group.append(tuple(V.index((loc,tuple(f[i] for i in p))) for loc,f in V))
    return V,nn,group
def systems(m,up,um,j,no026=True):
    V,nn,grp=mother(m,up,um,j);c=len(V);L=[s[0]for s in V];F=[s[1]for s in V]
    # Any non-root named positive is nonadjacent to p; its two-neighbor sign condition for a 337 in no026.
    def ok(i,j,e):
        if (i==j and nn[i]==1):return False
        if L[j]==0:i,j=j,i
        if L[i]==0:return e==(L[j]==1)
        if not e:return True
        if L[i]==1 and L[j]==1 and no026 and any(x==y==0 for x,y in zip(F[i],F[j])):return False
        if no026 and (L[i]==1 or L[j]==1):
            if L[i]!=1:i,j=j,i
            if any(x==0 and y==1 for x,y in zip(F[i],F[j])):return False
        return True
    nm=0;pc={};tc={};pk=[];tk=[]
    for i in range(c):
      for b in range(i,c):
        for e in (0,1):
          if (i,b,e)in pc or not ok(i,b,e):continue
          for s in grp:
            u,v=s[i],s[b];pc[u,v,e]=pc[v,u,e]=nm
          pk.append((i,b,e));nm+=1
    for i,b,k in combinations_with_replacement(range(c),3):
      if min(nn[x]-[i,b,k].count(x) for x in [i,b,k])<0:continue
      for e,f,g in product(range(2), repeat=3):
        it=(i,b,k,e,f,g)
        if it in tc or not (ok(i,b,e) and ok(i,k,f) and ok(b,k,g)):continue
        idx=(i,b,k);mat=((0,e,f),(e,0,g),(f,g,0))
        for s in grp:
          v0=tuple(s[x]for x in idx)
          for a,y,z in permutations(range(3)):
            tc[v0[a],v0[y],v0[z],mat[a][y],mat[a][z],mat[y][z]]=nm
        tk.append(it);nm+=1
    RR={}
    def put(d,v):
        d={k:x for k,x in d.items()if x}
        if d:
            row=(tuple(sorted(d.items())),v)
            if row not in RR:RR[row]=len(RR)
        else:assert v==0
    for i in range(c):
      for b in range(i,c):
        if i==b and nn[i]==1:continue
        put({pc[i,b,e]:1 for e in (0,1)if (i,b,e) in pc},nn[i]*(nn[b]-(i==b)))
    visited=set()
    for i,b,e in sorted(pc):
      if (i,b,e)in visited:continue
      for s in grp:visited.add((s[i],s[b],e))
      w=pc[i,b,e]; vals=[Counter() for _ in range(2+2*m)]
      for k in range(c):
        marg=Counter()
        for f,g in product(range(2),repeat=2):
          x=tc.get((i,b,k,e,f,g))
          if x is None:continue
          marg[x]+=1
          if f:
            vals[0][x]+=1
            if g: vals[1][x]+=1
            for h,y in enumerate(F[k]):vals[2+h][x]+=y
        marg[w]-=nn[k]-(k==i)-(k==b)
        put(marg,0)
      targets=[14-e,2-e]+[-4*z-6-e*y for z,y in zip(F[i],F[b])]
      for d,t in zip(vals,targets):d[w]-=t;put(d,0)
    return nm,list(RR)
