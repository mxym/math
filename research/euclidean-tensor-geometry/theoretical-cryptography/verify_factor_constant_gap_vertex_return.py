#!/usr/bin/env python3
"""Exact checks for the odd folded, diamond-barrier graph reduction."""
from collections import deque
from fractions import Fraction as F
from math import isqrt
from random import Random

if not __debug__:
    raise RuntimeError("exact replay requires assertions")

def barrier_blocks(T):
    m=4
    x=1
    while x<T+1: m+=1; x*=4
    return m

def params(T,m):
    half=[1,2,1,1,1,2]*m+[1,1]+[2,1,1]*T+[1]
    gates=[6*m+2+3*i for i in range(T)]
    return half, gates

def opposite(half):
    return half+half[::-1]

# Diagonal-similarity representatives of scalar squared edge weights:
# use edge (j->j+1) of weight sq[j], edge (j+1->j) of weight 1.
def scalar(sq, hi, both=False, ports=None):
    original_size=len(sq)+1
    ports=ports if ports is not None else [0]*original_size
    assert len(ports)==original_size
    incoming=[[] for _ in range(original_size)]
    for j,weight in enumerate(sq):
        incoming[j+1].append((j,weight)); incoming[j].append((j+1,1))
    for j,n in enumerate(ports):
        for i in range(n):
            leaf=len(incoming)
            incoming.append([(j,3)])
            incoming[j].append((leaf,1))
    state=[1]+[0]*(len(incoming)-1)
    a=[]; b=[]
    root=1
    if both:
        for c in sq: root*=c
        root0=root; root=isqrt(root)
        assert root*root==root0
    for t in range(hi+1):
        a.append(state[0])
        if both:
            quot,rem=divmod(state[original_size-1],root)
            assert rem==0
            b.append(quot)
        state=[sum(state[j]*c for j,c in row) for row in incoming]
    return a,b

def graph_moments(adj,src,hi):
    state=[0]*len(adj); state[src]=1
    result=[]
    for t in range(hi+1):
        result.append(state[src])
        state=[sum(state[j]*s for j,s in row) for row in adj]
    return result

def graph(n,m,gates,signs,out_d,sgn):
    R=1<<n; r=1<<(n-1)
    T=len(gates); half,jh=params(T,m); k=len(half)
    widths=[1]*(k+1)
    for d in range(m):
        for j in range(2,6): widths[6*d+j]=2
    sizes=[c*R for c in widths]; sizes[-1]=R//2
    off=[0]
    for d in sizes: off.append(off[-1]+d)
    adj=[[] for _ in range(off[-1])]
    def edge(u,v,s):
        adj[u].append((v,s)); adj[v].append((u,s))
    def idx(j,x,rail=0):
        return off[j]+rail*R+x
    wire_at=dict(zip(jh,range(T)))
    for j in range(k-1):
        if j in wire_at:
            g=wire_at[j]; bit=gates[g]; raw=1<<bit
            for x in range(R):
                for y in (x,x^raw):
                    s=signs[g][x]*(-1 if x&y&raw else 1)
                    edge(idx(j,x),idx(j+1,y),s)
        else:
            for x in range(R):
                for a in range(widths[j]):
                    for b in range(widths[j+1]):
                        if min(widths[j],widths[j+1])==1 or a==b:
                            edge(idx(j,x,a),idx(j+1,x,b),1)
    for x in range(r):
        edge(idx(k-1,x),idx(k,x),1)
        edge(idx(k-1,x^r),idx(k,x),sgn*out_d[x])
    cov=[[] for _ in range(2*len(adj))]
    for i,row in enumerate(adj):
        for j,s in row:
            for t in (0,1): cov[2*i+t].append((2*j+(t^(s<0)),1))
    layer=[j for j,nverts in enumerate(sizes) for _ in range(2*nverts)]
    return adj,cov,half,jh,layer

def q_expected(n,gates,signs,out_d):
    R=1<<n; r=1<<(n-1)
    a=[1]+[0]*(R-1)
    for bit,sign in zip(gates,signs):
        raw=1<<bit
        u=[0]*R
        for x in range(R):
            for y in (x,x^raw):
                s=sign[x]*(-1 if x&y&raw else 1)
                u[y]+=a[x]*s
        a=u
    return F(sum(a[x]*a[x^r]*out_d[x&(r-1)] for x in range(R)),2**len(gates))

def unsigned_first(m,half,jh,gates,hi,ports=None):
    if ports is None: ports=[0]*(len(half)+1)
    seq=half[:]
    for j in jh: seq[j]=4
    counts=[]; total=[F(0)]*(hi+1); seen=set()
    for j,bit in zip(jh,gates):
        if bit in seen: continue
        prob=F(1,2**(len(seen)+1))
        counts.append(prob)
        a,_=scalar(seq[:j],hi,ports=ports[:j+1])
        total=[t+prob*s for t,s in zip(total,a)]
        seen.add(bit)
    prob=F(1,2**len(seen)); counts.append(prob)
    a,b=scalar(opposite(seq),hi,True,ports+ports[-2::-1])
    total=[t+prob*(s+u) for t,s,u in zip(total,a,b)]
    assert sum(counts)==1
    return total

def graph_properties(adj,regular=False):
    n=len(adj)
    assert min(map(len,adj))==(3 if regular else 1) and max(map(len,adj))==3
    color={0:0}; q=deque([0])
    while q:
        a=q.popleft()
        assert len({b for b,s in adj[a]})==len(adj[a])
        for b,s in adj[a]:
            assert a!=b and (a,1) in adj[b]
            if b not in color: color[b]=1-color[a]; q.append(b)
            else: assert color[b]!=color[a]
    assert len(color)==n
    for start in range(n):
        q=deque([(start,-1,0)]); dist={start:0}
        while q:
            a,p,t=q.popleft()
            if t==3: continue
            for b,s in adj[a]:
                if b==p: continue
                if b in dist:
                    # Tree supports a cycle of length <= t+dist[b]+1.
                    assert t+dist[b]+1>=8
                else:
                    dist[b]=t+1
                    q.append((b,a,t+1))
    # Length-eight cycles occur in the lifted signed K(2,2) gates.

rng=Random(61128)
checks=graphs=0
regular_graphs=regular_checks=0

dirs=((1,0),(0,1),(1,1))
labels=[(i,j) for i in range(3) for j in range(3)]
def port_dirs(v_degree,lev):
    if lev&1:
        assert 2<=v_degree<=3
        return dirs[2:] if v_degree==2 else ()
    return dirs[:3-v_degree]
def act(a,b,t):
    return (a[0]+t*b[0])%3, (a[1]+t*b[1])%3

def regularize(adj,layer):
    R=9; res=[[] for _ in range(len(adj)*R)]
    def edge(a,b):
        res[a].append((b,1)); res[b].append((a,1))
    for v,row in enumerate(adj):
        for u,s in row:
            assert s==1
            if u>v:
                for a in range(R): edge(v*R+a,u*R+a)
        for d in port_dirs(len(row),layer[v]):
            groups={tuple(sorted(labels.index(act(a,d,t)) for t in range(3))) for a in labels}
            assert len(groups)==3
            for g in groups:
                hub=len(res)
                res.append([])
                for a in g: edge(v*R+a,hub)
    return res

def fourier_profiles(adj,layer,k):
    D=[None]*(k+1)
    for a,l in enumerate(layer):
        p=port_dirs(len(adj[a]),l)
        if D[l] is None: D[l]=p
        else: assert D[l]==p
    assert all(d is not None for d in D) and D[0]==dirs[:2]
    out=[]
    for u,v in labels:
        desc=[sum((u*a+v*b)%3==0 for a,b in p) for p in D]
        if desc[0]==0: assert all(not e or i%2==1 for i,e in enumerate(desc))
        out.append(desc)
    assert sum(p[0]>0 for p in out)==5
    assert sum(not any(p) for p in out)>=2
    return out

for i in range(10):
    n=2+i%2; R=1<<n
    gates=tuple(range(n))+tuple(rng.randrange(n) for _ in range(i%5))
    signs=tuple(tuple(rng.choice((-1,1)) for _ in range(R)) for _ in gates)
    # The final readout H acts with identity signs on its own wire.
    gates=gates+(n-1,)
    signs=signs+(tuple([1]*R),)
    final=tuple(rng.choice((-1,1)) for _ in range(R//2))
    val=q_expected(n,gates,signs,final)
    assert abs(val)<=1
    m=1+i%3
    for sgn in (-1,1):
        signed,cov,half,jh,layer=graph(n,m,gates,signs,final,sgn)
        graph_properties(cov)
        # Force moments beyond the time at which the mirror is first seen.
        hi=2*len(half)+8
        a,b=scalar(opposite(half),hi,True)
        c=unsigned_first(m,half,jh,gates,hi)
        actual_signed=graph_moments(signed,0,hi)
        actual_abs=graph_moments([[(j,1) for j,s in row] for row in signed],0,hi)
        actual=graph_moments(cov,0,hi)
        assert any(x!=0 for x in b)
        for u,v,x,y,h,f,g in zip(a,b,c,actual_signed,actual_abs,actual,range(hi+1)):
            assert y==u+sgn*v*val
            assert h==x
            assert f==(x+y)/2
            if g&1: assert f==0
            checks+=1
        graphs+=1
        if i<4:
            reg=regularize(cov,layer)
            graph_properties(reg,regular=True)
            a9=[F(0)]*(hi+1); b9=a9[:]; c9=a9[:]
            for ports in fourier_profiles(cov,layer,len(half)):
                a,b=scalar(opposite(half),hi,True,ports+ports[-2::-1])
                c=unsigned_first(m,half,jh,gates,hi,ports)
                a9=[x+F(y,9) for x,y in zip(a9,a)]
                b9=[x+F(y,9) for x,y in zip(b9,b)]
                c9=[x+y/9 for x,y in zip(c9,c)]
            actual_reg=graph_moments(reg,0,hi)
            for a,b,c,e in zip(a9,b9,c9,actual_reg):
                assert (a+sgn*b*val+c)/2==e
                regular_checks+=1
            regular_graphs+=1

certs=0
for T in list(range(1,61))+[67,128,254,255,256,257,601,1023,1024,3300]:
    m=barrier_blocks(T)
    assert 4**(m-4)>=T+1 and 4**(m-5)<T+1
    half,_=params(T,m); k=len(half); s=opposite(half)
    powers=[1 if w==2 else 0 for w in s]  # exponents of sqrt(2)
    # Squared zero-vector entries are powers of 2.
    exponent=0; Z=[F(1)]
    for i in range(k):
        exponent+=powers[2*i]-powers[2*i+1]
        Z.append(F(2)**exponent)
    assert Z==Z[::-1]
    assert sum(Z)<6
    assert max(Z[i] for i in range(3*m,len(Z)-3*m))<=F(2,4**m)
    # Exact max exponent over inverse entries of the bidiagonal submatrix.
    p=small=best=0
    for i in range(1,k):
        p+=powers[2*i-1]-powers[2*i]
        best=max(best,p-small)
        small=min(small,p)
    assert best<=2*(m+1)
    row2=F(0); frob2=F(0)
    for i in range(k):
        row2=(1+(s[2*i-1]*row2 if i else 0))/F(s[2*i])
        frob2+=row2
    assert frob2<=4*k*k+16*k*4**m<(80*k)**2
    # No-leaf and odd-only-leaf zero projection cofactor, computed in integers.
    M0=1
    for w in s: M0*=w
    num=isqrt(M0)
    assert num*num==M0
    dets=[]
    for leaves in (lambda i:0, lambda i:int(i%3==1)):
        prev, det=0,1
        for i in range(k):
            diag=s[2*i]+s[2*i+1]+3*leaves(i)
            offsq=s[2*i-1]*s[2*i] if i else 0
            det,prev=diag*det-offsq*prev,det
            assert det>0
        dets.append(det)
    assert F(num,dets[0])==1/sum(Z) and dets[1]>=dets[0]
    certs+=1
assert graphs==20 and checks>1000
assert F(1,27)-F(1,288)-F(7,4096)>F(1,32)
assert F(1,32)-F(1,4096)>F(1,40)
assert F(1,76800)-F(2,2**20)>F(1,100000)
assert regular_graphs==8 and regular_checks>300
print("PASS",graphs,"base graphs;",checks,"exact lifted/folded moments;",
      regular_graphs,"3-regular graphs;",regular_checks,"exact ninefold moments;",
      certs,"clock zero-mode and inverse bounds")
