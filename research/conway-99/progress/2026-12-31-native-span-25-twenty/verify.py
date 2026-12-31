"""Rank 20 at 25 native labels. Integers only; no solver or external file."""
from itertools import combinations
from math import comb
from collections import Counter

def g(k,d):return sum((d+(1<<j)-1)//(1<<j) for j in range(k))
def weights(n,k):
    assert g(k,12)==n and g(k-1,12)>n-2
    allowed=[w for w in range(12,n+1) if w>=24 or n-w>=g(k-1,12-w//2)]
    a=2**(k-1)*n;b=2**(k-2)*n*(n+1)
    return allowed,a-12*(2**k-1),b-24*a+144*(2**k-1)
assert weights(25,6)==([12,16,24,25],44,272)
assert weights(24,5)==([12,16,24],12,48)
assert 272-4*44==96==12*8<13*9
assert 48-4*12==0
assert all(a+b!=26 for a in (12,16) for b in (12,16))

# Shortened generator: columns are the vectors outside a fixed three-space.
cols=[p for p in range(32) if p&3]
base=[sum(1<<i for i,p in enumerate(cols) if (p&t).bit_count()%2)
      for t in range(1,32)]
assert len(cols)==24 and Counter(b.bit_count() for b in base)=={12:28,16:3}
counts=Counter()
for choice in combinations(range(24),7):
    a=sum(1<<i for i in choice)
    # The coset with the restored coordinate 1 contains the marked octad and
    # 31 other words. No weight below twelve is allowed except one more eight.
    other=[]
    for b in base:
        w=1+(a^b).bit_count()
        if w==8:
            other.append(b)
            if len(other)>1:break
        elif w<12:break
    else:
        assert len(other)==1
        b=other[0]
        both=a&~b
        assert both.bit_count()==1
        # The restored position has generator column 32. The other common
        # position has column 32+d. The required common XOR would be d.
        d=cols[both.bit_length()-1]
        P={p for i,p in enumerate(cols) if (a&b)>>i&1}
        Q={p for i,p in enumerate(cols) if (b&~a)>>i&1}
        assert len(P)==len(Q)==6
        hit=tuple(sum((p^d) in U for p in U) for U in (P,Q))
        counts[hit]+=1
assert counts=={(2,6):1344,(6,2):1344}
print('PASS',comb(24,7),'restorations;',sum(counts.values()),'weight-compatible;',dict(counts))
print('No repeated columns and no common-XOR matching. Real rank at least 20.')
