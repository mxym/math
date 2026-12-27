#!/usr/bin/env python3
"""Five physical discharging tables after the published 59 rank-free exterior cuts."""
from pathlib import Path
from itertools import combinations
from math import gcd,ceil
from fractions import Fraction as Q
import runpy,json,base64,zlib,sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'2026-12-27-allrank-mixed-angle2'
ns=runpy.run_path(str(root/'verify.py'),run_name='__main__')
def weight(g,neighbors):
    h = sorted(neighbors)
    def code(x,l): return str(x)+':'+''.join(str(v) for v in sorted(l))
    flip=(1,0,2,3)
    return W.get(min(code(g,h),code(flip[g],[flip[v] for v in h])),0)

# Every actual rooted quartet chooses four different spokes of the seven matched pairs.
# A transversal triple of literal tips at one physical vertex is in at most one 016 (rank 38).
stars=[
 (0,((1,3),)*4+((3,3),)*3,14),
 (2,((3,3),)*7,15),
 (3,((0,1),)+((2,3),)*3+((3,3),)*3,28),
 (3,((0,3),(1,3))+((2,3),)*3+((3,3),)*2,42)]
def star_tax(tgt):
    cost=0; quad_count=0; triple_count=0
    for j,(g,spokes,pop) in enumerate(stars):
        # First role also represents g=1 by the same simultaneous shore exchange.
        ds=[e for b in spokes for e in b]; code=[10*v+ds[i^1] for i,v in enumerate(ds)]
        def tau(t):return T.get((j,tuple(sorted(code[i] for i in t))),0)
        for t in combinations(range(14),3):
            if len({i//2 for i in t})==3:cost+=pop*tau(t);triple_count+=1
        for q in combinations(range(14),4):
            if len({i//2 for i in q})!=4:continue
            assert sum(tau(t) for t in combinations(q,3)) >= weight(g,[ds[i] for i in q])
            quad_count+=1
    assert (cost,quad_count,triple_count)==(tgt,2240,1120)
    return cost


pack=json.loads(zlib.decompress(base64.b64decode("eNp1mMmO4zAMRP8l5wAhWdSWX2n0ce5zb/S/j+UlklgeIAjikqyF0iuJ+Xn8fbx/HiZNXoZcXyW5tPx4f/088BYze7xLk+fxgMfbJR0P2B7sKED/nVr/bXulpOV46AVIvj/stVT3atgftg7397X30ur10Es8/T6/vuz5pU/D9vl+mtfvZ1f2513yPCuw76emskhYJdhey2RRsCpYlP2V/a3UFgWrglVBVFTWiaB/9FLSpcQ6ytI5Nb2mdkjQMbWhYCh7hTGRoWBVsCgh2OBgg4MNCjYo2KBgg4INCjYo2KN7Cd0LdS9rZ0KdCXUmN511Udd2lNrR663v7+fDir9g8lIxgS1wqU5wpTLY8oFWGWTVNsBym7iasaqDKoVMVBFULpEpVGKKkSKiPALlkSePOJVIU4kwlchSiSi5RJIiSFcNJWXCiCjyCJFHhkpEqESCSgQIlQBifggfj/R4hMcjOyWiUyI5hcAhbjxi45GaEqEpkZkSkfFITInAlIMXz/mF0uylVrKd55FssPT9vZ0T2899q7fnBFL2QVJOPlBSn2GyQVM7ETpwwsSTpToDNRPl4gMp5NyZkn2H9Tlss9ymMQlYBHyEBUPls63KVGlfEeXTzuc6oDqY6owtlS3SOitYlGlXGQFrRKwRskbMXnM9pHlmp3LNYwG7eiRb6Yj8SFha/tSZFcSuFNz5aRCXMJ+8Hj1jj9hiGpcyuYaRbRj5htHJW4WPXuej16N3zEOyZUhhoUELDVpo0EKPoAnFSMKAhAYka/dC3Qt1LzcxOp1lbkepHb3e6uaSNW++olq3M7lWyeeBfLnLVjr8xRzDYaydJ+vuHZpbnU7rXIfFGHx4jEn2YTKXexwuk1seLtPm2zCK1OEy22CMbKZq9JlZwVBmp6nI5DQWnSbeovvV5rp96929+pTSdEU/VzPaT3SkYFJjF24xjH6zSAgSSBqW85n0sJzP6IfnfC6PH9NRWQxlNLW4zkfii7GyxFdlxc0Ibm74p5SmPODc6tGNZjcY5nMEZnGfRcIqxQ0C3g7gxQcvPnjxwYsPXnzw4oMXf3GhGC8J4xIel4RBCA9CeBByF6/Ti5a2lNvSz4vdjjzll5XNjFRaM/PFjKz5MCP09MBOt3D3yZkUkzGpDl/ClKBPacT2PXnSkcafljQ5ki2ZhNRhQXrsRauLBfW5a/tIekaoRp+aK12bYJd0BnmbRzCvyTguhe5EN65E2QqiJSEaEij5p3QlUb6SKGFJlLGkeI1JHv0kHO16NrMQj8g7KMmnDCVRipIoR0lKpFOOwik+IuWIjIPye0pSEmUpNyxTmoIIMii5pzwlUaKSKFMB5faUqqSeq/w+H3/6H2jQ9njz32gbPh232wLI/wpSL1j/Muhyu5X9vnaSe7ncyvm+dr5vu9zXLve1633t9h95HyDlf5tPSi+5ubxtRboliGykv7//AATrlgA=")))['p']
rules=[];rawnums=[]
for spec,(W,pr) in pack.items():
    den,prod,tgt=map(int,spec.split('/'));T={(j,tuple(t)):v for j,t,v in pr}
    assert len(T)==len(pr) and all(v>=0 for v in T.values())
    assert star_tax(tgt)==tgt
    minimum={}
    for (b,a,k),mult in ns['cols'].items():
        if b in ns['cert']:continue
        x,y,w=b;colors=[0 if x>>i&1 else 1 if y>>i&1 else 2 if w>>i&1 else 3 for i in range(16)]
        cost=sum(weight(colors[i],[colors[j]for j in ns['ids'](ns['A'][i])])for i in range(16))+den*(a==4)
        minimum[a,k]=min(minimum.get((a,k),10**12),cost)
    # Sorted unit-stock exceptions: 018, 026, two-site perpendicular, four-site perpendicular.
    ex=((6,0),(2,0),(0,1),(0,2))
    assert all(minimum[z]>=prod for z in minimum if z not in ex)
    add=[max(0,prod-minimum[z])for z in ex]
    dims=[den,prod,tgt,*add];g=gcd(*dims)
    print('physical price and exceptional surcharges:',[t//g for t in dims])
    h=gcd(den,prod,tgt);rawnums.append((den//h,prod//h,tgt//h))
    rules.append((den,prod,tgt))
assert sorted(rawnums)==sorted([(1045,1184,377048),(137,160,51016),(411,632,212716),(1027,1864,646772),(19,116,45801)])
def lower(d):return max(0,*(ceil(Q(prod*d-tgt,den))for den,prod,tgt in rules))
assert [(d,lower(d))for d in (318,319,357,366,370,380)]==[(318,0),(319,1),(357,45),(366,56),(370,60),(380,72)]
print('PASS: 5 exact prices; D=318,319,357,366,370,380 require A4 per physical Fano >=',[lower(d)for d in (318,319,357,366,370,380)])
