"""Exact finite signed-trace fixtures for the active-block and decision lemmas."""
from collections import Counter
from functools import lru_cache
from itertools import product
from heapq import heappop, heappush
from random import Random


def inv(w):
    return tuple(-x for x in reversed(w))


def power(w, n):
    return (w if n >= 0 else inv(w)) * abs(n)


def make_ops(edges):
    def ind(a,b):
        return abs(a)!=abs(b) and tuple(sorted((abs(a),abs(b)))) in edges

    def trace(w):
        n=len(w)
        deps=[[] for _ in w]
        incoming=[0]*n
        for j in range(n):
            for i in range(j):
                if not ind(w[i],w[j]):
                    deps[i].append(j)
                    incoming[j]+=1
        q=[]
        for i in range(n):
            if not incoming[i]:
                heappush(q,(w[i],i))
        out=[]
        while q:
            a,i=heappop(q)
            out.append(a)
            for j in deps[i]:
                incoming[j]-=1
                if incoming[j]==0:
                    heappush(q,(w[j],j))
        return tuple(out)

    @lru_cache(None)
    def normal(w):
        w=list(w)
        while True:
            found=None
            for i,a in enumerate(w):
                for j in range(i+1,len(w)):
                    b=w[j]
                    if a+b==0:
                        found=(i,j)
                        break
                    if not ind(a,b):
                        break
                if found:
                    break
            if not found:
                return trace(w)
            i,j=found
            del w[j]
            del w[i]

    @lru_cache(None)
    def core(w):
        w=list(normal(w))
        while True:
            found=None
            for i,a in enumerate(w):
                if not all(ind(a,t) for t in w[:i]):
                    continue
                for j in range(i+1,len(w)):
                    if w[j]==-a and all(ind(a,t) for t in w[j+1:]):
                        found=(i,j)
                        break
                if found:
                    break
            if not found:
                return trace(w)
            i,j=found
            del w[j]
            del w[i]

    def components(used, signed=False):
        seen=set()
        zero=sorted(used)
        out=[]
        for a in zero:
            if a in seen:
                continue
            todo=[a]
            seen.add(a)
            result=[]
            while todo:
                v=todo.pop()
                result.append(v)
                for b in zero:
                    if b not in seen and not ind(b,v):
                        seen.add(b)
                        todo.append(b)
            out.append(tuple(sorted(result)))
        return tuple(out)
    return ind,trace,normal,core,components


def finite_group_panels():
    rng=Random(879123)
    stages=coordinates=core_tests=0
    for num in range(40):
        axes0=((1,2,-1,-2),(3,4,5), (6,))[:2+(num%2)]
        blocks0=[tuple(sorted(set(map(abs,a)))) for a in axes0]
        ed={(3,5)}
        ed|={tuple(sorted((a,b))) for i,S in enumerate(blocks0) for T in blocks0[i+1:]
             for a in S for b in T}
        ind,trace,normal,core,comp=make_ops(ed)
        k=len(axes0)
        alpha=[(7,1,7,3) if num%2 else (7,1,7,-2,7),
               (8,2,-8,4)]
        exps=[tuple(rng.randrange(-3,4) if rng.randrange(5)>0 else 0
                    for _ in range(k)) for j in range(7)]
        for a in alpha:
            words=[]
            for e in exps:
                u=tuple(t for root,n in zip(axes0,e) for t in power(root,n))
                w=normal(a + u + inv(a))
                for j,T in enumerate(blocks0):
                    assert sum(abs(b) in T for b in core(w))==len(axes0[j])*abs(e[j])
                    core_tests+=1
                words.append(w)
            g=()
            chosen=[0]*k
            ever=[False]*k
            for e,w in zip(exps,words):
                best=-1
                for z in range(1,10):
                    candidate=normal(g+power(w,z))
                    score=len(comp(set(map(abs,core(candidate)))))
                    if score>best:
                        best,j,out=score,z-1,candidate
                    if best==k:
                        break
                g=out
                chosen=[x+(j+1)*y for x,y in zip(chosen,e)]
                ever=[x or y!=0 for x,y in zip(ever,e)]
                assert tuple(bool(a) for a in chosen)==tuple(ever)
                assert set(comp(set(map(abs,core(g)))))=={
                    T for T,b in zip(blocks0,ever) if b}
                stages+=1
            for e,w in zip(exps,words):
                for j,T in enumerate(blocks0):
                    if not ever[j]:
                        continue
                    ell=lambda u:sum(abs(b) in T for b in core(u))
                    L=ell(w) if ell(g+w)==ell(g)+ell(w) else -ell(w)
                    assert L==len(axes0[j])*e[j]*(1 if chosen[j]>0 else -1)
                    coordinates+=1
    return stages,coordinates,core_tests


def finite_connected_factors():
    rng=Random(217931)
    cases=hits=0
    for E in (set(),{(1,3)},{(1,2),(1,3)}):
        ind,trace,normal,core,comp=make_ops(E)

        def via_color(U,W):
            alpha=sorted(set(U))
            C=Counter(U)
            if set(W)!=set(U) or len(comp(alpha,True))!=1:
                raise ValueError("this check uses equal connected alphabets")
            root=alpha[0]
            for anchor in range(W.count(root)):
                offsets={root:anchor}
                while len(offsets)<len(alpha):
                    a,b=next((a,b) for a,b in product(offsets,alpha)
                             if b not in offsets and not ind(a,b))
                    v=[c for c in W if c in (a,b)]
                    u=[c for c in U if c in (a,b)]
                    pos=[i for i,c in enumerate(v) if c==a][offsets[a]]
                    left=pos-u.index(a)
                    if left<0 or v[left:left+len(u)]!=u:
                        break
                    offsets[b]=v[:left].count(b)
                else:
                    if any(offsets[a]+C[a]>W.count(a) for a in alpha):
                        continue
                    used=Counter()
                    cols=[]
                    for a in W:
                        cols.append(0 if used[a]<offsets[a] else
                                    1 if used[a]<offsets[a]+C[a] else 2)
                        used[a]+=1
                    if any(cols[i]>cols[j] and not ind(W[i],W[j])
                           for j in range(len(W)) for i in range(j)):
                        continue
                    if trace(tuple(a for a,t in zip(W,cols) if t==1))==trace(U):
                        return True
            return False

        def via_swap_oracle(U,W):
            seen={W}
            stack=[W]
            while stack:
                s=stack.pop()
                if any(trace(s[j:j+len(U)])==trace(U) for j in range(len(s)-len(U)+1)):
                    return True
                for j in range(len(s)-1):
                    if ind(s[j],s[j+1]):
                        t=s[:j]+(s[j+1],s[j])+s[j+2:]
                        if t not in seen:
                            seen.add(t)
                            stack.append(t)
            return False

        for _ in range(220):
            W=tuple(rng.choice((-3,-2,-1,1,2,3))
                    for j in range(rng.randrange(3,9)))
            U=tuple(rng.sample(W,rng.randrange(2,len(W)+1)))
            if set(U)!=set(W) or len(comp(set(U),True))!=1:
                continue
            assert via_color(U,W)==via_swap_oracle(U,W),(E,U,W)
            hits+=via_color(U,W)
            cases+=1
    return cases,hits


if __name__=="__main__":
    print("Synthetic ambient-conjugate aggregate stages / signed lengths / counts:",
          *finite_group_panels())
    print("Connected trace factor fixtures / trace-factor successes:",
          *finite_connected_factors())
