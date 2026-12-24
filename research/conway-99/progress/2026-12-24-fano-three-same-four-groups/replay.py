"""All-ranks physical endpoint check for three Fanos on the same group set."""
from itertools import combinations, permutations, product

def matching(S):
    if not S:
        yield (); return
    u,*V=S
    for i,v in enumerate(V):
        if u//2 != v//2:
            for L in matching(V[:i]+V[i+1:]):
                yield ((u,v),)+L

pairs=list(combinations(range(14),2))
def labelmask(edges):
    return sum(1<<pairs.index(tuple(sorted(e))) for e in edges)
def record(S,b,M):
    T=[2*j+(b>>i&1) for i,j in enumerate(S)]
    return sum(1<<v for v in T),labelmask(combinations(T,2)),labelmask(M)
def conflict(x,y):
    return ((x[0]&y[0]).bit_count()>2 or x[2]&(y[1]|y[2]) or y[2]&x[1])

# All ordered triples of disjoint private matchings lie in one terminal orbit.
B=list(range(8,14)); M=list(matching(B))
raw={t for t in permutations(range(len(M)),3) if len(set(sum((list(M[i]) for i in t),[])))==9}
seed=(0,3,5); orbit=set()
for P in permutations(range(3)):
    for flip in range(8):
        def f(x):
            j=(x-8)//2
            return 8+2*P[j]+((x&1)^(flip>>j&1))
        images=[tuple(sorted(tuple(sorted((f(x),f(y)))) for x,y in m)) for m in M]
        orbit.add(tuple(M.index(images[i]) for i in seed))
assert len(M)==8 and len(raw)==48 and raw==orbit

# Automorphisms on the four selected groups are independent of the ones on B.
seen=set(); reps=[]
for U in combinations(range(16),3):
    if U in seen or any((x^y).bit_count()<2 for x,y in combinations(U,2)):continue
    reps.append(U)
    for P in permutations(range(4)):
        for mode in range(16):
            seen.add(tuple(sorted(sum((((u^mode)>>i)&1)<<P[i] for i in range(4)) for u in U)))
assert reps==[(0,3,5),(0,3,12),(0,3,13)]
rows=[record(S,b,m) for S in combinations(range(7),4) for b in range(16)
      for m in matching([i for i in range(14) if i//2 not in S])]
assert len(rows)==len(set(rows))==4480

for U,target in zip(reps,[(462,2314),(437,2104),(411,578)]):
    fixed=[record(range(4),s,M[j]) for s,j in zip(U,seed)]
    C=[c for c in rows if not any(conflict(c,a) for a in fixed)]
    N=[0]*len(C)
    for i,u in enumerate(C):
        for j in range(i):
            if not conflict(u,C[j]):N[i]|=1<<j;N[j]|=1<<i
    nodes=[0]
    def extend(mask,need):
        nodes[0]+=1
        if need==0:return True
        # Roots processed in reverse greedy-colour order. A clique can use
        # at most one vertex of each independent colour remaining in mask.
        rest=mask;seq=[];cost=[];co=0
        while rest:
            group=rest;co+=1
            while group:
                bit=group&-group;i=bit.bit_length()-1
                group-=bit;rest-=bit;group&=~N[i]
                seq.append(i);cost.append(co)
        for v,l in zip(reversed(seq),reversed(cost)):
            if l<need:break
            if extend(mask&N[v],need-1):return True
            mask&=~(1<<v)
        return False
    assert not extend((1<<len(C))-1,7)
    assert (len(C),nodes[0])==target
    # Positive control for the relaxation, not a graph construction.
    assert extend((1<<len(C))-1,6)
    print(U,target,"no seven extra; six extra permitted")
print("PASS")