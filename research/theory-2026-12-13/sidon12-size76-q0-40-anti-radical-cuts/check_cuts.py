"""Exact finite checks for the companion model, not a search over lifts."""
from collections import Counter
from itertools import combinations
from functools import reduce
from operator import xor
assert __debug__
S=[t<<2 for t in range(4)]+[1+(t<<4)for t in range(4)]+[2+20*t for t in range(4)]
assert len(S)==len(set(S))==12 and reduce(xor,S)==0
print("coordinates h+4*x+16*y",*S)
f=[sum(1-2*((x&z).bit_count()&1)for x in S)for z in range(64)]
assert f[0]==12 and set(map(abs,f[1:]))=={0,4}
for z in range(64):
    a,b,c=z&3,(z>>2)&3,z>>4
    assert f[z]==4*((b==0)+(1-2*(a&1))*(c==0)+(1-(a&2))*(b==c))
G=[[S[j] for j in I]for I in combinations(range(12),4)if not reduce(xor,(S[j] for j in I))]
assert G==[S[:4],S[4:8],S[8:]]
assert Counter(x for L in G for x in L)==Counter(S)
D=Counter(x^y for x,y in combinations(S,2))
assert Counter(D.values())=={1:48,2:9}
print("Walsh",sorted(Counter(f).items()),"planes",G)
print("direction multiplicities",sorted(Counter(D[z]for z in range(1,64)).items()))
ker=[t for t in range(4096)if reduce(xor,(v|64 for j,v in enumerate(S)if t>>j&1),0)==0]
assert len(ker)==32
B={0,15,240,3840,255,3855,4080,4095}
assert set(ker)>=B
assert all(t.bit_count()==6 for t in set(ker)-B)
for t,v in combinations(set(ker)-B,2):
    if t^v in B:continue
    for j in [0,4,8]:
        assert {((t>>k)&1,(v>>k)&1) for k in range(j,j+4)}=={(0,0),(0,1),(1,0),(1,1)}
print("nullspace",sorted(Counter(t.bit_count() for t in ker).items()))
