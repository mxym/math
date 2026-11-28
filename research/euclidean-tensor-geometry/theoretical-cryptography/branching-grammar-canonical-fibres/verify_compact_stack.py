#!/usr/bin/env python3
from collections import Counter
from itertools import product
from random import Random
from functools import lru_cache

def rest(stack):
    w,b = stack[0]
    return ([(w[1:],1)] if len(w)>1 else []) + ([(w,b-1)] if b>1 else []) + stack[1:]

def stationarity(g, flags):
    types = 1 + max(x for a,u in g for x in (a,)+u)
    table = {}
    for a in range(types):
        for mask in range(1<<types):
            for r,(source,u) in enumerate(g):
                if a!=source or flags[r]==0:
                    continue
                on = [(src,children) for q,(src,children) in enumerate(g)
                      if flags[q] > (q == r)]
                reach = {x for x in range(types) if mask>>x&1}.union(u)
                last = None
                while last != reach:
                    last=reach.copy()
                    for src, children in on:
                        if src in reach:
                            reach.update(children)
                if any(src not in reach for src, children in on):
                    continue
                original_mask=mask
                tail = []
                for b in reversed(u):
                    tail.append((b,mask)); mask |= 1<<b
                table[a, original_mask] = (r,tuple(reversed(tail)))
                break
    complete = {}
    while True:
        size=len(complete)
        for a,(r,w) in table.items():
            if a not in complete and all(x in complete for x in w):
                complete[a] = (r,) + tuple(y for x in w for y in complete[x])
        if size == len(complete):
            break
    links={}
    for a,(r,w) in table.items():
        if a not in complete:
            j=next(i for i,x in enumerate(w) if x not in complete)
            links[a] = ((r,) + tuple(y for x in w[:j] for y in complete[x]), w[j], w[j+1:])
    return table,complete,links

def compact(g, counts):
    counts = list(counts)
    stack = [(((0,0),),1)]
    out = []
    visits = 0
    def emit(w,p):
        if p:
            out.append((w,p))
            for r,a in Counter(w).items():
                counts[r] -= a*p
                assert counts[r]>=0
    def allowed(w):
        return min((max(0,counts[r]-2)//a for r,a in Counter(w).items()), default=0)
    while stack:
        flags = [min(2,v) for v in counts]
        rules,complete,links=stationarity(g,flags)
        while stack and flags==[min(2,v) for v in counts]:
            visits += 1
            w,p = stack[0]
            a = w[0]
            if all(x in complete for x in w):
                emission=tuple(i for x in w for i in complete[x])
                q=min(p,allowed(emission))
                if q:
                    emit(emission,q)
                    stack=([(w,p-q)] if p>q else []) + stack[1:]
                    continue
            if a in complete:
                emission=complete[a]
                if allowed(emission):
                    emit(emission,1); stack=rest(stack); continue
            if a in links:
                orbit=set()
                b=a
                e=()
                t=()
                while b in links and b not in orbit:
                    orbit.add(b); word,b,tail=links[b]; e+=word; t=tail+t
                if b==a:
                    q=allowed(e)
                    if q:
                        emit(e,q)
                        stack=[((a,),1)]+([(t,q)] if t else [])+rest(stack)
                        continue
                word,b,tail=links[a]
                if allowed(word):
                    emit(word,1);stack=[((b,)+tail,1)]+rest(stack);continue
            rule,tail=rules[a]
            emit((rule,),1)
            stack=([(tail,1)] if tail else [])+rest(stack)
    assert not any(counts)
    return out,visits

def eq_powers(p,q):
    p = list(p)
    q = list(q)
    i=j=0
    while p and q:
        u,k=p[0]; v,l=q[0]
        step=min(len(u)*k-i,len(v)*l-j)
        if any(u[(i+h)%len(u)]!=v[(j+h)%len(v)] for h in range(min(step,len(u)*len(v)))):
            return False
        i+=step;j+=step
        if i==len(u)*k:
            i=0;p.pop(0)
        if j==len(v)*l:
            j=0;q.pop(0)
    return not p and not q

def untyped_positions(g,w):
    if not w or g[w[0]][0]!=0: return False
    B=[1]
    for r in w:
        if B[-1]<=0: return False
        B.append(B[-1]+len(g[r][1])-1)
    if B[-1]!=0: return False
    for t,r in enumerate(w,1):
        for k,a in enumerate(g[r][1]):
            i=next((z for z in range(t,len(w)) if B[z]==B[t]-k),None)
            if i is None or g[w[i]][0]!=a:
                return False
    return True

def direct(g,w):
    stack=(0,)
    for r in w:
        a,u=g[r]
        if not stack or stack[0]!=a: return False
        stack=u+stack[1:]
    return not stack

def literal_minimum(g,c):
    @lru_cache(None)
    def trial(s,d):
        if not s:
            return () if not any(d) else None
        if len(s)>sum(d):
            return None
        for r,(a,u) in enumerate(g):
            if a==s[0] and d[r]:
                rem=list(d);rem[r]-=1
                v=trial(u+s[1:],tuple(rem))
                if v is not None:
                    return (r,)+v
        return None
    return trial((0,),c)

def main():
    rng=Random(506655)
    structural=compressed=0
    for test in range(45):
        g=[(0,()),(1,())]+[(rng.randrange(2),tuple(rng.randrange(2)
               for _ in range(rng.randrange(4)))) for _ in range(3)]
        rng.shuffle(g)
        cs=set()
        for n in range(6):
            for w in product(range(len(g)),repeat=n):
                good=direct(g,w)
                assert untyped_positions(g,w)==good
                structural+=1
                if good: cs.add(tuple(w.count(i) for i in range(len(g))))
        for c in cs:
            ref=literal_minimum(g,c)
            out,v=compact(g,c)
            assert eq_powers(out,[(ref,1)])
            compressed+=1
    huge=visits=0
    for bits in range(19,420,4):
        m=(1<<bits)+19
        test = [
            (((0,()),(0,(0,0))), (m+1,m), [((1,0),m),((0,),1)]),
            (((0,(0,0)),(0,())), (m,m+1), [((0,),m),((1,),m+1)]),
            (((0,(1,0,1)),(0,()),(1,())), (m,1,2*m), [((0,2),m),((1,),1),((2,),m)]),
        ]
        for g,c,ref in test:
            out,v=compact(g,c)
            assert eq_powers(out,ref) and v<40
            visits=max(visits,v);huge+=1
    print("typed first-hit comparisons / exact compact small words / unexpanded large cases / max macro visits:",
          structural, compressed, huge, visits)

if __name__ == "__main__":
    main()
