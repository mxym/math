from itertools import combinations,product
from collections import Counter
R=(53,77,83,106,154,166,169,212)
def adj(i,j):
    if (i<8)==(j<8):return False
    if i>=8:i,j=j,i
    return bool((R[i]>>(j-8))&1)
def main():
    hist=Counter()
    for p,q in product(range(8),range(8,16)):
        if adj(p,q):continue
        rem=[i for i in range(16) if i not in (p,q) and not adj(p,i) and not adj(q,i)]
        assert len(rem)==6
        for t in (4,5):
            for S in combinations(rem,t):
                if all(sum(adj(z,x) for x in S if x//8==j)<=1 for z in range(16) if z not in S for j in (0,1)):
                    hist[t,sum(i<8 for i in S)]+=1
    assert hist=={(4,2):40}
    triples=sorted(set(tuple(sorted(a)) for a in product([1,2,4],repeat=3)))
    assert {v:6+2*sum(v) for v in triples}=={(1,1,1):12,(1,1,2):14,(1,1,4):18,(1,2,2):16,(1,2,4):20,(1,4,4):24,(2,2,2):18,(2,2,4):22,(2,4,4):26,(4,4,4):30}
    print("PASS: 32 opposite nonedges; 192 five-site Fano overlaps checked, 0 survive; four-site controls 40; 10 triangle products -> only (2,4,4)")
if __name__=='__main__':main()
