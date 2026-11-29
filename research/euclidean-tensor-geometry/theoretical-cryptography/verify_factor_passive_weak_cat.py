#!/usr/bin/env python3
"""Exact weighted matching and passive excitation-sector checks."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")

O=(Q(0),Q(0))
I=(Q(0),Q(1))
ONE=(Q(1),Q(0))


def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def sub(a,b): return add(a,neg(b))
def conj(a): return (a[0],-a[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def scl(a,b): return (a*b[0],a*b[1])
def nz(a): return bool(a[0] or a[1])
def div(a,b): return scl(1/(b[0]**2+b[1]**2),mul(a,conj(b)))
def summ(A): 
    r=O
    for a in A: r=add(r,a)
    return r



from itertools import combinations
from collections import defaultdict
from math import comb


def addset(v,j,z):
    v[j]=add(v.get(j,O),z)


def vacuum_cat(t,s):
    return {0:(t,Q(0)),15:(s,Q(0))}


def tensor(local):
    v={0:ONE}
    for j,a in enumerate(local):
        v={x+(y<<(4*j)):mul(z,w) for x,z in v.items() for y,w in a.items()}
    return {x:z for x,z in v.items() if nz(z)}


def basis_occupation(x,ts):
    out=[]
    for j,(t,s) in enumerate(ts):
        y=(x>>(4*j))&15
        if y==0:
            out.append(vacuum_cat(t,s))
        elif y==15:
            out.append({0:(-s,Q(0)),15:(t,Q(0))})
        else:
            out.append({y:ONE})
    return tensor(out)


def to_ref(w,ts):
    # The local transform is real orthogonal and identical on the odd states.
    v=w
    for j,(t,s) in enumerate(ts):
        nxt={}
        for x,z in v.items():
            y=(x>>(4*j))&15
            f=15<<(4*j)
            if y==0:
                addset(nxt,x,scl(t,z))
                addset(nxt,x^f,scl(-s,z))
            elif y==15:
                addset(nxt,x^f,scl(s,z))
                addset(nxt,x,scl(t,z))
            else:
                addset(nxt,x,z)
        v={x:z for x,z in nxt.items() if nz(z)}
    return v


def dot(v,w):
    return summ(mul(conj(z),w.get(x,O)) for x,z in v.items())


def norm2(v):
    return sum(a*a+b*b for a,b in v.values())


def normalize(x,ts):
    return tuple(j for j in range(len(ts)) if (x>>(4*j))&15)


def hop_basis(x,i,j):
    if not ((x>>j)&1):
        return None,0
    s=(-1)**((x&((1<<j)-1)).bit_count())
    y=x^(1<<j)
    if (y>>i)&1:
        return None,0
    s*=(-1)**((y&((1<<i)-1)).bit_count())
    return y^(1<<i),s


def H(v,h,mean):
    out={x:scl(-mean,z) for x,z in v.items()}
    for i,j,w in h:
        for x,z in v.items():
            y,sg=hop_basis(x,i,j)
            if sg:
                addset(out,y,scl(sg,mul(w,z)))
    return {x:z for x,z in out.items() if nz(z)}


def defectvec(p,j,unused,ts):
    t,s=ts[j//4]
    a=j%4
    if p=='+':
        return 1<<a,t
    return 15^(1<<a),s*(-1)**a


def defect_image(x,h,ts):
    out={}
    for i,j,w in h:
        ri,rj=i//4,j//4
        if ri==rj:
            continue
        for kind, to_site, from_site, ii, jj, sign in [
                ('+',ri,rj,i,j,1),('-',rj,ri,j,i,-1)]:
            vto,f=defectvec(kind,ii,1,ts)
            vfrom,g=defectvec(kind,jj,1,ts)
            if (x>>(4*to_site))&15 or (x>>(4*from_site))&15!=vfrom:
                continue
            odd=sum(((x>>(4*l))&15).bit_count()%2
                    for l in range(min(ri,rj)+1,max(ri,rj)))
            y=x^(vto<<(4*to_site))^(vfrom<<(4*from_site))
            addset(out,y,scl(sign*(-1)**odd*f*g,w))
    return {x:z for x,z in out.items() if nz(z)}


rng=Random(34368)
pairs=[(Q(1),Q(0)),(Q(12,13),Q(5,13)),(Q(4,5),Q(3,5)),(Q(20,29),Q(21,29)),(Q(84,85),Q(13,85))]
# Remove the >1/2 weight in the demonstration, without constraining the moment lemma.
pairs[3]=(Q(21,29),Q(20,29))
sectorcheck=0
swaps=0
for k in (2,3,4):
    ts=[pairs[(j+k-1)%len(pairs)] for j in range(k)]
    h=[]
    for a in range(4*k):
        h.append((a,a,(Q(rng.randrange(-4,5),13),Q(0))))
    for a,c in rng.sample(list(combinations(range(4*k),2)),min(22,4*k+4)):
        z=(Q(rng.randrange(-3,4),11),Q(rng.randrange(-3,4),11))
        h.extend([(a,c,z),(c,a,conj(z))])
    mu=sum(ts[i//4][1]**2*z[0] for i,j,z in h if i==j)
    B=sum(ts[j//4][1]**2*(a*a+b*b) for i,j,(a,b) in h)
    M=max(sum(abs(a)+abs(b) for i,j,(a,b) in h if i==u) for u in range(4*k))
    for m in range(min(k,3)+1):
        pres=list(combinations(range(k),m))
        for _ in range(4):
            inputs=[]
            for A in pres:
                for r in range(3):
                    sites=[rng.randrange(1,16) for j in A]
                    x=sum(s<<(4*j) for s,j in zip(sites,A))
                    inputs.append((x,(Q(rng.randrange(-6,7),7),Q(rng.randrange(-6,7),7))))
            vec={}
            for x,z in inputs:
                addset(vec,x,z)
            combined={}
            same={}
            whats={}
            for x,z in vec.items():
                A=normalize(x,ts)
                bw=to_ref(H(basis_occupation(x,ts),h,mu),ts)
                local={}
                for y,w in bw.items():
                    T=normalize(y,ts)
                    assert abs(len(T)-m)<=2
                    addset(combined,y,mul(z,w))
                    if len(T)==m:
                        if T==A:
                            addset(same,y,mul(z,w))
                        else:
                            local[y]=w
                            addset(whats,y,mul(z,w))
                expected=defect_image(x,h,ts)
                assert local==expected
                swaps+=len(local)
            weights=defaultdict(Q)
            for x,(a,b) in combined.items():
                weights[len(normalize(x,ts))]+=a*a+b*b
            v2=norm2(vec)
            assert weights[m+2]<=comb(m+2,2)*B*v2
            assert weights[m+1]<=(m+1)*(8*B+32*m*M*M)*v2
            assert norm2(same)<=(8*m*M)**2*v2
            assert norm2(whats)<=(4*m*M)**2*v2
            sectorcheck+=1
assert swaps>50


def det(A):
    a=[r[:] for r in A]
    ans=ONE
    for i in range(len(A)):
        j=next((j for j in range(i,len(A)) if nz(a[j][i])),None)
        if j is None:
            return O
        if i!=j:
            a[i],a[j]=a[j],a[i]
            ans=neg(ans)
        p=a[i][i]
        ans=mul(ans,p)
        for j in range(i+1,len(A)):
            t=div(a[j][i],p)
            for k in range(i+1,len(A)):
                a[j][k]=sub(a[j][k],mul(t,a[i][k]))
    return ans


matchchecks=0
for b,k in [(4,2),(4,3),(4,4),(6,3)]:
    n=b*k
    for trial in range(4):
        V=[[ONE if i==j else O for j in range(n)] for i in range(n)]
        for _ in range(8+k):
            a,c=rng.sample(range(n),2)
            phase=I if rng.randrange(2) else ONE
            va,vc=V[a],V[c]
            V[a]=[add(scl(Q(3,5),x),scl(Q(4,5),mul(phase,y))) for x,y in zip(va,vc)]
            V[c]=[sub(scl(Q(3,5),y),scl(Q(4,5),mul(conj(phase),x))) for x,y in zip(va,vc)]
        BB=[list(range(b*j,b*(j+1))) for j in range(k)]
        W=[[sum(V[u][v][0]**2+V[u][v][1]**2 for u in a for v in c)/b for c in BB] for a in BB]
        G=[[det([[V[u][v] for v in c] for u in a]) for c in BB] for a in BB]
        ia=[pairs[(j+trial)%len(pairs)] for j in range(k)]
        ib=[pairs[(j+trial+2)%len(pairs)] for j in range(k)]
        A=[(t*s,Q(0)) for t,s in ia]
        Bc=[mul((t*s,Q(0)),I if j%2 else ONE) for j,(t,s) in enumerate(ib)]
        z2=sum(t[0]**2+t[1]**2 for t in A+Bc)-2*summ(
            mul(conj(Bc[i]),mul(G[i][j],A[j]))
            for i in range(k) for j in range(k))[0]
        assert all(sum(r)==1 for r in W)
        assert all(sum(r[j] for r in W)==1 for j in range(k))
        assert all(G[i][j][0]**2+G[i][j][1]**2<=W[i][j]**b for i in range(k) for j in range(k))
        rr=[max(row) for row in W]
        cc=[max(row[j] for row in W) for j in range(k)]
        assert z2>=sum((1-z)*t*t*s*s for z,(t,s) in zip(cc,ia))+sum(
            (1-z)*t*t*s*s for z,(t,s) in zip(rr,ib))
        assert sum(s*s for z,(t,s) in zip(cc,ia) if z<=Q(1,2))<=4*z2
        assert sum(s*s for z,(t,s) in zip(rr,ib) if z<=Q(1,2))<=4*z2
        matchchecks+=1


# Check evaluation uses only the truncated input list and untruncated product output.
trunc=0
ts=[pairs[i] for i in [1,2,4]]
td=[pairs[i] for i in [2,4,1]]
C=tensor([vacuum_cat(t,s) for t,s in ts])
D=tensor([vacuum_cat(t,s) for t,s in td])
unmatched=[1,2]
P={x:z for x,z in C.items() if sum(bool((x>>(4*j))&15) for j in unmatched)<=1}
h=[(0,4,(Q(3,7),Q(1,11))),(4,0,(Q(3,7),Q(-1,11))),
   (4,8,(Q(2,5),Q(0))),(8,4,(Q(2,5),Q(0))),(7,7,(Q(1,3),Q(0)))]
def target_coeff(x):
    r=ONE
    for j,(t,s) in enumerate(td):
        y=(x>>(4*j))&15
        if y not in [0,15]:
            return O
        r=scl(t if y==0 else s,r)
    return r
Qp=P
for t in range(4):
    val=O
    for x,z in P.items():
        w={x:z}
        for _ in range(t):
            w=H(w,h,Q(0))
        val=add(val,summ(mul(conj(target_coeff(y)),w0) for y,w0 in w.items()))
    assert val==dot(D,Qp)
    Qp=H(Qp,h,Q(0))
    trunc+=1

print("PASS exact exterior/weighted matching",matchchecks)
print("PASS exact excitation sectors and odd-defect signs",sectorcheck,swaps)
print("PASS exact evaluation with one endpoint truncated",trunc)
