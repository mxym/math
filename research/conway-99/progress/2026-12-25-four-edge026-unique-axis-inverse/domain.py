"""Domain of integer column inequalities for the two-axis square-core theorem."""
from itertools import permutations,combinations,product
from collections import Counter
R=range(4)
cells=[(b,i,j) for b in range(2) for i in R for j in R if i!=j]
maps=[]
for p,f,t0,t1 in product(permutations(R),range(2),range(2),range(2)):
    M=[]
    for b,i,j in cells:
        t=t1 if b else t0
        M.append(cells.index((b^f,p[j if t else i],p[i if t else j])))
    maps.append(M)
seen=set();states=[]
for hole in combinations(range(24),4):
    H=sum(1<<i for i in hole)
    if H in seen:continue
    U={sum(1<<M[a] for a in hole) for M in maps};seen.update(U);states.append((hole,len(U)))
assert len(states)==97 and len(seen)==10626
hstar=(0,4,8,9)
def base(hole):
    A=[0]*16
    def edge(a,b):A[a]|=1<<b;A[b]|=1<<a
    for p,q in [(0,1),(0,2),(1,3),(2,3)]:
        for i in R:edge(p*4+i,q*4+i)
    for k,(p,i,j) in enumerate(cells):
        if k not in hole:edge(4*p+i,4*(3-p)+j)
    return A
S=tuple(tuple(1 if not ((g>>a)&1) else -1 for g in R for i in R)for a in range(2))
def model(hole,mu,anchors=(),edges=(),hit=False):
    E=base(hole)
    if sum(a.bit_count()**2 for a in E)>330:return 'degree'
    A=E.copy()+[0]*len(anchors);l=len(A)
    def edge(i,j):A[i]|=1<<j;A[j]|=1<<i
    for n,(q,a,b) in enumerate(anchors):
        for i in q:edge(16+n,i)
    for i,j in edges:edge(16+i,16+j)
    W=[s+tuple(f[t+1] for f in anchors)for t,s in enumerate(S)]
    pairs=list(combinations(range(l),2))
    C={(i,j):2-(A[i]>>j&1)-(A[i]&A[j]).bit_count() for i,j in pairs}
    if min(C.values())<0:return 'pair'
    pidx={ij:1+l+i for i,ij in enumerate(pairs)};fidx=1+l+len(pairs)
    b=[99-l]+[14-z.bit_count()for z in A]+[C[k]for k in pairs]
    b += [5-s[16:].count(v)for s in W for v in (1,-1)]
    b += [-4*s[i]-sum(s[j]for j in range(l)if A[i]>>j&1)for s in W for i in range(l)]
    if hit:b.append(1)
    cols=[]
    def add(K):
        mask=sum(1<<i for i in K); pairsK=list(combinations(K,2))
        if any(not C[k] for k in pairsK):return
        if any((mask&A[i]).bit_count()>1 for i in K):return
        Edges=[(i,j)for i,j in pairsK if j<16 and (A[i]>>j&1)]
        signs=[]
        for s in W:
            p=sum(s[i]>0 for i in K);n=sum(s[i]<0 for i in K)
            cap=sum(s[i]==s[j] for i,j in Edges)
            opt=[]
            if not cap and max(p,n)<=3:opt.append(0)
            if cap<=1:
                if not p and n<=4 and (cap or 1 not in s[16:]):opt.append(1)
                if not n and p<=4 and (cap or -1 not in s[16:]):opt.append(-1)
            signs.append(opt)
        basic=[(0,1)]+[(1+i,1)for i in K]+[(pidx[z],1) for z in pairsK]
        w=sum(i<16 for i in K)
        for v1,v2 in product(*signs):
            if mu*v1*v2<0:continue
            col=basic.copy()
            for t,v in enumerate((v1,v2)):
                if v:col.extend([(fidx+2*t+int(v<0),1)]+[(fidx+4+l*t+i,v)for i in K])
            if hit and v1*v2 and w>=3:col.append((len(b)-1,1))
            cols.append(col)
    tails=[tuple(i for i in range(16,l) if y>>(i-16)&1)for y in range(1<<(l-16))]
    for w in range(5):
        for k in combinations(range(16),w):
            for ext in tails:add(k+ext)
    if hit:cols.append([(len(b)-1,-1)]) # shared high-root count minus a nonnegative slack equals one.
    return b,cols

def cases():
    for n,(hole,_) in enumerate(states):
        for mu in (1,-1):yield 'B:%02d:%+d'%(n,mu),(hole,mu,(),(),True)
    # The forced common high free root, after a square automorphism, sees 3 or 4 A sites.
    yield 'T3',(hstar,1,[(tuple(range(3)),-1,-1)],(),False)
    A4=(tuple(R),-1,-1)
    # The remaining positive roots see only D. Use all cyclic mask orbits; no intersection/union assumption.
    def orbc(q):return min(q[i:]+q[:i] for i in R)
    for q in product(range(2),repeat=4):
        if q!=orbc(q):continue
        D=tuple(12+i for i,x in enumerate(q)if x)
        yield 'J'+''.join(map(str,q)),(hstar,1,[A4,(D,1,1)],(),False)
    for q in product(range(4),repeat=4):
        if q!=orbc(q):continue
        L=tuple(12+i for i,x in enumerate(q)if x&1);Q=tuple(12+i for i,x in enumerate(q)if x&2)
        for e in range(2):
            yield 'D'+''.join(map(str,q))+str(e),(hstar,1,[A4,(L,1,0),(Q,0,1)],[(1,2)]if e else [],False)
