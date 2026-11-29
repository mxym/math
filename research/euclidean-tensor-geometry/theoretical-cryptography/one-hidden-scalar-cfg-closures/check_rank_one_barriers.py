from itertools import combinations, product
from random import Random

def eye(n):
    return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))

def transpose(a):
    return tuple(zip(*a))

def mul(a,b):
    cols=transpose(b)
    return tuple(tuple(sum(u*v for u,v in zip(row,col)) for col in cols) for row in a)

def prod1(arr,n):
    value=eye(n)
    for a in arr:
        value=mul(value,a)
    return value

def outer(x,y):
    return tuple(tuple(i*j for j in y) for i in x)

def scale(a,t):
    return tuple(tuple(t*x for x in row) for row in a)

def pair(u,v):
    m,n=len(u),len(v)
    return tuple(tuple(row)+(0,)*n for row in u)+tuple((0,)*m+tuple(row) for row in transpose(v))

def split(a,m):
    return tuple(tuple(row[:m]) for row in a[:m]),transpose(tuple(tuple(row[m:]) for row in a[m:]))

rng=Random(82813)

def mat(n):
    return tuple(tuple(rng.randrange(-2,3) for i in range(n)) for j in range(n))

def units(n):
    value=eye(n)
    for _ in range(3):
        i,j=rng.sample(range(n),2)
        b=[list(row) for row in eye(n)]
        b[i][j]=rng.randrange(-3,4)
        value=mul(value,b)
    return value

def vec(n):
    return tuple(rng.randrange(-2,3) for _ in range(n))

def shell(m,n,g):
    # Path evaluation (outermost edge first), with genuinely noncommuting labels.
    actions=[]
    first=[]
    last=[]
    for _ in range(g):
        if rng.randrange(2):
            left,right=mat(m),eye(n)
        else:
            left,right=eye(m),mat(n)
        actions.append(pair(left,right))
        first.append(left)
        last.append(right)
    p=split(prod1(actions,m+n),m)
    raw=prod1(first,m),prod1(last[::-1],n)
    assert p==raw
    return p,first,last

path_controls=fork_controls=0
for _ in range(180):
    a,b,c,d=tuple(rng.randrange(2,5) for _ in range(4))
    center=[mat(a),mat(b),mat(c),mat(d)]
    (l,r),ls,rs=shell(a,d,rng.randrange(9))
    (ll,lr),lls,lrs=shell(a,b,rng.randrange(9))
    (rl,rr),rls,rrs=shell(c,d,rng.randrange(9))
    # 3-marker skeleton: an outer spine and a first fork,
    # with a fixed middle marker between the children (one extra fixed fork).
    # Reference phase words concatenate individually listed sibling factors.
    expected=[
        prod1(ls+lls+[center[0]],a),
        prod1([center[1]]+lrs[::-1],b),
        prod1(rls+[center[2]],c),
        prod1([center[3]]+rrs[::-1]+rs[::-1],d)
    ]
    result=[mul(l,mul(ll,center[0])),
            mul(center[1],lr),
            mul(rl,center[2]),
            mul(mul(center[3],rr),r)]
    assert expected==result
    path_controls+=3
    fork_controls+=1

def c2(a):
    indices=list(combinations(range(len(a)),2))
    return tuple(tuple(a[i][s]*a[j][t]-a[i][t]*a[j][s]
                       for s,t in indices) for i,j in indices)

rank_controls=zero_controls=wedge_controls=0
for n in (2,3,4,5):
    for _ in range(170):
        p,q,u,v=(vec(n) for _ in range(4))
        x,y=units(n),units(n)
        factors=[mat(n) for j in range(rng.randrange(6))]
        if rng.randrange(8)==0:
            factors.append(scale(eye(n),0))
        w=prod1(factors,n)
        raw=prod1([x,outer(p,q)]+factors+[outer(u,v),y],n)
        t=mul((q,),mul(w,transpose((u,))))[0][0]
        target=scale(mul(mul(x,outer(p,v)),y),t)
        assert target==raw
        rank_controls+=1
        zero_controls+=int(not any(a for row in raw for a in row))
        assert c2(mul(w,x))==mul(c2(w),c2(x))
        assert not any(a for row in c2(outer(p,q)) for a in row)
        wedge_controls+=1

a=((2,0),(0,1))
c=scale(eye(2),2)
s=((0,1),(0,1))
slope=set()
for i in range(16):
    out=prod1([a]*i+[s]+[c]*i+[s],2)
    assert out==((0,4**i),(0,2**i))
    x,y=out[0][1],out[1][1]
    assert x==y*y and (2*x)!=(2*y)**2
    assert x%y==0
    slope.add(x//y)
assert len(slope)==16

print("Paired path products / mixed boundary fork controls:",path_controls,fork_controls)
print("Rank-one barriers / exact zero outputs / exterior products / distinct parabola radii:",
      rank_controls,zero_controls,wedge_controls,len(slope))
