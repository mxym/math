from collections import Counter
from itertools import combinations, product

def mul(a,b,mod,n):
    c=0
    while b:
        if b&1: c^=a
        a<<=1
        if a>>n: a^=mod
        b>>=1
    return c

def powf(a,k,mod,n):
    b=1
    for _ in range(k): b=mul(a,b,mod,n)
    return b

def span(vectors):
    out={0}
    for v in vectors:
        out|={u^v for u in out}
    return frozenset(out)

def asmask(L):
    return sum(1<<x for x in L)

def points(mask):
    while mask:
        b=mask&-mask
        yield b.bit_length()-1
        mask^=b

def subspaces(d):
    level={1}
    for k in range(d+1):
        yield from sorted(level)
        if k==d: break
        nxt=set()
        for H in level:
            S=tuple(points(H))
            for v in range(1,1<<d):
                if (H>>v)&1: continue
                nxt.add(H|sum(1<<(v^u) for u in S))
        level=nxt

def dim(mask):
    m=mask.bit_count()
    assert m and (m&(m-1))==0
    return m.bit_length()-1

def frames(B,scale,a):
    yield tuple(B)
    for j in range(1,len(B)):
        C=list(B); C[j]^=C[0]; yield tuple(C)
        C=list(B); C[0]^=C[j]; yield tuple(C)
    C=list(B); C[1]^=scale(a,C[0]); yield tuple(C)

def bin_field(f,m):
    return lambda a,v: sum(mul(a,(v>>(f*i))&((1<<f)-1),m,f)<<(f*i)
                            for i in range(16//f))

def panels(B,scale,R,m,d):
    assert len(R)>1
    masks=[]
    for frame in frames(B,scale,R[-1]):
        row=[]
        for x in frame:
            P={scale(a,x) for a in R}
            H=asmask({sum(q<<(d*j) for j,q in enumerate(t)) for t in product(P,repeat=m)})
            row.append(H)
        masks.append(tuple(row))
    assert len(set(sum(masks,())))<=2*len(B)
    return masks

def check_panel(name,d,m,B,scale,R,Kgen,expected):
    if Kgen is None: kval=lambda a: a
    else: kval=Kgen
    rows=panels(B,scale,R,m,d)
    flat=seen=framepairs=0
    for Q in subspaces(d*m):
        P=tuple(points(Q))
        Klinear=all((Q>>kval(x))&1 for x in P)
        if not Klinear: continue
        seen+=1
        rank=dim(Q)
        scores=[sum(dim(Q&H) for H in row) for row in rows]
        assert max(scores)<=rank
        hit=all(v==rank for v in scores)
        assert hit==(Q in expected)
        flat+=hit; framepairs+=len(scores)
    assert flat==len(expected)
    print(name, 'K-subspaces / exact flats / frames / tests:',seen,flat,len(rows),framepairs)

p4=bin_field(2,7)
for g in (2,3):
    check_panel('F2, F4 module rank '+str(g),2*g,1,[1<<(2*i) for i in range(g)],p4,range(4),None,
                {1,(1<<(1<<(2*g)))-1})

def twistscalar(x):
    return mul(2,x&3,7,2) | (mul(3,(x>>2)&3,7,2)<<2)

check_panel('F4, two scalar embeddings',4,1,[1,4],p4,range(4),twistscalar,{1,(1<<16)-1})

mod=67
assert len({powf(2,i,mod,6) for i in range(63)})==63
a=powf(2,21,mod,6)
b=powf(2,9,mod,6)
R=[0,1,a,a^1]
scale=lambda x,y:mul(x,y,mod,6)
B=[]
P={0}
for x in range(1,64):
    if x not in P:
        B.append(x)
        P={p^scale(t,x) for p in P for t in R}
    if len(P)==64: break
assert len(B)==3
check_panel('F8, quadratic F4 action',6,1,B,scale,R,lambda x:scale(b,x),{1,(1<<64)-1})

def ext(v):
    return sum(((v>>i)&1)<<(2*i) for i in range(3))
expected=set()
for B0 in subspaces(3):
    U={ext(v) for v in points(B0)}
    expected.add(asmask(span(list(U)+[p4(2,u) for u in U])))
# R=F2, W=F4, two F2 slots; the K-subspaces have dimension at most 3.
check_panel('F4, F2 slopes, three axes',2,3,[1,2],p4,range(2),lambda x:p4(2,x),expected)

# Sharp 4-group wall over F2 with R=F4 and one 4-dimensional atom.
L=sorted({asmask({p4(a,v) for a in range(4)}) for v in range(1,16)})
S=list(subspaces(4))
assert len(L)==5 and len(S)==67
bad=Counter()
for r in range(4):
    for G in combinations(L,r):
        assert any(0<dim(Q)<4 and all(2*dim(Q&H)==dim(Q) for H in G) for Q in S)
        bad[r]+=1
for G in combinations(L,4):
    assert all(sum(dim(Q&H) for H in G)<=2*dim(Q) for Q in S)
    assert {Q for Q in S if sum(dim(Q&H) for H in G)==2*dim(Q)}=={1,(1<<16)-1}
print('All short line menus / sharp four-line menus:',sum(bad.values()),len(list(combinations(L,4))))
