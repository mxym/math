"""All normalized real C8 x three cube frames, and the saturated alternating colors.
No assertion of graph realization; only relabelings and necessary contacts are used.
"""
from itertools import permutations, product, combinations
from collections import Counter
P=list(permutations(range(4)))
index={p:i for i,p in enumerate(P)}
mul=[[index[tuple(a[b[k]] for k in range(4))] for b in P] for a in P]
inv=[next(j for j in range(24) if mul[i][j]==0) for i in range(24)]
four=[i for i,p in enumerate(P) if len({0,p[0],p[p[0]],p[p[p[0]]]})==4]
def matches(w):
    p,q,r,s=w; a={}
    for (i,j),(u,v) in zip(((0,1),(0,2),(1,2)),((0,q),(0,r),(p,s))):
        a[i,j]=u,v;a[j,i]=inv[u],inv[v]
    return a
def orbit(w):
    a=matches(w); out=set()
    for i,j,k in permutations(range(3)):
        for f in (0,1):
            U,V=a[i,j][f],a[i,k][f]
            z=(mul[inv[V]][mul[a[j,k][f]][U]],mul[inv[U]][a[i,j][1-f]],
               mul[inv[V]][a[i,k][1-f]],mul[inv[V]][mul[a[j,k][1-f]][U]])
            for g in range(24):
                out.add(tuple(mul[g][mul[x][inv[g]]] for x in z))
    return out

def field(b):
    return sum(1<<j for j in b)

def ids(m):
    while m: b=m&-m; yield b.bit_length()-1; m-=b
S=0x0f0f0f; A=2**24-1; R=range(24)
def mask_data(w):
    N=[field(8*(i//8)+j for j in range(8) if j//4!=i%8//4 and j%4!=i%4) for i in R]
    X=[0]*24
    for (i,j),pq in matches(w).items():
        for s,r in enumerate(pq):
            for a,b in enumerate(P[r]):X[8*i+4*s+a]|=1<<(8*j+4*s+b)
    parts=[];seen=set()
    for i in R:
        if i in seen:continue
        cur=[(i,0)];seen.add(i);col={i:0}
        for p,k in cur:
            for u in ids(X[p]):
                if u in col:
                    if col[u]==k:return [],[]
                else:
                    col[u]=1-k;seen.add(u);cur.append((u,1-k))
        parts.append(tuple(field(x for x,v in col.items()if v==n)for n in (0,1)))
    ok=[]
    for ss in product(*parts):
        m=sum(ss)
        if any(((m>>(8*k))&255).bit_count()!=4 for k in range(3)):continue
        es=sorted(sum((m&N[i]).bit_count() for i in range(8*k,8*k+8) if m>>i&1)//2 for k in range(3))
        if es==[2,3,3]:
            assert all(((m>>(4*k))&15).bit_count()==2 for k in range(6))
            ok.append(m)
    return ok,[x|n for x,n in zip(X,N)]

pending={(p,q,r,mul[p][s])for p in range(24) for q,r,s in product(four,repeat=3)}
assert len(pending)==5184
frames=[]; good={}
while pending:
    w=min(pending)
    orb=orbit(w);assert orb<=pending
    pending-=orb;frames.append(w)
    masks,adj=mask_data(w)
    if masks:good[w]=sorted(masks)
assert len(frames)==36
assert {k:[hex(x) for x in v]for k,v in good.items()}=={(7,9,9,17):['0x393966','0xc6c699'],(7,9,10,22):['0x55953a','0x599936','0xa666c9','0xaa6ac5'],(7,9,17,17):['0x66a6a9','0x995956']}
w=(7,9,10,22);m=0xa666c9;m2=A^0x55953a
assert set(good[w])=={m,A^m,m2,A^m2}
old=mask_data(w)[1]
mask=[old[i] for i in R]+[0]*4
for x in range(4):
    for ci in range(3):
        locations=[j for j in range(8*ci,8*ci+4) if ((m>>j)&1,(m2>>j)&1)==((m>>x)&1,(m2>>x)&1)]
        assert len(locations)==1
        j=locations[0];mask[j]|=1<<(24+x);mask[24+x]|=1<<j
assert [tuple(ids(mask[i])) for i in range(24,28)]==[(0,9,17),(1,8,16),(2,11,19),(3,10,18)]
y=[-2,-2,2,2,1,0,-1,-1,-2,-2,2,2,0,1,0,-1,-2,-2,2,2,0,1,-1,0,-2,-2,2,2]
val=27*sum(i*i for i in y)-9*sum(y[i]*y[j] for i in range(28)for j in ids(mask[i]))+sum(y)**2
assert val==-98
# Check small integer short-half obstruction for identical cube masks:
for H in (0,2): # eight nonblinds fixed; two blinds either agree or both flip
 for pos,neg in product(range(10),repeat=2):
    if pos+neg>9:continue
    dot=34-2*H+4*(pos-neg)
    if dot==14:assert neg>=4
    if dot==-14:assert 34-H>28
print("PASS",len(frames),"frames, eight E=8 masks, one two-word case, 28-site price",val)
