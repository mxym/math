from fractions import Fraction as F
from functools import lru_cache

def arrays(k,m):
    n=k*m+1
    a=F(1,k*m)
    return tuple(tuple((a if j<n-1 else 0) if i==n-1 else
                       (a if j==n-1 else (1-a)/m if j//m==i//m else 0)
                       for j in range(n)) for i in range(n))

def mm(A,B):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*B)) for row in A)
def norm(A): return max(sum(map(abs,row)) for row in A)
def diff(A,B): return tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(A,B))

def partitions(n):
    if n==0:
        yield ()
    else:
        f=1<<(n-1)
        for P in partitions(n-1):
            yield P+(f,)
            for j in range(len(P)):
                yield P[:j]+(P[j]|f,)+P[j+1:]

partitions_checked=rows=0
for k,m in ((2,2),(2,3),(3,2),(4,2)):
    n=k*m+1
    o=1<<(n-1)
    a=F(1,k*m)
    P=arrays(k,m)
    assert P==tuple(zip(*P))
    D=diff(mm(P,P),P)
    assert norm(D)==2*a and sum(map(abs,D[-1]))==2*a
    assert all(sum(map(abs,r))==2*a*(1-F(1,k)) for r in D[:-1])
    A=((1<<m)-1)
    M=[A<<(j*m) for j in range(k)]
    @lru_cache(None)
    def data(B):
        size=B.bit_count()
        out=[]
        for j in range(k):
            ct=(B&M[j]).bit_count()
            if ct:
                b=min((1-a)/m,F(1,size))*ct
                if B&o: b+=min(a,F(1,size))
                out.append((ct,2*(1-b)))
        if B&o:
            out.append((1,2*(1-(size-1)*min(a,F(1,size)))))
        return out
    sup_min=F(2)
    w1_min=F(2)
    w2sq_min=F(4)
    bnd=max(min(F(l,k),F(1,l)+a) for l in range(1,k+1))
    for parts in partitions(n):
        pairs=[w for B in parts for w in data(B)]
        assert sum(ct for ct,e in pairs)==n
        mx=max(e for ct,e in pairs)
        w1=sum(ct*e for ct,e in pairs)/n
        w2sq=sum(ct*e*e for ct,e in pairs)/n
        assert mx>=2*(1-bnd)
        if k==2:
            assert mx>=1-2*a and w1>=(1-2*a)/n and w2sq>=(1-2*a)**2/n
        sup_min=min(mx,sup_min)
        w1_min=min(w1,w1_min)
        w2sq_min=min(w2sq,w2sq_min)
        partitions_checked+=1
        rows+=n
    assert sup_min>=2*(1-bnd)
    assert w1_min<=4*a
    print('Bridge k,m / exact min row-sup / exact min weighted L1 / L2 squared:',
          k,m,str(sup_min),str(w1_min),str(w2sq_min))
print('Set partitions / row witnesses:',partitions_checked,rows)

# Groups of unbounded count, without allocating any large matrix.
for h in range(3,33):
    k=h*h; m=2*h+1
    a=F(1,k*m)
    L=max(min(F(j,k),F(1,j)+a) for j in range(1,k+1))
    assert L<=F(1,h)+a and 2*a<F(1,h*h)
print('Diverging symmetric near-idempotents / exact formal L-infinity lower bounds:',30)
