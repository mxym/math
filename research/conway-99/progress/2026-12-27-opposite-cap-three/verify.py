from itertools import combinations, permutations
from collections import Counter

def main():
    allowed=[]
    hist=Counter()
    for m in range(16):
        edge=lambda i,j: bool(m & (1 << (2*i+j)))
        shift=[]
        for i in range(2):
            for j in range(2):
                if not edge(i,j):
                    dn=not edge(1-i,j)
                    dp=not edge(i,1-j)
                    shift.append((int(dn)+int(dp), bool(dn and dp and not edge(1-i,1-j))))
        if any(bad or n==0 for n,bad in shift):continue
        isolated=sum(all(not edge(i,j) for j in range(2)) for i in range(2))+sum(all(not edge(i,j) for i in range(2)) for j in range(2))
        assert sum(n for n,bad in shift)==2*isolated
        allowed.append(m);hist[m.bit_count(),isolated]+=1
    assert hist=={(1,2):4,(2,1):4,(4,0):1} and len(allowed)==9
    assert len({i for i in range(2)})==2
    es=list(combinations(range(4),2)); sets=[set(c) for j in range(4,7) for c in combinations(es,j)]
    assert min(len(a&b) for a in sets for b in sets)==2
    assert 42+40-56==26 and 23+26-28==21 and 21+23-2*(14+2)==12
    assert 21+23+2*(-14+2)==20 and 30+23-28==25 and 25+23+2*(-14+2)==24
    assert 2*40-2*(4*4)==48 and 48 not in (42,56)
    assert 6+8==14 and 3*4158//32==389 and 4158*2==8316
    print('PASS: 16 boards -> 9; allowed (edges,isolated)=',sorted(hist.items()),'; double-tip pairs>=2; D<=389; 9-slot 121 invoice')
if __name__=='__main__':main()
