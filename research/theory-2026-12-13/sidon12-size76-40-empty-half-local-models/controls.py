from itertools import combinations,product
from collections import Counter
from functools import reduce
from operator import xor
def dot(x,y):return (x&y).bit_count()&1
def X(S):return reduce(xor,S,0)
def M(Y,t):return X(x for x in Y if dot(t,x))
def models():
    yield [2*d+4*x+8*y+x*y for d,x,y in product(range(2),repeat=3)]+[32,33,48,49]
    yield [1,2,3,4,5,6,7,8,16,24,32,32]
    yield [0,1,2,3,4,5,8,9,16,16,32,32]
def evalrow(Y,f):
    return [sum(1-2*(dot(x,t)^((f>>j)&1)) for j,x in enumerate(Y))for t in range(64)]
def check12():
    stored=[
       [15,9,10,12,7,1,2,4,8,8,0,0],
       [14,13,11,7,1,2,4,8,8,8,0,0],
       [7,7,1,1,2,2,4,4,8,8,0,0]
    ]
    for rho,Y in enumerate(models()):
        N=sorted({M(Y,t)for t in range(64)})
        assert X(Y)==0 and len(N)==4
        pairs=[(i,j)for i,j in combinations(range(12),2)if Y[i]==Y[j]]
        assert len(pairs)==rho
        C={w for w in range(4096)if not w.bit_count()%2 and not X(y for j,y in enumerate(Y)if w>>j&1)}
        V=stored[rho]
        G={sum((b^dot(x,t))<<j for j,x in enumerate(V))for b,t in product(range(2),range(16))}
        assert C==G and len(G)==32
        assert all(not dot(u,v)for u,v in product(C,C))
        idx=Counter();ex=None
        for f in range(2048):
            if f.bit_count()%2:continue
            v=evalrow(Y,f)
            A=[t for t in range(64)if abs(v[t])==4]
            H=[t for t in range(64)if abs(v[t])==8]
            alpha=X(x for j,x in enumerate(V)if f>>j&1)
            ok=max(map(abs,v))<=8 and len(A)==16
            assert ok==(alpha==8)
            if not ok:continue
            assert all(((f>>i)^(f>>j))&1 for i,j in pairs)
            assert len(H)==8-2*rho
            assert all(dot(t^A[0],x)==0 for x in N for t in A)
            vals=tuple(sorted(sum(dot(t^A[0],x)==0 for t in H)for x in N[1:]))
            assert vals==[(2,2,4),(2,2,2),(0,0,4)][rho]
            idx[tuple(A)]+=1
            if ex is None:ex=(f,H,[(x,dot(x,A[0]),sum(dot(t^A[0],x)==0 for t in H))for x in N[1:]])
        assert sorted(idx.values())==[16]*4
        print('rho',rho,'N',N,'signs per g',sorted(idx.values()),'sample f,H,(T,e,h1)',ex)
def checksmall():
    tests=[
       [0,1,2,3],[0,0,1,1],list(range(8)),[0,1,2,3,4,5,8,9],
       [0,1,2,3,4,4,5,5],[0,1,2,3,4,4,8,8]
    ]
    for Y in tests:
        assert not X(Y)
        N=sorted({M(Y,t)for t in range(64)})
        pair=[(i,j)for i,j in combinations(range(len(Y)),2)if Y[i]==Y[j]]
        out=Counter()
        for f in range(1<<(len(Y)-1)):
            if f.bit_count()%2:continue
            v=evalrow(Y,f)
            A=[t for t in range(64)if abs(v[t])==4]
            H=[t for t in range(64)if abs(v[t])==8]
            if not any(all(dot(t,x)==e for t in A)for x in range(1,64)for e in (0,1)):continue
            m=sum(1-2*(((f>>i)^(f>>j))&1)for i,j in pair)
            assert len(A)+4*len(H)==4*len(Y)+8*m
            if len(N)==4:
                assert len(A)==16
                vals=tuple(sorted(sum(dot(t^A[0],x)==0 for t in H)for x in N[1:]))
                assert vals in ((0,0,0),(0,0,4),(0,0,8))
            else:assert len(N)==1 and len(A) in (0,32)
            out[len(A),len(H),m]+=1
        print('short',Y,'N',N,'(weight,high,m) / signs',sorted(out.items()))
check12()
checksmall()
