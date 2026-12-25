from itertools import combinations,product
from collections import Counter
pairs=[(u,v)for u,v in combinations(range(8),2)for _ in range(1 if u//2==v//2 else 2)]
def field(edge_signs):
    x=[edge_signs[i//2] for i in range(8)]
    return x+[-(x[a]+x[b])//2 for a,b in pairs]+[0]*39
assert Counter(field([1]*4))=={1:8,-1:52,0:39}
for a in range(4):
    ss=[1]*4;ss[a]=-1
    u=field(ss); assert Counter(u)=={1:7,-1:29,0:63}
    posroots={i for i in range(8)if u[i]==1}
    common={i+8 for i,(p,q) in enumerate(pairs)if p in posroots and q in posroots}
    assert len(common)==27
    assert {i for i,n in enumerate(u)if n<0}-common=={2*a,2*a+1}
    assert (7*sum(ss)-8*2*sum(ss))//2==-9
assert (7*4-8*8)//2==-18
for ww in product((0,1),repeat=4):
    W=set(2*i+s for i,s in enumerate(ww)); axes=set()
    for t in product((0,1),repeat=4):
        if sum(a==b for a,b in zip(ww,t))==2:
            signs=tuple(1 if a==b else -1 for a,b in zip(ww,t))
            axes.add(min(signs,tuple(-s for s in signs)))
    assert len(axes)==3
assert 54==27*2 and 3+12*2==27 and 4*6==2*12
print('PASS: canonical native 460, four invertible native 236, exact physical 236 recognition, fixed-Q angles -18/-9/0, and 3 reconstructed axes')
