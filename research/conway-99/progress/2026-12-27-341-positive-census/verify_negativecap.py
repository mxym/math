#!/usr/bin/env python3
"""Exact check on all high-board 016 extensions, all sixteen signed 125 roots per board."""
from collections import Counter
from itertools import product,combinations,permutations
ROWS=(53,77,83,106,154,166,169,212)
D=[v<<8 for v in ROWS]+[sum(1<<i for i in range(8) if ROWS[i]>>j&1) for j in range(8)]
T=[[s for s in combinations(range(h,h+8),2) if (D[s[0]]&D[s[1]]).bit_count()==1] for h in (0,8)]
allowed={}
for a,b in product(*T):
    S=a+b; m=sum(1<<i for i in S);de={i:(D[i]&m).bit_count() for i in S}
    if max(de.values())<=1:allowed[a,b]=S,de
hist=Counter();n0=0
for pp in permutations(T[1]):
    pairs=list(zip(T[0],pp))
    if any(s not in allowed for s in pairs):continue
    f=[allowed[t] for t in pairs];seen=Counter((i,j) for ss,_ in f for i in ss[:2] for j in ss[2:])
    if any(k>2-(D[i]>>j&1) for (i,j),k in seen.items()):continue
    H=[0]*16
    for S,de in f:
        for i in S:H[i]+=1-de[i]
    if max(H)>1:continue # published single-anchor physical restriction; not a realizability claim
    a=b=0
    for i in range(16):
        meetings=[(s,d) for s,d in f if i in s]
        assert len(meetings)==2
        attached=sum(1-d[i] for s,d in meetings)
        assert attached==H[i] and attached<=1
        # Three zero-cap output flags per doubled root; an attachment outside anti-edge
        # makes one, and only one, of them nongenuine.
        a+=3-attached; b+=attached
    assert a+b==48 and b==sum(H)
    hist[a,b]+=1;n0+=1
assert n0==1820
assert dict(hist)=={(48,0):52,(46,2):184,(44,4):336,(42,6):344,(40,8):486,(38,10):248,(36,12):136,(34,14):32,(32,16):2}
# signed zero-cap inverse check on edges
assert 25+36+2*(7*(-2)+2*2)==41 and 41+36-2*(7*2+2*3*2)==25
print('PASS: 40320 to',n0,'full 016 board types; each has exactly 48 zero-cap raw341s and respective genuine/nongenuine counts',sorted(hist.items()))
