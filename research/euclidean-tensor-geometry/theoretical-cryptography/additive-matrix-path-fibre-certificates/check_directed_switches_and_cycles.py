#!/usr/bin/env python3
"""Exhaustive directed switches and compressed Euler realizations."""
import collections
import itertools as it
import random

E=((0,1),(1,0),(0,0),(1,1),(0,1),(1,2),(2,0),(2,2))

def vertices(s,W):
    yield s
    for e in W:
        u,v=E[e]
        assert s==u
        s=v
        yield s

def counts(W):
    return tuple(W.count(e) for e in range(len(E)))

def walks(s,N):
    cur=[(s,())]
    yield from cur
    for j in range(N):
        cur=[(v,w+(e,)) for t,w in cur for e,(u,v) in enumerate(E) if t==u]
        yield from cur

def switches(s,x,y):
    assert counts(x)==counts(y)
    assert list(vertices(s,x))[-1]==list(vertices(s,y))[-1]
    z=x; n=0; two=0
    for i,b in enumerate(y):
        if z[i]==b:
            continue
        j=z.index(b,i)
        verts=list(vertices(s,z))
        meet=[(k,kp) for k in range(i+1,j+1) for kp in range(j+1,len(verts))
              if verts[k]==verts[kp]]
        assert meet
        k,kp=meet[0]
        # x->y pieces are z[i:k] and z[j:kp]; middle piece is y->x.
        assert verts[i]==verts[j] and verts[k]==verts[kp]
        z=z[:i]+z[j:kp]+z[k:j]+z[i:k]+z[kp:]
        assert z[:i+1]==y[:i+1] and counts(z)==counts(x)
        assert list(vertices(s,z))[-1]==list(vertices(s,x))[-1]
        n+=1; two+=verts[i]!=verts[k]
    assert z==y
    return n,two

def pivot_switches():
    pools=collections.defaultdict(list)
    for s in range(3):
        for t,W in walks(s,7):
            pools[s,t,counts(W)].append(W)
    pairs=steps=double=parallel=0
    for (s,t,C),grp in pools.items():
        for x,y in it.combinations(grp,2):
            k,l=switches(s,x,y); pairs+=1; steps+=k; double+=l
            parallel+=bool(C[0] and C[4])
    assert double and parallel
    print("Multiplicity fibres / path pairs / switches / interlaced switches / parallel cases:",
          len(pools),pairs,steps,double,parallel)

def initial(s,t,C):
    if s==t:
        return ()
    queue=[(s,())]; seen={s}
    for u,W in queue:
        for e,(x,y) in enumerate(E):
            if C[e] and u==x and y not in seen:
                if y==t:
                    return W+(e,)
                seen.add(y); queue.append((y,W+(e,)))
    assert False

def split_cycles(C):
    C=list(C); R=[]
    while any(C):
        first=next(e for e,r in enumerate(C) if r)
        s=E[first][0]; h={s:0}; W=[]; u=s
        while True:
            e=next(i for i,((a,b),r) in enumerate(zip(E,C)) if a==u and r)
            W.append(e); u=E[e][1]
            if u in h:
                W=tuple(W[h[u]:])
                break
            h[u]=len(W)
        j=min(C[e] for e in W)
        assert len(set(list(vertices(u,W))[:-1]))==len(W)
        for e in W:
            C[e]-=j
        R.append((u,W,j))
    assert len(R)<=len(E)
    return R

def run_counts(s,B):
    z=[0]*len(E); marks=[s]
    for W,a in B:
        after=list(vertices(s,W))[-1]
        assert a==1 or after==s
        for e in W:
            z[e]+=a
        s=after; marks.append(s)
    return s,tuple(z),marks

def pos_compress(s,t,C):
    path=initial(s,t,C)
    B=[((e,),1) for e in path]
    U=[a-b for a,b in zip(C,counts(path))]
    cycles=split_cycles(U)
    while cycles:
        end,aux,marks=run_counts(s,B)
        assert end==t
        i=next(i for i,(u,W,r) in enumerate(cycles)
               if set(vertices(u,W))&set(marks))
        u,W,r=cycles.pop(i)
        S=list(vertices(u,W))[:-1]
        j=next(j for j,x in enumerate(S) if x in marks)
        W=W[j:]+W[:j]
        k=marks.index(S[j])
        B[k:k]=[((e,),1) for e in W]+([(W,r-1)] if r>1 else [])
    end,V,marks=run_counts(s,B)
    assert end==t and V==C
    assert set(x for e,r in zip(E,C) if r for x in e).issubset(marks)
    return B

def inflate():
    rng=random.Random(3112); panels=blocks=cycles=big=0
    for _ in range(130):
        s=rng.randrange(3); t=s; W=[]
        for k in range(rng.randrange(27)):
            e=rng.choice([i for i,(u,v) in enumerate(E) if u==t])
            W.append(e);t=E[e][1]
        C=counts(W)
        # Preserve the exact positive support while dramatically raising selected counts.
        path=initial(s,t,C)
        U=tuple(a-b for a,b in zip(C,counts(path)))
        H=split_cycles(U)
        V=list(C)
        for u,Z,a in H:
            f=(1<<rng.randrange(65,135))*a
            for e in Z:
                V[e]+=f
        V=tuple(V)
        B=pos_compress(s,t,V)
        end,aux,marks=run_counts(s,B)
        Q=list(B); F=list(V)
        for u,Z,a in H:
            j=marks.index(u)
            b=1<<rng.randrange(90,130)
            Q[j:j]=[(Z,b*a)]
            for e in Z:
                F[e]+=b*a
            end,aux,marks=run_counts(s,Q)
            assert end==t and aux==tuple(F)
            cycles+=1
        panels+=1;blocks+=len(Q);big+=sum(F).bit_length()>64
    print("Compressed Euler panels / listed blocks / inserted circulation cycles / huge paths:",
          panels,blocks,cycles,big)

if __name__=="__main__":
    pivot_switches()
    inflate()
