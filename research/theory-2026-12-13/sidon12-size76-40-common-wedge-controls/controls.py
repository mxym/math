from collections import Counter
from functools import reduce
from itertools import combinations
from operator import xor

def F(X,t):
    return sum(1-2*((x&t).bit_count()&1)for x in X)
def band(X):
    v=[F(X,t)for t in range(256)]
    return v,[t for t in range(1,256)if abs(v[t])==8]
def dirs(A):
    return Counter(x^y for x,y in combinations(A,2))
def cap(A):
    return max(dirs(A).values())<=2
def rank(X):
    piv={}
    for x in X:
        while x:
            i=x.bit_length()-1
            if i in piv:x^=piv[i]
            else:
                piv[i]=x
                break
    return len(piv)
def project(u,v):
    basis=[u,v]
    for x in [1<<i for i in range(8)]:
        if rank(basis+[x])>len(basis):basis.append(x)
    A={0:0}
    for j,x in enumerate(basis):
        A.update({x^y:z+(1<<j)for y,z in A.items()})
    assert len(A)==256
    return [A[x]>>2 for x in range(256)]
def tensor(X,T):
    return [reduce(xor,(T[x] for x in X if T[x]>>i&1),0)for i in range(6)]
def wedge(F,G):
    res=0
    for a,b,c,d in combinations(range(6),4):
        q=0
        for i,j in combinations([a,b,c,d],2):
            k,l=sorted({a,b,c,d}-{i,j})
            q^=(F[i]>>j)&(G[k]>>l)&1
        res=2*res+q
    return res
def verify(P,I,J,u,v,diag):
    assert all(not reduce(xor,A)for A in (P,I,J))
    T=P+[x+256 for x in I]+[x+256*(2 if diag else 3)for x in J]
    assert cap(T)
    pi=project(u,v)
    for S in (P,I,J):assert len({pi[x]for x in S})==len(S)
    X,H=band(P)
    Y,K=band(I)
    Z,L=band(J)
    assert all(abs(X[t])+abs(Y[t])<=8 for t in range(1,256))
    for t in range(1,256):
        assert abs(Z[t])+abs((X if diag else Y)[t])<=8
    U,V,A,B=(I,J,K,L)if diag else(P,J,H,L)
    for R,Q in [(U,B),(V,A)]:
        assert all(abs(F(R,t))==4*((u&t).bit_count()%2)*((v&t).bit_count()%2)for t in Q)
    M=tensor(P+I,pi)
    N=tensor((P if diag else I)+J,pi)
    return rank(M),rank(N),wedge(M,N),M,N

P=[195,204,240,1,2,4,8,16,32,64,128,0]
I=[0,5,91,98,155,188,237,246]
for J,diag,pairs in [([0,24,102,143,38,49,187,93],True,[(11,133),(26,207)]),([0,56,22,231,66,82,174,119],False,[(11,191)]),([0,44,137,91,151,175,96,166],False,[(82,85)])]:
    print('J',J)
    for u,v in pairs:
        r,s,w,M,N=verify(P,I,J,u,v,diag)
        assert (r,s,w)=={(11,133):(4,4,27258),(26,207):(4,2,0),
                         (11,191):(2,4,0),(82,85):(4,4,4773)}[u,v]
        print('diagonal' if diag else 'adjacent',u,v,r,s,w,M,N)

# Brute force on the 15 alternating entries, without using the case formulas to filter.
edges=list(combinations(range(6),2))
def mat(x):
    rows=[0]*6
    for k,(i,j)in enumerate(edges):
        if x>>k&1:
            rows[i]|=1<<j
            rows[j]|=1<<i
    return rows
for r in (0,2,4,6):
    f=mat(sum(1<<edges.index((i,i+1))for i in range(0,r,2)))
    size=0
    for k in range(1<<15):
        b=mat(k)
        if r==0:
            expect=True
        elif r==2:
            expect=all(x<4 for x in b[2:])
        elif r==4:
            expect=b[4]==b[5]==0 and ((b[0]>>1)^(b[2]>>3))&1==0
        else:
            expect=k==0 or b==f
        assert (wedge(f,b)==0)==expect
        size+=expect
    print('kernel',r,size)


