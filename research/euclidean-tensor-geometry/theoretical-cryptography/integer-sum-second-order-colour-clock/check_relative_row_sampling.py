"""Exact hypergeometric-to-categorical likelihood checks on intrinsic sums."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, prod


def law(support, Ns, k):
    N=sum(Ns)
    H=defaultdict(Q)
    P=defaultdict(Q)
    rel=0
    for h in product(range(k+1),repeat=len(Ns)):
        if sum(h)!=k:
            continue
        rep=Q(prod(comb(a,b) for a,b in zip(Ns,h)),comb(N,k))
        seq=Q(factorial(k),prod(factorial(v) for v in h))*prod(Q(a,N)**b for a,b in zip(Ns,h))
        # Every normalized falling-factorial ratio is positive (all Ns>=k).
        floor=(1-Q(k,min(Ns)))**k
        assert floor<=rep/seq<=1/floor
        v=tuple(sum(t*x[j] for t,x in zip(h,support)) for j in range(len(support[0])))
        H[v]+=rep
        P[v]+=seq
        rel+=1
    assert sum(H.values())==sum(P.values())==1
    assert set(H)==set(P)
    assert all(floor<=H[v]/P[v]<=1/floor for v in P)
    return dict(H),dict(P),floor,rel


def conv(A,B):
    ans=defaultdict(Q)
    for pa,a in A.items():
        for pb,b in B.items():
            ans[tuple(x+y for x,y in zip(pa,pb))]+=a*b
    return dict(ans)


def tests():
    overlap=ratios=groups=bounded=0
    examples=[
        (((0,),(2,)), (8,9)),
        (((0,),(3,)), (7,12)),
        (((0,0),(1,0),(0,2),(1,2)), (6,9,11,7)),
        (((0,0),(2,0),(0,1),(2,1)), (10,7,8,11)),
        (((0,0),(3,1),(0,2)),(11,9,7)),
    ]
    panel=dict()
    for i,(S,N) in enumerate(examples):
        for k in range(1,6):
            H,P,f,r=law(S,N,k)
            panel[(i,k)]=(H,P,f)
            ratios+=r
            overlap+=len(P)
    for first,second in ((0,1),(2,3),(2,4),(3,4)):
        for a,b in product(range(1,6),repeat=2):
            H1,P1,f1=panel[(first,a)]
            H2,P2,f2=panel[(second,b)]
            H,P=conv(H1,H2),conv(P1,P2)
            assert sum(H.values())==sum(P.values())==1 and set(H)==set(P)
            assert all(f1*f2<=H[z]/P[z]<=1/(f1*f2) for z in P)
            groups+=1
            bounded+=len(P)
    return len(panel),ratios,overlap,groups,bounded



def selective_mass():
    # An independent direct-subset vs grouped-count check for affine target shifts.
    from collections import Counter
    from itertools import combinations

    letters=((0,0),(4,0),(1,1),(7,1),(0,2),(4,2))
    x=letters*3
    rotate={0:2,2:1,1:0,4:8,8:5,5:4}
    y=tuple(x[rotate.get(i,i)] for i in range(len(x)))
    E=tuple(i for i in range(len(x)) if x[i][1]!=y[i][1])
    rest=tuple(i for i in range(len(x)) if i not in E)
    s={a:(a[0]-int(a[1]==1))//2 for a in letters}
    assert all(2*s[a]==a[0]-int(a[1]==1) for a in letters)
    assert Counter(x)==Counter(y)
    # Conditioning cells separated by exposed entries on E and residual planted
    # colour counts; all direct subsets within one cell have equal Bernoulli mass.
    cells={}
    for k in range(5):
        for row in combinations(range(len(x)),k):
            external=tuple(i for i in E if i in row)
            picks=Counter(x[i] for i in row if i not in E)
            key=(external,tuple(picks[a] for a in letters))
            # Verify the affine coset condition in ambient coordinates as well.
            d0,d1=(sum(y[i][k]-x[i][k] for i in row) for k in (0,1))
            inner_y=sum(s[y[i]] for i in row if i not in E)
            if key not in cells:
                cells[key]=[Counter(),0]
            cells[key][0][inner_y]+=1
            cells[key][1]+=int((d0,d1)==(0,0))
    missing=positive=0
    for (external,counts),(D,true_collisions) in cells.items():
        M={0:1}
        for a,take in zip(letters,counts):
            population=Counter(s[y[i]] for i in rest if x[i]==a)
            C=defaultdict(int)
            for k in product(*(range(1+n) for n in population.values())):
                if sum(k)==take:
                    C[sum(c*v for c,v in zip(k,population))]+=prod(comb(n,d) for n,d in zip(population.values(),k))
            M=conv({(q,):l for q,l in M.items()},{(q,):l for q,l in C.items()})
            M={q[0]:l for q,l in M.items()}
        assert M==D
        u,v=(sum(y[i][k]-x[i][k] for i in external) for k in (0,1))
        if v or u%2:
            assert true_collisions==0
            missing+=1
        else:
            wanted=sum(c*s[a] for c,a in zip(counts,letters))-u//2
            assert true_collisions==M.get(wanted,0)
            positive+=true_collisions>0
    assert missing>0 and positive>0
    return len(cells),missing,positive

if __name__ == "__main__":
    print("single panels / histogram ratios / marginal sums / convolution panels / relative image bounds:",
          *tests())
    print("selective exposure cells / incompatible affine target / positive collision:", *selective_mass())
