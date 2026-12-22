"""Exact real-profile obstruction to the twelve-edge 333 ring. Python 3 standard library."""
from itertools import combinations,permutations,product
from math import gcd
from functools import reduce

def make(high):
    # Physical field indices 0..2 are Z; 3..5 W; 6..8 Y.
    edges=[(i,j) for i in range(3) for j in range(3,9) if i!=j%3]
    elbows=set()
    for i,j in permutations(range(3),2):
        k=3-i-j
        for a in (3,6):
            elbows.add((a+i,*sorted((j,k))))
            for b in (3,6): elbows.add((i,*sorted((a+j,b+k))))
    elbows=sorted(elbows)
    def signed(v):
        f=[v[3+i]+v[6+i]-v[(i+1)%3]-v[(i+2)%3] for i in range(3-int(high))]
        if high:f.append(v[5]-v[8])
        return f
    masks=[v for v in product(range(2),repeat=9) if all(1-v[j]*v[k] or v[i] for i,j,k in elbows)
           and all(abs(x)<=1 for x in signed(v))]
    N=len(masks); ix={m:i for i,m in enumerate(masks)}
    def poss(a,b):
        return all(not(a[i]==b[i] and a[j]==b[j] and a[i]!=a[j]) for i,j in edges) and all(s*t<=0 for s,t in zip(signed(a),signed(b)))
    pairs=[(i,j) for i in range(N) for j in range(i,N) if poss(masks[i],masks[j])]
    ip={p:N+i for i,p in enumerate(pairs)}
    maps=[]
    for p in permutations(range(3)):
        if high and p[2]!=2:continue
        for flip in product(range(2),repeat=3):
            g=tuple(p)+tuple(3+p[i]+3*flip[i] for i in range(3))+tuple(3+p[i]+3*(1-flip[i]) for i in range(3))
            maps.append([ix[tuple(m[j] for j in g)] for m in masks])
    rep=[min(p[i] for p in maps) for i in range(N)]+[min(ip[tuple(sorted((p[i],p[j])))] for p in maps) for i,j in pairs]
    pos={k:i for i,k in enumerate(sorted(set(rep)))}; col=[pos[x] for x in rep]
    size=len(pos); seen=set(); eq=[]; le=[]
    def add(d,r,ineq=False):
        m=[0]*size
        for k,c in d.items():m[col[k]]+=c
        den=reduce(gcd,(abs(x) for x in m+[r]),0) or 1
        if not ineq and next((x for x in m if x),0)<0:den=-den
        m=tuple(x//den for x in m);r//=den
        key=(m,r,ineq)
        if key not in seen and (any(m) or r):
            seen.add(key);(le if ineq else eq).append((m,r))
    def counts(fun,n):add({i:fun(m) for i,m in enumerate(masks)},n)
    counts(lambda v:1,99)
    for i in range(9):counts(lambda v:v[i],33)
    for i,j in combinations(range(9),2):
        h=22 if (i<3)!=(j<3) else 14
        if i%3==j%3:h=10 if i<3 else (26 if high and i%3==2 else 19)
        counts(lambda v:v[i]*v[j],h)
    adj=[[] for _ in masks]
    for a,b in pairs:
        edgeid=ip[a,b];adj[a].append((edgeid,b))
        if a!=b:adj[b].append((edgeid,a))
    for s,u in enumerate(masks):
        def local(fn,r,ineq=False,rev=False):
            d={k:fn(masks[t]) for k,t in adj[s]};d[s]=-r
            if rev:d={k:-z for k,z in d.items()}
            add(d,0,ineq)
        local(lambda v:1,14)
        for i in range(9):local(lambda v:v[i],6-4*u[i])
        for i,j in edges:
            v=u[i]+u[j]
            if v:local(lambda w:w[i]*w[j],3-v)
            else:
                local(lambda w:w[i]*w[j],4,True,True)
                local(lambda w:w[i]*w[j],6,True)
        for i,j,k in elbows:
            if not u[i]:continue
            n=u[j]+u[k]
            if n<=1:local(lambda w:w[j]*w[k],2-n)
            else:
                local(lambda w:w[j]*w[k]-w[i]*(1-w[j])*(1-w[k]),0)
                local(lambda w:w[j]*w[k],1,True)
    return len(masks),len(pairs),size,eq,le

def verify():
    duals=[
        {2:-4,3:-5,5:10,7:-1,15:1,16:-1,26:1,27:-1,31:2,33:-2,36:-2,39:2,40:-4,44:-2,57:-2,61:2,63:-2,84:-2,86:2,89:-2,125:2,133:4,146:2,159:2},
        {3:-4,6:-5,8:5,10:5,14:-1,32:1,34:-1,54:1,56:-1,59:-1,62:1,63:-2,67:-1,84:1,85:-1,90:-1,120:1,122:-1,125:1,127:-1,131:-1,134:2,136:-2,141:-2,154:1,156:-1,161:-1,220:-1,224:1,226:-1,260:1,264:-1,268:-1,332:1,340:2,355:1,391:1,399:2,412:1,445:1,464:1}]
    for high, cert in enumerate(duals):
        masks,edges,n,eq,le=make(high);rows=eq+le
        expected=[(83,1773,148,109,59),(85,1901,451,296,179)][high]
        assert (masks,edges,n,len(eq),len(le))==expected
        assert all(0<=k<len(rows) and (k<len(eq) or d>0) for k,d in cert.items())
        coeff=[sum(d*rows[k][0][j] for k,d in cert.items()) for j in range(n)]
        rhs=sum(d*rows[k][1] for k,d in cert.items())
        assert min(coeff)==0 and rhs==-1
        print("PASS",high,expected,len(cert),min(coeff),rhs)
    # A neighbor y,w of Q with overlap 26 has nonzero residual difference
    # (zero would be a native 014). H=C intersection C' and D,D' overlap
    # are 1 mod 7 and are at most 15; the mixed overlap is 4 mod 7.
    sols=[]
    for k in range(12):
        for H in (1,8,15):
            i=H-k;l=15-k
            if (H+26-5*k)%2:continue
            j=(H+26-5*k)//2
            DD=l+i+2*j;CD=i+j
            if min(i,l,j)<0 or max(i+j,l+j)>11 or DD not in (1,8,15) or CD not in (4,11):continue
            sols.append((k,i,l,j,DD))
    assert sols==[(6,2,9,2,15)]
    print("PASS: high-twin geometry",sols[0])
if __name__=="__main__":verify()
