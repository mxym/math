from physical import *
def systems(m,up,um,j,aa,no026=True):
    import shadow14types as sh
    V,nn,grp,fs,tg,xx=sh.custom();c=len(V);L=[s[0]for s in V];F=[s[1]for s in V]
    # Any non-root named positive is nonadjacent to p; its two-neighbor sign condition for a 337 in no026.
    def ok(i,j,e):
        if (i==j and nn[i]==1):return False
        if L[j]==0:i,j=j,i
        if L[i]==0:return e==(L[j]==1)
        if not e:return True
        if any(x==y!=0 for x,y in zip(xx[i],xx[j])):return False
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
      w=pc[i,b,e]; vals=[Counter() for _ in range(2+len(fs[0]))]
      for k in range(c):
        marg=Counter()
        for f,g in product(range(2),repeat=2):
          x=tc.get((i,b,k,e,f,g))
          if x is None:continue
          marg[x]+=1
          if f:
            vals[0][x]+=1
            if g: vals[1][x]+=1
            for h,y in enumerate(fs[k]):vals[2+h][x]+=y
        marg[w]-=nn[k]-(k==i)-(k==b)
        put(marg,0)
      targets=[14-e,2-e]+[z-e*y for z,y in zip(tg[i],fs[b])]
      for d,t in zip(vals,targets):d[w]-=t;put(d,0)
    return nm,list(RR)
