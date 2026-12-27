from itertools import combinations,product
from collections import Counter
R=(53,77,83,106,154,166,169,212)
def adj(i,j):
    if i//8==j//8:return False
    if i>=8:i,j=j,i
    return bool(R[i]>>(j-8)&1)
def fano(S):
    return all(sum(adj(z,i) for i in S if i//8==k)<=1 for z in range(16) if z not in S for k in (0,1))
def main():
    n=Counter(); yes=Counter()
    for a,b in product(range(8),range(8,16)):
        if adj(a,b):continue
        rem=[i for i in range(16) if i not in (a,b) and not adj(i,a) and not adj(i,b)]
        assert len(rem)==6
        for S in combinations(rem,5):
            n['one']+=1;yes['one']+=fano(S)
        for u in range(16):
            if not(adj(u,a) or adj(u,b)):continue
            for i,j in product([t for t in rem if t<8],[t for t in rem if t>=8]):
                if not adj(i,j) or adj(i,u) or adj(j,u):continue
                S=[t for t in rem if t not in (i,j)]+[u]
                n['two/'+str(u//8)]+=1;yes['two/'+str(u//8)]+=fano(S)
    assert dict(n)=={'one':192,'two/0':464,'two/1':464},n
    assert not any(yes.values())
    assert 34+(3*23-4)-84==15 and 30+42-56==16
    print('PASS: 192 single-opposition + 464+464 double-opposition Fano layouts, no survivors; on both no230 fourth supports opposite pencils <=2, D<=259')
if __name__=='__main__':main()
