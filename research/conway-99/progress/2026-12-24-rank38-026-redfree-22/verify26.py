"""Exhaust the projective red-free 23-split subfamilies (ordinary Python + NumPy).
Run OPENBLAS_NUM_THREADS=1 python -I verify26.py. No LP solver or stored numerical prices."""
from itertools import product
from collections import Counter
from fractions import Fraction as F
import numpy as np

def go():
    F7=(0,1,2,3,4,5,6)
    X=np.array([v for v in product(F7,repeat=5)
                if next((t for t in v if t),0) in (1,2,3)
                and (sum(t*t for t in v[:4])+3*v[4]**2)%7==1],dtype=np.int16)
    assert len(X)==1176
    P=((X*np.array([1,1,1,1,3],dtype=np.int16))@X.T)%7
    def bits(b):
        return int.from_bytes(np.packbits(b,bitorder='little').tobytes(),'little')
    rows=[bits(r) for r in np.isin(P,(2,3,4,5))]
    gg=np.array([0,23,-3,-1,1,3,0],dtype=np.int64)
    total=Counter()
    goal=23
    I=np.eye(goal,dtype=np.int64)
    def leaf(so):
        G=gg[P[np.ix_(so,so)]]
        assert all(G[i,i]==23 for i in range(goal))
        H=28*I-G
        # Every entry in the following triple products is bounded in absolute
        # value by 23^2*53^3<2^31; int64 is exact.
        if not np.any((H@(H-19*I))@(H-24*I)):
            # Symmetric H has spectrum contained in {0,19,24}.
            assert F(23,4)>14*(F(4,9)-F(1,26))
            total['site']+=1
            return
        # Floating arithmetic only proposes an integer negative-energy witness.
        z=np.rint(np.linalg.eigh(G.astype(float))[1][:,0]*1000).astype(np.int64)
        assert max(abs(z))<=1001 and 23**3*1001**2<2**63
        assert int(z@G@z)<0
        total['negative']+=1
    def visit(so,U):
        if len(so)==goal:leaf(so);return
        if len(so)+U.bit_count()<goal:return
        order=[];classes=[];t=U;col=0
        while t:
            q=t;col+=1
            while q:
                bit=q&-q;q^=bit;t^=bit;j=bit.bit_length()-1
                order.append(j);classes.append(col);q&=~rows[j]
        for j,c in zip(reversed(order),reversed(classes)):
            if len(so)+c<goal:return
            visit(so+[j],U&rows[j]);U^=1<<j
    def sg(i):return 1 if i in (2,3) else -1
    u=0;seen=set()
    for typ in [(2,5),(3,4)]:
        v=next(j for j in range(len(X)) if P[u,j] in typ)
        sv=sg(P[u,v]);span={tuple((a*X[u]+b*sv*X[v])%7):(a,b)
                             for a in F7 for b in F7}
        for w in range(len(X)):
            if P[u,w] not in (2,3,4,5) or P[v,w] not in (2,3,4,5):continue
            sw=sg(P[u,w])
            key=(int(P[u,v])*sv%7,int(P[u,w])*sw%7,int(P[v,w])*sv*sw%7,
                 span.get(tuple(sw*X[w]%7),None))
            if key in seen:continue
            seen.add(key);visit([u,v,w],rows[u]&rows[v]&rows[w])
    assert len(seen)==17 and total=={'site':3066,'negative':8988},(len(seen),total)
    print('PASS: 1176 lines, 17 signed/dependence triple anchors, 12054 lifted 23-cliques;',dict(total),flush=True)
if __name__=='__main__': go()
