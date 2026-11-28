"""Four-H eigenstate gap and two-H local overlap: purely rational replay."""
from fractions import Fraction as F
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("run without python -O")

def inertia(M):
    A=[list(map(F,row)) for row in M]
    assert all(A[i][j]==A[j][i] for i in range(len(A)) for j in range(len(A)))
    pos=neg=0
    while A:
        n=len(A)
        k=next((i for i in range(n) if A[i][i]),None)
        if k is None:
            e=next(((i,j) for i in range(n) for j in range(i+1,n) if A[i][j]),None)
            if e is None:
                return pos,neg,n
            i,j=e
            b=A[i][j]
            inds=[k for k in range(n) if k not in e]
            A=[[A[k][l]-(A[k][i]*A[j][l]+A[k][j]*A[i][l])/b
                for l in inds] for k in inds]
            pos+=1
            neg+=1
        else:
            a=A[k][k]
            pos+=a>0
            neg+=a<0
            inds=[i for i in range(n) if i!=k]
            A=[[A[i][j]-A[i][k]*A[k][j]/a for j in inds] for i in inds]
    return pos,neg,0

def gram(B,n):
    return [[sum(row[i]*row[j] for row in B) for j in range(n)] for i in range(n)]

def sign_at(q,G):
    todo=set(range(len(G)))
    p=n=z=0
    while todo:
        i=todo.pop()
        S=[i]
        for k in S:
            nxt=[j for j in todo if G[k][j]]
            S.extend(nxt)
            todo.difference_update(nxt)
        a,b,c=inertia([[G[j][k]-q*(j==k) for k in S] for j in S])
        p+=a
        n+=b
        z+=c
    return p,n,z

def in_window(G,lo,hi):
    lo_pos,_,_=sign_at(lo,G)
    hi_pos,_,hi_zero=sign_at(hi,G)
    return lo_pos-hi_pos-hi_zero

def make(T,b,trans,first,last):
    L=[(t,z,c) for t in range(T+1) for z in range(b) for c in range(4)]
    R=L[:]
    colors=[{} for _ in range(4)]
    def add(a,b,c):
        assert a not in colors[c] and b not in colors[c]
        colors[c][a]=b
        colors[c][b]=a
    for t in range(T+1):
        for z in range(b):
            li=t==0 and z in first
            ri=t==T and z in last
            for c,d in product(range(4),repeat=2):
                if li:
                    allow=c==0 and d!=0
                elif ri:
                    allow=d==0 and c!=0
                else:
                    allow=c!=0 or d!=0
                if allow:
                    add((0,t,z,c),(1,t,z,d),(c+d)%4)
            if t<T:
                add((0,t,z,0),(1,t+1,trans[t][z],0),0)
    def local(color,a):
        side,t,z,c=a
        if color==0:
            if c==0 and not side and t<T:
                return (1,t+1,trans[t][z],0)
            if c==0 and side and t>0:
                return (0,t-1,trans[t-1].index(z),0)
            # Ordinary local edges of color 0 are the spare-spare pairs.
        li=t==0 and z in first
        ri=t==T and z in last
        d=(color-c)%4
        if (li and ((not side and c==0 and d!=0) or (side and c!=0 and d==0))
             or ri and ((not side and c!=0 and d==0) or (side and c==0 and d!=0))
             or not li and not ri and (c!=0 or d!=0)):
            return (1-side,t,z,d)
        return a
    B=[[0]*len(L) for _ in R]
    idx={x:i for i,x in enumerate(R)}
    for i,x in enumerate(L):
        a=(0,*x)
        for c in range(4):
            dest=local(c,a)
            assert dest==colors[c].get(a,a) and local(c,dest)==a
            if dest[0]:
                # Both projected H output bits zero: H path sign is +.
                B[idx[dest[1:]]][i]+=1
    assert all(sum(row)<=4 and set(row)<={0,1} for row in B)
    assert all(sum(row[i] for row in B)<=4 for i in range(len(L)))
    G=gram(B,len(L))
    high=sign_at(12,G)
    ordinary=(T+1)*b-len(first)-len(last)
    assert high[0]==ordinary and high[2]==0
    dub=0
    for a in first:
        for p in trans:
            a=p[a]
        dub+=a in last
    low=sign_at(4,G)
    assert (low[0]>ordinary)==(dub>0)
    if dub==0:
        assert low[0]==ordinary
    return low[0]-ordinary

def mat_window_from_scaled(S,inds,ds):
    Q=[[ds[i]*sum(S[i][k]*S[k][j] for k in range(len(S))) for j in inds] for i in inds]
    # This is a congruence on one side of the squared dilation.
    lower=inertia([[a-1*ds[inds[i]]*(i==j) for j,a in enumerate(row)] for i,row in enumerate(Q)])
    upper=inertia([[a-3*ds[inds[i]]*(i==j) for j,a in enumerate(row)] for i,row in enumerate(Q)])
    return lower[0]-upper[0]-upper[2]

def pair_tiles(r,n):
    perm=r.sample(range(n),n)
    return [tuple(perm[i:i+2]) for i in range(0,n,2)]

def rank_bases(pairs,choice):
    out=[]
    for a,b in pairs:
        if a in choice and b in choice:
            out.extend((({a:1},True),({b:1},True)))
        elif a in choice or b in choice:
            out.append(({a:1,b:1 if a in choice else -1},False))
    return out

def hnum(pairs,n):
    U=[[0]*n for _ in range(n)]
    for a,b in pairs:
        U[a][a]=U[a][b]=U[b][a]=1
        U[b][b]=-1
    return U

def overlap_test(r,n):
    p,q=pair_tiles(r,n),pair_tiles(r,n)
    s={j for j in range(n) if r.randrange(2)}
    o={j for j in range(n) if r.randrange(2)}
    H1,H2=hnum(p,n),hnum(q,n)
    B=[[sum(H2[j][k]*H1[k][i] for k in range(n)) for i in sorted(s)] for j in sorted(o)]
    goal=in_window(gram(B,len(s)),1,3)
    a,b=rank_bases(p,s),rank_bases(q,o)
    S=[[0]*(len(a)+len(b)) for _ in range(len(a)+len(b))]
    ds=[2 if single else 1 for v,single in a+b]
    for i,(v,vs) in enumerate(a):
        for j,(w,ws) in enumerate(b,len(a)):
            k=sum(v[x]*w[x] for x in v.keys() & w.keys())
            if vs==ws:
                S[i][j]=S[j][i]=k*(2 if vs else 1)
            elif vs:
                S[i][j],S[j][i]=k,2*k
            else:
                S[i][j],S[j][i]=2*k,k
    assert max((sum(v!=0 for v in row) for row in S),default=0)<=2
    assert mat_window_from_scaled(S,list(range(len(a))),ds)==goal

def long_test(n,l,r,cycle=False,twist=1):
    assert n>=21
    assert not cycle or (n%2==0 and not l and not r)
    S=[[0]*n for _ in range(n)]
    ds=[1]*n
    for i in range(n-1):
        S[i][i+1]=S[i+1][i]=1
    if l:
        S[1][0]=2
        ds[0]=2
    if r:
        S[n-2][n-1]=2
        ds[-1]=2
    if cycle:
        S[-1][0]=S[0][-1]=twist
    assert mat_window_from_scaled(S,list(range(0,n,2)),ds)>0

for T in range(3,15):
    for l,r in product((False,True),repeat=2):
        assert make(T,1,[(0,)]*T,{0} if l else set(),{0} if r else set())==int(l and r)
rng=Random(472919)
for i in range(24):
    T,b=3+(i%2)*4,2+i%2
    tr=[tuple(rng.sample(range(b),b)) for _ in range(T)]
    make(T,b,tr,{rng.randrange(b)},{z for z in range(b) if rng.randrange(2)})
for i in range(128):
    overlap_test(rng,2+2*(i%11))
for n in range(21,37):
    for l,r in product((False,True),repeat=2):
        long_test(n,l,r)
    if n%2==0:
        for t in (-1,1):
            long_test(n,False,False,True,t)
print("PASS 48 decorated paths, 24 permutation clocks, 128 exact two-H overlaps and 80 long path/cycle cases")
