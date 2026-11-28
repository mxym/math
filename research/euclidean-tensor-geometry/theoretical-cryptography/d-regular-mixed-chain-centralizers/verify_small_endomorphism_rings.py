"""Exhaust commuting R-submodules directly over small Z/p^E modules."""
from collections import deque
from itertools import product


def profile_formula(lengths):
    E = max(lengths)
    s = lengths.count(E)
    h = E//2
    tail = sorted(x for x in lengths if x<E)
    by = {x:tail.count(x) for x in set(tail)}
    U = sum((x//2)*m*m+(x%2)*(m*m//4) for x,m in by.items())
    U += sum(x*by[x]*by[y] for x in by for y in by if x<y)
    return (sum(lengths)+h*(s-1)**2+(E%2)*((s-2)**2//4)
            +(s-1)*sum(tail)+U)


def check(p, lengths):
    e = tuple(sorted(lengths,reverse=True))
    n = len(e)
    mods = [p**e[i] for i,j in product(range(n),repeat=2)]
    vals = [[v for v in range(0,p**e[i],p**max(0,e[i]-e[j]))]
            for i,j in product(range(n),repeat=2)]
    # Quotient out the complete scalar ring by making the first diagonal
    # coordinate zero, possible since its cyclic summand is longest.
    vals[0]=[0]
    V=list(product(*vals))
    index={x:i for i,x in enumerate(V)}

    def add(x,y):
        return tuple((a+b)%m for a,b,m in zip(x,y,mods))
    def commute(x,y):
        return all(sum(x[i*n+k]*y[k*n+j]-y[i*n+k]*x[k*n+j] for k in range(n))
                   % mods[i*n+j]==0 for i,j in product(range(n),repeat=2))
    CC=[set() for _ in V]
    for i,x in enumerate(V):
        for j in range(i+1):
            if commute(x,V[j]):
                CC[i].add(j)
                CC[j].add(i)

    # Additive subgroups of this scalar quotient are exactly R-submodules
    # for R=Z/p^E. Every subgroup of the centralizer can be built by adding
    # one generator at a time; no split normal form is used in the search.
    cyc=[]
    zero=V[0]
    for x in V:
        y=zero
        subgroup=[]
        while True:
            subgroup.append(y)
            y=add(y,x)
            if y==zero:
                break
        cyc.append(subgroup)

    base=frozenset((0,))
    queue=deque([base])
    seen={base:set(range(len(V)))}
    while queue:
        A=queue.popleft()
        for x in seen[A]-A:
            B=frozenset(index[add(V[y],z)] for y in A for z in cyc[x])
            if B not in seen:
                queue.append(B)
                seen[B]=seen[A]&CC[x]

    top=max(map(len,seen))
    D=profile_formula(lengths)
    assert top*p**e[0]==p**D,(p,lengths,top,D)
    return (len(V),len(seen),sum(len(A)==top for A in seen),D)


if __name__=="__main__":
    for p,e in [(2,(1,)),(3,(3,)),(2,(1,1)),(3,(1,2)),(2,(1,3)),
                (2,(2,3)),(2,(3,4)),(2,(1,1,2)),(2,(1,1,3)),
                (2,(1,2,2)), (3,(2,2))]:
        print(p,e,check(p,e))
