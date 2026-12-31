"""Exact old-core and exterior-station Gram tests for a signed six-axis pattern."""
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
import json
if not __debug__:
    raise RuntimeError("enable assertions")

# Centre-to-satellite products +4,+4,+4,+4,+1. Remaining signed products:
G = ((14,-1,1,-1,1),(-1,14,-1,1,-4),(1,-1,14,-1,-1),
     (-1,1,-1,14,-1),(1,-4,-1,-1,14))
V=range(14)
E=range(7)
H=range(7,14)
I=range(5)
PAIRS=tuple(combinations(I,2))
A=[[int((i<7)!=(j<7) and ((i%7+1)&(j%7+1)).bit_count()%2) for j in V] for i in V]
F=range(4)  # positive, negative, blind, bright
DEG=((0,4,0,10),(4,0,0,10),(0,0,0,14),(1,1,3,9))
TYPES=[()]+list(product(E,H))
REQUIRED=[15]+[2-A[i][j] for i,j in TYPES[1:]]
assert sum(REQUIRED)==85
SIG=(1,-1,0,0)
MIN=(-4+9,-4+9,14,-4)
PLUS=(540,540,-252,-54)

def mask(s):
    return sum(1<<v for v in s)

def squares():
    a=[]
    for p,q in product(combinations(E,2),combinations(H,2)):
        if not all(A[i][j] for i,j in product(p,q)):continue
        t=set(p+q)
        b=[{i,j} for i,j in product(E,H) if not {i,j}&t and
            not any(A[x][y] for x,y in product((i,j),t|{i,j}))]
        assert len(b)==1
        a.append((t,b[0]))
    assert len(a)==21
    return a

def chart():
    q=squares()
    good=set()
    for u,v in permutations(range(21),2):
        s,w=q[u]; t,b=q[v]
        if len(s&t)>1:continue
        for g in (-1,1):
            if s&t and g<0:continue
            if any(all((1 if k<7 else -1)==r for k in s&(t|b))
                   and all((1 if k<7 else -1)==r*g for k in t&(s|w)) for r in (-1,1)):
                good.add((u,v,g))
    orders={z for z in permutations(range(21),4) if
            all((z[i],z[j],G[i][j]) in good for i,j in combinations(F,2))}
    rep=max(orders)
    orbit=set()
    for a,b,c in permutations(range(1,8),3):
        u=[(a if k&1 else 0)^(b if k&2 else 0)^(c if k&4 else 0) for k in range(1,8)]
        if 0 in u:continue
        m=[x-1 for x in u]
        m.extend(next(j for j in H if all(A[i][t]==A[m[i]][j] for i in E)) for t in H)
        for rev in (0,7):
            p=[(v+rev)%14 for v in m]
            assert sorted(p)==list(V) and all(A[p[i]][p[j]]==A[i][j] for i,j in product(V,V))
            def place(S):return {p[i] for i in S}
            orbit.add(tuple(q.index(tuple(map(place,q[k]))) for k in rep))
    assert orbit==orders and len(orbit)==168 and rep==(20,12,4,7)
    return [q[k] for k in rep]

def quota(g,r):
    # Counts of pairs of flags, in the order POS,NEG,BLIND,BRIGHT.
    z=[[0]*4 for _ in F]
    if abs(g)==1:
        x,y=int(r<0),int(g*r<0)
        z[x][y]=1
        z[x][2]=z[2][y]=z[2][2]=3
    else:
        assert abs(g)==4 and r==0
        z[0][int(g<0)]=z[1][int(g>0)]=2
        z[0][2]=z[1][2]=z[2][0]=z[2][1]=1
        z[2][2]=5
    for j,k in enumerate((7,7,15)):
        z[j][3]=k-sum(z[j])
        z[3][j]=k-sum(row[j] for row in z)
    z[3][3]=70-sum(z[3])
    return z

def flags(s,w):
    return tuple(int(i>=7) if i in s else 2 if i in w else 3 for i in V)

def choices(rows,i,j):
    for r in ((-1,1) if abs(G[i][j])==1 else (0,)):
        a=quota(G[i][j],r)
        for x,y in zip(rows[i],rows[j]):a[x][y]-=1
        if min(map(min,a))>=0:yield r

def psd(A):
    # Rows of A are lower triangular. The trailing block is a positive
    # multiple of its Schur complement; a zero pivot requires a zero column.
    A=[row.copy() for row in A]
    prev=1
    for k in range(len(A)):
        d=A[k][k]
        if d<0:return False
        if not d:
            if any(row[k] for row in A[k+1:]):return False
            continue
        for i in range(k+1,len(A)):
            row=A[i];v=row[k]
            for j in range(k+1,i+1):
                row[j],rem=divmod(d*row[j]-v*A[j][k],prev)
                assert rem==0
        prev=d
    return True

def gram(rows,rs):
    R=[[0]*5 for _ in I]
    for (i,j),r in zip(PAIRS,rs):R[i][j]=r;R[j][i]=G[i][j]*r
    p=[];q=[]
    for i in V:
        k=[27*int(i==j)+1-9*A[i][j] for j in range(i+1)]
        p.append([63*t for t in k])
        q.append([693*(693*int(i==j)-7-11*t) for j,t in enumerate(k)])
    for i in I:p.append([63*SIG[v] for v in rows[i]]+list(G[i][:i+1]))
    for i in I:
        k=[{1:7,4:16,14:70}[abs(g)] for g in G[i][:i+1]]
        p.append([63*MIN[v] for v in rows[i]]+[63*R[j][i] for j in I]+[63*t for t in k])
        q.append([693*PLUS[v] for v in rows[i]]+
                 [480249*abs(G[i][j])-950796-7623*t for j,t in enumerate(k)])
    return p,q

def fronts():
    old=chart()
    for p in V:
        for w in combinations([u for u in V if u!=p and (u<7)==(p<7)],3):
            labels=old+[({p},set(w))]
            rows=[flags(*f) for f in labels]
            for rs in product(*(choices(rows,i,j)for i,j in PAIRS)):
                P,Q=gram(rows,rs)
                if psd(Q) and psd(P):
                    yield (p,mask(w),*rs),rows,rs,P,Q

def borders(A):
    # Extend an old Gram matrix by one row. Scale the extra vector by
    # 63 (respectively 693) to keep its row and diagonal integral.
    n=len(A)
    Z=[row.copy() for row in A]
    U=[[int(i==j) for j in range(n)] for i in range(n)]
    prev=1
    pivots=[]
    for k in range(n):
        d=Z[k][k]
        assert d>=0
        pivots.append((prev,d,tuple((j,t)for j,t in enumerate(U[k])if t)))
        if not d:
            assert all(row[k]==0 for row in Z[k+1:])
            continue
        for i in range(k+1,n):
            v=Z[i][k]
            for j in range(k+1,i+1):
                Z[i][j],rem=divmod(d*Z[i][j]-v*Z[j][k],prev)
                assert not rem
            for j in range(n):
                U[i][j],rem=divmod(d*U[i][j]-v*U[k][j],prev)
                assert not rem
        prev=d
    return pivots

def permits(pivots,row,diag):
    for a,d,coef in pivots:
        x=sum(row[j]*t for j,t in coef)
        if not d:
            if x:return False
        else:
            diag,rem=divmod(d*diag-x*x,a)
            assert rem==0
            if diag<0:return False
    return True

def demands(rows,rs):
    out=list(REQUIRED)
    for (i,j),r in zip(PAIRS,rs):
        counts=quota(G[i][j],r)
        for t,u in zip(rows[i],rows[j]):counts[t][u]-=1
        out.extend(v for row in counts for v in row)
    for t in V:
        for i in I:
            out.extend(DEG[rows[i][t]][c]-sum(A[t][v]for v in V if rows[i][v]==c) for c in F)
    assert len(out)==490 and min(out)>=0
    return out

def verify(rows,rs,P,Q,weights,claimed):
    b=demands(rows,rs)
    u=[0]*490
    for i,v in weights:
        assert 0<=i<len(u) and type(v)==int and not u[i]
        u[i]=v
    val=sum(s*t for s,t in zip(u,b))
    assert val==claimed and val<0
    pm,qm=borders(P),borders(Q)
    B=[]
    for flags in product(F,repeat=5):
        cells=[50+16*k+4*flags[i]+flags[j] for k,(i,j)in enumerate(PAIRS)]
        if all(b[j] for j in cells):B.append((flags,sum(u[j]for j in cells)))
    ntested=0
    for l,T in enumerate(TYPES):
        items=[]
        for i in I:items.append(Counter(rows[i][t] for t in T))
        for flags,cost in B:
            # At the proposed vertex the named neighbours already use
            # these entries of the corresponding four-class degree row.
            if any(any(DEG[c][a]<n for a,n in items[i].items()) for i,c in enumerate(flags)):continue
            idx=[210+20*t+4*i+c for t in T for i,c in enumerate(flags)]
            if any(not b[j] for j in idx):continue
            if cost+u[l]+sum(u[j]for j in idx)>=0:continue
            ntested+=1
            p=[63*(1-9*(t in T))for t in V]+[63*SIG[c]for c in flags]+[63*MIN[c]for c in flags]
            q=[693*(-18+99*(t in T))for t in V]+[693*PLUS[c]for c in flags]
            assert not permits(pm,p,63*28) or not permits(qm,q,693*378),(l,T,flags,val)
    return ntested

if __name__=='__main__':
    data=json.loads(Path(__file__).with_name("prices.json").read_text())
    costs={tuple(k):(c,p)for k,c,p in data}
    assert len(costs)==len(data)==16
    tot=0
    for key,rows,rs,P,Q in fronts():
        c,p=costs.pop(key)
        n=verify(rows,rs,P,Q,p,c)
        print('trace',key[:2],'price',c,'terms',len(p),'negative tests',n,flush=True)
        tot+=n
    assert not costs
    print('PASS: signed six-axis obstruction; 16 traces; negative tests',tot)

