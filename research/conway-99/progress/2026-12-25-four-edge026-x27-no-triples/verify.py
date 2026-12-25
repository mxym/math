"""No LP/SDP: direct integral graph-neighbor budgets in every positive-triple mother board."""
from itertools import product,combinations
from collections import Counter
bc=int.bit_count
S=range(4)
def bases():
 seen=set();r0=1;r1=sum(1<<(2*j+1)for j in S)
 # Complete all incomplete cells provisionally; flips of the three non-special
 # P pairs make their first cell the identity. Row 0 was normalized separately.
 for h in range(512):
    edges=[]
    for k in range(2,8):
        a,t=divmod(k,2)
        for j in S:
            b=(h>>(3*(a-1)+j-1)&1) if j else 0
            edges.append((k,2*j+(t^b)))
    for (p,v),(q,w)in combinations(edges,2):
        if p==q or v==w or v in (0,2,4,6)or w in (0,2,4,6): # see below for the allowed first target
            # 2,4,6 already lost one; 0 is the unique remaining neighbor of
            # the positive triple and must have g=0, so it cannot lose a port.
            continue
        X=[r0,r1]+[0]*6
        for k,b in edges:
            if (k,b) not in ((p,v),(q,w)):X[k]|=1<<b
        K=tuple(X)
        if K in seen:continue
        Y=[sum((x>>j&1)<<k for k,x in enumerate(X))for j in range(8)]
        if any(bc(a&b)>2 for V in (X,Y)for a,b in combinations(V,2)):continue
        seen.add(K);yield X,Y
def mids(X,special):
 loss=[4-bc(x)for x in X]
 opts=[list(combinations([j for j in range(5)if j!=i//2],z))for i,z in enumerate(loss)]
 for a in product(*opts):
    V=[x|(1<<(8+i//2))|sum(1<<(8+j)for j in a[i])for i,x in enumerate(X)]
    if any(bc(V[i]&V[j])>2-int(j==(i^1))for i,j in combinations(range(8),2)):continue
    Q=[sum((v>>(8+j)&1)<<i for i,v in enumerate(V))for j in range(5)]
    if any(bc(q&r)>2 for q,r in combinations(Q,2)):continue
    if not special:
        if sorted(map(bc,Q))!=[2,2,3,3,3]:continue
    else:
        if any((q&1 and bc(q)not in(2,3))or(not q&1 and bc(q)not in(1,2))for q in Q):continue
    yield Q
def main():
 c=Counter();margins=Counter()
 for X,Y in bases():
    c['frames']+=1
    L=list(mids(Y,False));R=list(mids(X,True));c['one-shore footprints']+=len(L)+len(R)
    if L and R:c['extendible frames']+=1
    M=[(x<<8)|(1<<(k^1))for k,x in enumerate(X)]+[y|(1<<(8+(k^1)))for k,y in enumerate(Y)]
    for U,V in product(L,R):
        c['joint footprints']+=1
        # U: five positive singleton masks on the negative endpoints;
        # V: five negative singleton masks on the positive endpoints.
        Q=[q<<8 for q in U]+list(V)
        A=[a|sum((q>>j&1)<<(16+k)for k,q in enumerate(Q))for j,a in enumerate(M)]
        g=[4-bc(v)for v in X+Y]+[2-bc(q)for q in Q]
        b=[(3 if j==0 else -int(A[0]>>j&1))-t for j,t in enumerate(g)]
        assert all(f in(-1,0,1)for f in b) and b.count(1)==3
        # At every endpoint j, the still unseen b values are all <=0.
        # Thus known b-neighbor sum must be >= -4*b[j]-6.
        surplus=[sum(b[k]for k in range(26)if a>>k&1)+4*b[j]+6 for j,a in enumerate(A)]
        assert min(surplus)<0,(X,Y,U,V)
        margins[-min(surplus)]+=1
 assert c=={'frames':360,'one-shore footprints':1422,'extendible frames':36,'joint footprints':432} and margins=={1:288,2:144}
 print('PASS: rank38 X27, e4 matching/opposite-capped two-root case has no positive triple;',dict(c),'strict impossible budget margins',dict(margins))
if __name__=='__main__':main()
