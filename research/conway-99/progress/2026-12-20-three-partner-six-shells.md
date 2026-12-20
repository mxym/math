# Six labeled-normal-form wing candidates at the t=3, d=5 boundary

Research progress, 2026-12-20. Zhang, Yongxian.

No graph is constructed. These are at most six triangle-wing templates (not a count of 99-graphs). The calculation uses no symmetry of the ambient graph. Two candidates with coincident abstract underlying graphs have not been asserted distinct up to unrestricted isomorphism.

Let a line have three fixed transverse triangle partners and exactly five uncovered squares on its sides. In the [odd equality theorem](2026-12-20-odd-line-two-cut-gap.md) its U side profile is (1,2,2). Since v≤t=3, its V profile is (0,1,1), so q=(1,3,3). The two aligned moving-to-fixed steps are disjoint, using four external sites. Each color has odd external count, hence there are at least five. Seven external sites cannot occupy only seven incident transverse edges: a seven-site union of complete moving cycles is impossible since cycle sizes are multiples of three. Seven with an incomplete cycle meets at least eight edges. These edges all count in q, so there are exactly five external sites with color counts (3,1,1). Relabel the three-occurrence color 0. The unique external 1 and 2 must be next to each other on the q=1 transition between their colors: it cannot touch color 0 since this would already see three external endpoints. Each of the two good steps has one end at color 0 because they occur on the q=3 sides. Thus the five exterior-assigned moving sites are a consecutive 0,1,2,0 block plus an isolated 0, with no other adjacency among them. The two good pairs (0,1) and (2,0) map under mate to different fixed labels A,B. The isolated color 0 must map to the third label C, since A and B already contain their respective color-0 mates. The only unused fixed positions are A2,B1,C1,C2, and the mandatory internal pairs are A2-C2 and B1-C1. All five boundary mate edges are fixed by this description.

Exactly seven moving transverse edges meet the 4+1 set (four-block uses five incident edges and the singleton uses two). These account for all q=7, so every edge between remaining moving vertices is internally paired. Removing the four-block and singleton from their moving cycles produces precisely two oriented paths; other entire cycles are clean. If both holes were on one cycle, they are separated on either side by at least two sites (both end with color 0). If on different cycles the same lower bound holds. These two paths must map to one another: otherwise one is a finite orientation-preserved path mated to itself, impossible. They have the same length r≡2 mod 3, start color 1, and get paired point by point. If the defects are on a single ring it has length 2r+5; if on two rings their lengths are r+4 and r+1. When r=2 in the single-ring case, two aligned moving ring edges would be separated by three positions producing three common neighbors; in the two-ring case length r+1=3 would itself be a fixed triangle. The full moving size is 27, hence r belongs to {5,8,11}. At r=8 a single additional length-six cycle must be entirely internally aligned, but a lone 6-cycle would pair to itself by the antipodal shift, giving K3,3. Thus r=5 or 11. For 11 nothing is left. For 5 the twelve remaining sites are either one 12-cycle internally half-rotated by six, or two six-cycles mated to one another, with any color-preserving shift equivalent via relabeling. This gives 2+4 cases.

The checker builds the six exact 36×36 adjacencies, verifies the computed partner count and bad steps, degree/common-neighbor quotas, the absence of one-/two-edge cuts inside any connected component. None of these checks realize an exterior. In particular a linear relaxation over words or a star pass alone is not an existence result.

## `three_partner_six_shells.py`

```python
from itertools import combinations

def make(r, two, h):
    n=2*r+5; j=r+4
    W=[set() for _ in range(36)]
    P=[None]*36
    M=[None]*36
    def put(a,b): W[a].add(b);W[b].add(a)
    def cycle(x):
        for a,b in zip(x,x[1:]+x[:1]): put(a,b);P[a]=b
    def mate(a,b): put(a,b);M[a]=b;M[b]=a
    if two:cycle(list(range(j)));cycle(list(range(j,n)))
    else:cycle(list(range(n)))
    for i in range(r):mate(4+i,j+1+i)
    F=lambda i,c:n+3*i+c
    for i in range(3):cycle([F(i,c) for c in range(3)])
    for u,c,i in ((0,0,0),(1,1,0),(2,2,1),(3,0,1),(j,0,2)):mate(u,F(i,c))
    mate(F(0,2),F(2,2));mate(F(1,1),F(2,1))
    if r==5:
        base=n+9
        if h==1:cycle(list(range(base,36)))
        else:cycle(list(range(base,base+6)));cycle(list(range(base+6,36)))
        for i in range(6):mate(base+i,base+i+6)
    return W,P,M

def check(k):
    W,P,M=make(*k)
    assert all(len(g)==3 for g in W)
    assert all((P[i]-i)%3==1 and (M[i]-i)%3==0 and M[M[i]]==i for i in range(36))
    assert all((i in W[j])+(i%3==j%3)+len(W[i]&W[j])<=2 for i in range(36) for j in range(i))
    fix=[P[P[P[i]]]==i for i in range(36)]
    d=[0]*3;v=[0]*3
    for i in range(36):
        if not fix[i]:
            if M[P[i]]!=P[M[i]]:d[i%3]+=1
            elif fix[M[i]]:v[i%3]+=1
    assert sum(fix)==9 and sorted(d)==[1,2,2] and sorted(v)==[0,1,1]
    E=[(i,j) for i in range(36) for j in W[i] if i<j]
    def count(ban):
        todo=set(range(36));out=0
        while todo:
            stack=[todo.pop()];out+=1
            while stack:
                i=stack.pop()
                for j in W[i]:
                    if j in todo and tuple(sorted((i,j))) not in ban:
                        todo.remove(j);stack.append(j)
        return out
    count0=count(set())
    assert all(count({e,f})==count0 for e,f in combinations(E,2))
    print('r, two defective rings, healthy shape:',k,'component count',count0,'d',d,'v',v)

if __name__=='__main__':
    for k in [(5,d,h) for d in (0,1) for h in (1,2)] + [(11,d,0) for d in (0,1)]:
        check(k)
```
