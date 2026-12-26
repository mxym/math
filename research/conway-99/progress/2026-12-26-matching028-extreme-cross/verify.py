"""Upper bounds for maximally tilted cross rays at an independent-or-matching native 028.
Only finite integer height ledgers, with deliberately overcounted possible host pairs.
Author: Zhang, Yongxian.
"""
from itertools import combinations
from math import comb

def bounds(e):
    best = -1
    witness = None
    boxes=0
    for H3 in range(30):
        for H4 in range(10):
            for H5 in range(4):
                H0 = 29-5*e-H3-3*H4-6*H5
                if H0<0: continue
                rem=71-H0-H3-H4-H5
                H2=140-4*e-3*H3-4*H4-5*H5-rem
                H1=rem-H2
                H=(H0,H1,H2,H3,H4,H5)
                if min(H)<0: continue
                assert sum(H)==71 and sum(i*n for i,n in enumerate(H))==140-4*e
                assert sum(i*i*n for i,n in enumerate(H))==336-22*e
                boxes+=1
                heights=[i for i,n in enumerate(H) for _ in range(n)]
                base=sum(i>=max(1,5-min(e,4)) for i in heights)
                # Each unordered common-positive pair consumes its unique blind zero pair.
                q=comb(H0,2)
                if e in (1,4): q=min(q,1)
                if e==5: q=0
                eligible={v for x,y in combinations(range(71),2)
                          if heights[x]+heights[y]>=11-min(e,3) for v in (x,y)}
                hosts=sorted((heights[v] for v in eligible),reverse=True)[:2*q]
                # Each such host may charge at most h total crossing pairs as the first field's main root;
                # the ordinary k=4 vertex bound already pays one of those h in base.
                assert all(i>=max(1,5-min(e,4)) for i in hosts)
                common=min(base+sum(i-1 for i in hosts),H1+sum(hosts))
                if common>best:best,witness=common,H
    exceptional=4*e+2*best
    return boxes,best,exceptional,1050-826-16*e-exceptional,980-826-16*e-exceptional

expected=[(220,3,6,218,148),(161,13,30,178,108),(104,19,46,146,76),
          (59,36,84,92,22),(27,27,70,90,20),(7,26,72,72,2)]
for e,row in enumerate(expected):
    result=bounds(e)
    assert result==row,(e,result,row)
    print(e,*result)
print("PASS: 578 complete integer height histograms; marked crossing rays only")