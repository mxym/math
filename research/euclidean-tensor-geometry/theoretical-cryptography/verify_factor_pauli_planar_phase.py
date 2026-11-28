#!/usr/bin/env python3
"""Finite checks for the planar phase-locality equivalence (no dependencies)."""
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

def mask_v(E,S):
    r=0
    for i,(a,b) in enumerate(E):
        if S>>i&1:r|=(1<<a)|(1<<b)
    return r

def span(rows):
    B={}
    for x in rows:
        while x:
            k=x.bit_length()
            if k not in B:
                B[k]=x; break
            x^=B[k]
    return B

def in_span(B,x):
    while x:
        k=x.bit_length()
        if k not in B:return False
        x^=B[k]
    return True

def incidence(E):
    return [(1<<a)|(1<<b) for a,b in E]

def cycles(E):
    P={};B=[]
    for i,x in enumerate(incidence(E)):
        s=1<<i
        while x:
            t=x.bit_length()
            if t not in P:P[t]=x,s;break
            y,r=P[t];x^=y;s^=r
        if not x:B.append(s)
    return B

def wedge(B,a,b):
    Ia=tuple(x>>a&1 for x in B);Ib=tuple(x>>b&1 for x in B)
    return sum((Ia[u]*Ib[v]^Ia[v]*Ib[u])<<i
               for i,(u,v) in enumerate(combinations(range(len(B)),2)))

def local_span(E,B):
    X=incidence(E)
    return span(wedge(B,a,b) for a,b in combinations(range(len(E)),2) if X[a]&X[b])

def beta_pairs(d,h):
    return tuple((u,v) for j,(u,v) in enumerate(combinations(range(d),2)) if h>>j&1)

def beta_eval(P,S,T):
    return sum(((S>>u&1)*(T>>v&1))^((S>>v&1)*(T>>u&1)) for u,v in P)%2

def all_cycles(B):
    A=[(0,0)]
    for i,b in enumerate(B):A += [(x^b,y|(1<<i)) for x,y in A]
    return A

def disjoint_test(E,B,h):
    P=beta_pairs(len(B),h)
    A=[(mask_v(E,x),y) for x,y in all_cycles(B)]
    return not any(beta_eval(P,s,t) for (a,s),(b,t) in combinations(A,2) if not a&b)

def face_masks(E,F):
    index={tuple(sorted(e)):i for i,e in enumerate(E)}
    B=[]
    for ff in F:
        x=0
        for u,v in zip(ff,ff[1:]+ff[:1]): x^=1<<index[tuple(sorted((u,v)))]
        B.append(x)
    assert len(span(B[1:]))==len(F)-1
    assert len(cycles(E))==len(F)-1
    return B[1:]

def face_test(E,F,B,h):
    P=beta_pairs(len(B),h)
    vset=[set(f) for f in F]
    for u,v in P:
        if vset[u+1].isdisjoint(vset[v+1]):
            assert not (mask_v(E,B[u])&mask_v(E,B[v]))
            return False,'pair'
    for i in range(len(B)):
        if not vset[0].isdisjoint(vset[i+1]):continue
        star=sum(1<<j for j in range(len(B)) if not vset[j+1].isdisjoint(vset[i+1]))
        if beta_eval(P,1<<i,star):
            vv=0
            for j,b in enumerate(B):
                if star>>j&1: vv^=b
            assert not (mask_v(E,B[i])&mask_v(E,vv))
            return False,'star'
    return True,None

def triangulated(n,rng):
    F=[(0,1,2),(0,2,1)]
    for x in range(3,n):
        i=rng.randrange(len(F));a,b,c=F.pop(i)
        F += [(a,b,x),(b,c,x),(c,a,x)]
    return F

def edges_for(F):
    return sorted({tuple(sorted((a,b))) for ff in F for a,b in zip(ff,ff[1:]+ff[:1])})

def deleting(F,rng):
    E=edges_for(F); n=max(max(e) for e in E)+1
    rot=[{} for _ in range(n)]
    for ff in F:
        for i,a in enumerate(ff):
            b=ff[(i+1)%len(ff)];c=ff[(i+2)%len(ff)]
            assert a not in rot[b]
            rot[b][a]=c
    assert all(u in rot[v] and v in rot[u] for u,v in E)
    def conn(A):
        V={0}
        for _ in range(n):
            for a,b in A:
                if a in V or b in V:V.update([a,b])
        return len(V)==n
    for e in list(E):
        ff=[z for z in E if z!=e]
        if rng.randrange(3)==0 and conn(ff):E=ff
    D={d for a,b in E for d in [(a,b),(b,a)]}
    used=set();faces=[]
    for a,b in sorted(D):
        if (a,b) in used:continue
        u,v=a,b;out=[]
        while (u,v) not in used:
            used.add((u,v));out.append(u)
            w=rot[v][u]
            while (v,w) not in D:w=rot[v][w]
            u,v=v,w
        assert (u,v)==(a,b)
        faces.append(tuple(out))
    return E,faces

def grid(r,c):
    def v(i,j):return i*(c+1)+j
    B=[v(0,j) for j in range(c+1)]+[v(i,c) for i in range(1,r+1)]
    B += [v(r,j) for j in range(c-1,-1,-1)]+[v(i,0) for i in range(r-1,0,-1)]
    F=[tuple(reversed(B))]
    for i in range(r):
        for j in range(c):F.append((v(i,j),v(i,j+1),v(i+1,j+1),v(i+1,j)))
    return edges_for(F),F

def nonplanar(length):
    old=[(a,3+b) for a in range(3) for b in range(3)]
    E=[];P=[];N=6
    for ij,(u,v) in enumerate(old):
        path=[u]+list(range(N,N+length-1))+[v];N+=length-1
        E.extend(zip(path,path[1:]));P.extend([ij]*length)
    X=incidence(E);Y=incidence(old)
    B=cycles(E);span_local=local_span(E,B)
    assert len(B)==4 and len(span_local)==5
    for j,p in enumerate(P):
        assert not any(X[i]&X[j] for i,q in enumerate(P) if not (Y[p]&Y[q]))
        degree=0
        for i,q in enumerate(P):
            if not (Y[p]&Y[q]):degree^=X[i]
        assert degree==0
    # Pick two disjoint-parent edges and order them last. Actual Pauli
    # labels give only the nonzero crossing entry in the ordered J.
    a,b=0,next(i for i,p in enumerate(P) if not Y[P[0]]&Y[p])
    E2=[e for i,e in enumerate(E) if i not in (a,b)]+[E[a],E[b]]
    X2=incidence(E2);Z=[0]*(len(E2)-2)+[1<<E[b][0],0]
    J=[(i,j) for i,j in combinations(range(len(E2)),2) if (Z[i]&X2[j]).bit_count()%2]
    assert J==[(len(E2)-2,len(E2)-1)] and (Z[-2]&X2[-1]).bit_count()==1
    h=wedge(B,a,b)
    assert not in_span(span_local,h) and disjoint_test(E,B,h)
    return len(E)

def main():
    rng=Random(7218);tests=0;pairs=0;stars=0;good=0;bridges=0
    for j in range(80):
        T=triangulated(3+j%5,rng);E,F=deleting(T,rng);B=face_masks(E,F)
        d=len(B);M=d*(d-1)//2;S=local_span(E,B)
        if any(sum((tuple(sorted(e))==tuple(sorted((u,v)))) for ff in F for u,v in
                   zip(ff,ff[1:]+ff[:1]))!=2 for e in E):
            raise AssertionError('directed incidence')
        bridges+=any(not any(b>>i&1 for b in B) for i in range(len(E)))
        for mode in range(12):
            if mode%2==1:
                h=0
                for q in S.values():
                    if rng.randrange(2):h^=q
            else:h=rng.randrange(1<<M)
            fine,why=face_test(E,F,B,h)
            assert fine==disjoint_test(E,B,h)==in_span(S,h)
            tests+=1;good+=fine;pairs+=why=='pair';stars+=why=='star'
    E,F=grid(4,4);B=face_masks(E,F);S=local_span(E,B)
    # Force a pure star obstruction: only one adjacent pair of bounded
    # faces has nonzero beta, with one face not touching the outside.
    i=5
    assert set(F[i+1]).isdisjoint(F[0])
    j=next(k for k in range(len(B)) if k!=i and not set(F[i+1]).isdisjoint(F[k+1]))
    h=1<<list(combinations(range(len(B)),2)).index(tuple(sorted((i,j))))
    assert face_test(E,F,B,h)==(False,'star') and not in_span(S,h)
    print("PASS",{"forms":tests,"locally_representable":good,"failed_face_pairs":pairs,
          "failed_stars":stars+1,"bridge_embeddings":bridges,
          "nonplanar_edges":[nonplanar(k) for k in (1,2,5,17)]})

if __name__=="__main__":
    main()
