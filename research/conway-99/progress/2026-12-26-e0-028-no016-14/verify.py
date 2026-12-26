from collections import Counter
R=[53,77,83,106,154,166,169,212]
counts=Counter()
for p in range(8):
    for q in range(8):
        adj=(R[p]>>q)&1
        L=[i for i in range(8) if i!=p and not (R[i]>>q)&1]
        T=[j for j in range(8) if j!=q and not (R[p]>>j)&1]
        es={(i,j) for i in L for j in T if (R[i]>>j)&1}
        if len(es)==6:
            assert not adj and len(L)==len(T)==3
            assert all(sum(i==s for s,t in es)==2 for i in L)
            assert all(sum(j==t for s,t in es)==2 for j in T)
            # A simple 2-regular bipartite graph on 3+3 must be C6.
        counts[adj,len(es)]+=1
assert counts=={(0,6):16,(0,7):16,(1,9):16,(1,10):16}
print('PASS all 64 core pairs:',sorted(counts.items()))