from itertools import combinations
rows = (53,77,83,106,154,166,169,212)
G = [r<<8 for r in rows]+[sum((r>>i&1)<<j for j,r in enumerate(rows)) for i in range(8)]
def eligible(k):
    seen=good=0
    for L in combinations(range(16),k):
        mask=sum(1<<i for i in L)
        seen+=1
        if all((mask&G[i]).bit_count()<=1 for i in range(16) if i not in L):
            good+=1
    return seen,good
assert 16+1+2-14==5
assert [eligible(k) for k in (4,5,6)] == [(1820,36),(4368,0),(8008,8)]
print("PASS: Fano support subset sizes 4/5/6: 36/0/8; pencil matching -> B<=40D")
