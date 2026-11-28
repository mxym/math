"""Exact finite-grid identification and rounding controls in an oblique chart."""
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
from random import Random

def push(law,B):
    q=defaultdict(F)
    for x,w in law.items():
        q[sum(a*b for a,b in zip(x,B))]+=w
    return dict(q)

def wp(p,q,exponent):
    a=[[x,w] for x,w in sorted(p.items())];b=[[x,w] for x,w in sorted(q.items())]
    i=j=0;value=F(0)
    while i<len(a) and j<len(b):
        w=min(a[i][1],b[j][1]);value+=w*abs(a[i][0]-b[j][0])**exponent
        a[i][1]-=w;b[j][1]-=w
        if not a[i][1]:i+=1
        if not b[j][1]:j+=1
    assert i==len(a) and j==len(b)
    return value

def normalized(xs,weights):
    q=defaultdict(F)
    for x,w in zip(xs,weights):q[x]+=F(w,sum(weights))
    return dict(q)

def main():
    rng=Random(3723);truths=grids=comparisons=large=0
    # B = [[2,1],[1,1]], with inverse [[1,-1],[-1,2]].
    axes=((2,1),(1,1))
    inv=lambda u,v:(u-v,2*v-u)
    for _ in range(81):
        seed=list({(rng.randrange(-7,8),rng.randrange(-7,8)) for _ in range(4)})
        mu=normalized(seed,[rng.randrange(1,12) for v in seed])
        pu=[push(mu,a) for a in axes];C=[list(sorted(m)) for m in pu]
        grid={inv(u,v) for u,v in product(*C)}
        k=1+max(C[0])-min(C[0])
        pattern=lambda xy:sum(a*b for a,b in zip(xy,(2+k,1+k)))
        gkey={pattern(x):x for x in grid}
        assert len(gkey)==len(grid)
        direct={gkey[f]:w for f,w in push(mu,(2+k,1+k)).items()}
        assert direct==mu
        pts=list({(F(rng.randrange(-65,66),5),F(rng.randrange(-65,66),5)) for i in range(11)})
        nu=normalized(pts,[rng.randrange(1,16) for _ in pts])
        rounded=defaultdict(F);cm=[F(0),F(0)];ct=[F(0),F(0)]
        for x,mass in nu.items():
            vals=[sum(a*b for a,b in zip(x,v)) for v in axes]
            nearest=[min(opts,key=lambda u:(abs(u-v),u)) for opts,v in zip(C,vals)]
            y=inv(*nearest);rounded[y]+=mass
            for j,p in enumerate((1,2)):
                cm[j]+=mass*sum(abs(a-b)**p for a,b in zip(vals,nearest))
                ct[j]+=mass*sum(abs(a-b)**p for a,b in zip(x,y))
        assert set(rounded)<=grid
        for j,p in enumerate((1,2)):
            E=sum(wp(push(nu,a),f,p) for a,f in zip(axes,pu))
            assert cm[j]<=E
            assert ct[j]<= (3 if p==1 else 9)*E
            comparisons+=1
        truths+=1;grids+=len(grid);large+=len(nu)>len(mu)
    print("rational truth panels / grid candidates / cost bounds / larger competitors:",
          truths,grids,comparisons,large)
main()
