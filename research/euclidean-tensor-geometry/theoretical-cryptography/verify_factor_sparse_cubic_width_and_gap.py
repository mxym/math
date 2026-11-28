"""Exact event-order replay for the sparse quantum circuit width reduction."""
from collections import Counter
from itertools import combinations, product
from random import Random

if not __debug__:
    raise RuntimeError("run without python -O")

def pair_term_schedules(m,k,events):
    """Try every choice of k merged pairs, every orientation, and DAG feasibility."""
    for active in combinations(range(m),k):
        for directions in product((1,2),repeat=k):
            st=[0]*m
            for e,s in zip(active,directions):
                st[e]=s
            dag=[0]*m
            for term in events:
                X=Y=0
                for a in term:
                    p,b=a//2,a%2
                    if p<m and st[p]:
                        if st[p]==1+b:
                            X|=1<<p
                        else:
                            Y|=1<<p
                if X & Y:
                    break
                while Y:
                    j=Y&-Y
                    Y^=j
                    dag[j.bit_length()-1]|=X
            else:
                rem=sum(1<<i for i in active)
                order=[]
                while rem:
                    # Build a reverse topological order.
                    index=next((i for i in active if (rem>>i)&1 and not dag[i]&rem),None)
                    if index is None:
                        break
                    order.append(index)
                    rem^=1<<index
                else:
                    order.reverse()
                    pos={e:i for i,e in enumerate(order)}
                    # Independently replay the original availability condition.
                    for term in events:
                        assert any(all(a//2 not in pos or
                                       (st[a//2]==1+(a%2))==(t<=pos[a//2])
                                       for a in term)
                                   for t in range(k+1))
                    return st,order
    return None

def min_width_schedule(N,m,events):
    for k in range(m,-1,-1):
        c=pair_term_schedules(m,k,events)
        if c is not None:
            return N-k,c
    raise AssertionError("the zero-merge circuit is always feasible")

def build(n,E):
    assert len(set(E))==len(E) and all(0<=u<v<n for u,v in E)
    E=list(E)
    inc=[[] for _ in range(n)]
    for i,(u,v) in enumerate(E):
        inc[u].append(2*i)
        inc[v].append(2*i+1)
    assert all(len(lst)==3 for lst in inc)
    ev=[tuple(sorted(lst)) for lst in inc]+[tuple(sorted(a^1 for a in lst)) for lst in inc]
    assert len(ev)==len(set(ev))
    cnt=Counter(a for e in ev for a in e)
    assert sorted(cnt)==list(range(2*len(E))) and set(cnt.values())=={2}
    assert all(len(set(e)&set(f))<=1 for e,f in combinations(ev,2))
    return ev,inc

def cut_score(n,E):
    vals=[sum(((mask>>u)^(mask>>v))&1 for u,v in E) for mask in range(1<<n)]
    opt=max(vals)
    return opt, vals.index(opt)

def check_cut_schedule(n,E,ev,inc,cut):
    orient=[0]*len(E)
    for j,(u,v) in enumerate(E):
        if ((cut>>u)^(cut>>v))&1:
            orient[j]=1+((cut>>u)&1)
    m=len(E)
    for j,clause in enumerate(ev):
        vertex=j%n
        # First clause uses the designated symbol. Its complement is after all H.
        early=((cut>>vertex)&1)==(j//n)
        for a in clause:
            q,b=a//2,a%2
            if orient[q]:
                assert (orient[q]==1+b)==early
    return 2*m-sum(o!=0 for o in orient)

def only_deg3(n,E,deep=True):
    ev,inc=build(n,E)
    m=len(E)
    best,cut=cut_score(n,E)
    assert check_cut_schedule(n,E,ev,inc,cut)==2*m-best
    if deep:
        w,(st,ordr)=min_width_schedule(2*m,m,ev)
        assert w==2*m-best
        # Decode the cut from the orientations, not from the orders.
        s=[]
        for term in inc:
            flags={st[a//2]==1+(a%2) for a in term if st[a//2]}
            assert len(flags)<=1
            s.append(next(iter(flags)) if flags else 0)
        assert sum(s[u]!=s[v] for u,v in E)>=2*m-w
    return 2*m-best

K4=list(combinations(range(4),2))
K33=list(product(range(3),range(3,6)))
prism=sorted([(0,1),(0,2),(1,2),(3,4),(3,5),(4,5),(0,3),(1,4),(2,5)])
cube=sorted((i,i^(1<<b)) for i in range(8) for b in range(3) if not (i>>b)&1)
petersen=sorted({tuple(sorted((i,(i+1)%5))) for i in range(5)} |
                {tuple(sorted((5+i,5+(i+2)%5))) for i in range(5)} |
                {(i,i+5) for i in range(5)})
assert only_deg3(4,K4)==8
assert only_deg3(6,K33)==9
assert only_deg3(6,prism)==11
assert only_deg3(8,cube)==12
assert only_deg3(10,petersen,False)==18

# Fully check subdivision gadget including the bridge to either fixed side.
subK4=[(u,v) for u,v in K4 if (u,v)!=(0,1)]+[(0,4),(1,4)]
assert cut_score(5,subK4)[0]==6
for color in (0,1):
    candidates=[]
    for mask in range(32):
        cut=sum(((mask>>u)^(mask>>v))&1 for u,v in subK4)
        candidates.append(cut+(((mask>>4)&1)!=color))
    assert max(candidates)==7

# General occurrence-two inputs: every paired symbol can have one nonquadratic event.
r=Random(258189)
for trial in range(96):
    m=r.randrange(1,8)
    extra=r.randrange(1,4)
    N=2*m+extra
    a=r.sample(range(N),N)
    events=[]
    t=0
    while t<N:
        k=r.choice((1,3))
        if N-t<k:
            k=1
        events.append(tuple(a[t:t+k]))
        t+=k
    # Force a blocked pair in some tests, without violating occurrence bound.
    if trial%5==0:
        events=[tuple(x for x in ev if x not in (0,1,2*m)) for ev in events]
        events=[ev if len(ev) in (1,3) else (ev[0],) for ev in events if ev]
        events.append((0,1,2*m))
    true, _=min_width_schedule(N,m,events)
    blocked={i for i in range(m) if any(2*i in t and 2*i+1 in t for t in events)}
    assert true==N-m+len(blocked)

# Contract the K4-minus-edge gadget directly before using it in interpolation.
D=[]
for x in (0,1):
    row=[]
    for y in (0,1):
        row.append(sum((-1)**(x*a*b+y*c*d+a*c*e+b*d*e)
                       for a,b,c,d,e in product((0,1),repeat=5)))
    D.append(row)
assert D==[[20,12],[12,12]]

from fractions import Fraction as Q

def q(n):
    return (Q(n),Q(0))
def qa(a,b):
    return a[0]+b[0],a[1]+b[1]
def qn(a):
    return -a[0],-a[1]
def qm(a,b):
    return a[0]*b[0]+10*a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def qdiv(a,b):
    t=b[0]*b[0]-10*b[1]*b[1]
    assert t
    return qm(a,(b[0]/t,-b[1]/t))
def qp(a,n):
    b=q(1)
    while n:
        if n&1:
            b=qm(a,b)
        a=qm(a,a)
        n//=2
    return b

def geom_lift(n,E,k):
    edges=[]
    off=n
    for u,v in E:
        prev=u
        for _ in range(k):
            a,b,c,d=range(off,off+4)
            off+=4
            edges.extend([(prev,a),(a,c),(a,d),(b,c),(b,d),(c,d)])
            prev=b
        edges.append((prev,v))
    edges=[tuple(sorted(e)) for e in edges]
    assert len(edges)==len(set(edges)) and all(u<v for u,v in edges)
    deg=Counter(i for edge in edges for i in edge)
    assert len(deg)==off and set(deg.values())=={3}
    return off,edges

def contraction(n,E,W):
    # Expand F into rank-two spin labels on just the original vertices.
    out=0
    for s in range(1<<n):
        val=(-2)**s.bit_count()
        for u,v in E:
            val*=W[(s>>u)&1][(s>>v)&1]
        out+=val
    return out

def direct_gap(n,E):
    inc=[0]*n
    for j,(u,v) in enumerate(E):
        inc[u]|=1<<j
        inc[v]|=1<<j
    return sum((-1)**sum(x&S==S for S in inc) for x in range(1<<len(E)))

def imult(A,B):
    return [[sum(A[i][z]*B[z][j] for z in range(2)) for j in range(2)] for i in range(2)]

def interpolation(n,E):
    m=len(E)
    P=[[1,0],[0,1]]
    points=[]
    plus,minus=(Q(16),Q(4)),(Q(16),Q(-4))
    ratio=qdiv(minus,plus)
    for k in range(1,m+2):
        P=imult(P,D)
        big,edges=geom_lift(n,E,k)
        # W[i,j]=u_i^T D^k u_j, for u_0=(1,1), u_1=(0,1).
        mixed=[[sum(map(sum,P)),P[0][1]+P[1][1]],
               [P[1][0]+P[1][1],P[1][1]]]
        C=contraction(n,E,mixed)
        if k==1 and n<=2:
            assert contraction(big,edges,[[2,1],[1,1]])==C
        points.append((qp(ratio,k),qdiv(q(C),qp(plus,k*m))))
    total=q(0)
    for t,z in points:
        for u,_ in points:
            if u!=t:
                z=qm(z,qdiv(qa(q(1),qn(u)),qa(t,qn(u))))
        total=qa(total,z)
    assert total==q(direct_gap(n,E))
    assert total==q(contraction(n,E,[[2,1],[1,1]]))

samples=[(2,[(0,0),(0,1),(1,1)]),(2,[(0,1)]*3),(4,K4),(6,prism)]
for trial in range(12):
    n=2*(1+trial%3)
    seq=[j for j in range(n) for _ in range(3)]
    r.shuffle(seq)
    samples.append((n,list(zip(seq[::2],seq[1::2]))))
for n,E in samples:
    interpolation(n,E)
print("PASS 4 exact cubic-graph scheduling optima, Petersen cut construction, bridge padding, 96 occurrence-two systems, 16 exact quadratic-field interpolation systems")
