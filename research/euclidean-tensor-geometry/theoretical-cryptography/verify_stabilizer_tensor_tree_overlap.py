#!/usr/bin/env python3
"""Exact small checks for covariance-controlled rounding on tensor trees."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random

if not __debug__:
    raise RuntimeError("Run with normal Python, not -O")
rng=Random(101779)

def dot(x,y): return sum(a*b for a,b in zip(x,y))
def norm2(x): return dot(x,x)
def tvect(xs): return tuple(prod(z) for z in product(*xs)) if xs else (Q(1),)
def mv(A,x): return tuple(dot(r,x) for r in A)
def tp(A): return tuple(zip(*A))
def covariance(vs):
    return [[sum(v[i]*v[j] for v in vs)/len(vs)
             for j in range(len(vs[0]))] for i in range(len(vs[0]))]
def cov_le(H,t):
    N=len(H)
    A=[[t*(i==j)-H[i][j] for j in range(N)] for i in range(N)]
    assert N<=2
    return all(A[i][i]>=0 for i in range(N)) and (N<2 or A[0][0]*A[1][1]>=A[0][1]**2)
def vector_minus(x,y): return tuple(a-b for a,b in zip(x,y))

def check_round_tree(ch,ds,ks,L,T,eta):
    N=len(ch)
    subs=[]
    for u,children in enumerate(ch):
        assert all(v<u for v in children)
        subs.append(1+sum(subs[v] for v in children))
        Z=[[sum(dot(A[i],A[j]) for A in L[u])/ds[u]
            for j in range(ks[u])] for i in range(ks[u])]
        assert cov_le(Z,Q(1))
    X=[[] for u in ch]
    R=[[] for u in ch]
    E=[[] for u in ch]
    w=[];r=[]
    killed=newkills=0
    grid=eta/2
    for x in product(*(range(d) for d in ds)):
        t=[];a=[];ok=[];news=0
        for u,C in enumerate(ch):
            A=L[u][x[u]]
            t.append(mv(A,tvect([t[v] for v in C])))
            if all(ok[v] for v in C):
                q=mv(A,tvect([a[v] for v in C]))
                if norm2(q)>T*T:
                    news+=1
                    ok.append(False)
                    a.append((Q(0),)*ks[u])
                else:
                    ok.append(True)
                    qa=tuple(round(z/grid)*grid for z in q)
                    assert norm2(vector_minus(qa,q))<=eta**2
                    a.append(qa)
            else:
                ok.append(False)
                a.append((Q(0),)*ks[u])
            X[u].append(t[-1])
            R[u].append(a[-1])
            E[u].append(vector_minus(a[-1],t[-1]) if ok[u] else a[-1])
        if not ok[-1]: killed+=1
        newkills+=news
        w.append(t[-1][0]);r.append(a[-1][0])
    for u in range(N):
        assert cov_le(covariance(X[u]),Q(1))
        assert cov_le(covariance(R[u]),(1+eta)**(2*subs[u]))
        assert cov_le(covariance(E[u]),((1+eta)**subs[u]-1)**2)
    size=len(w)
    p=Q(killed,size)
    assert p<=Q(newkills,size)<=N*max(ks)*(1+eta)**(2*N)/T**2
    wl2=sum(z*z for z in w)/size
    diff=sum(abs(x-y) for x,y in zip(w,r))/size
    excess=max(Q(0),diff-((1+eta)**N-1))
    assert excess**2<=p*wl2
    return size,killed,newkills

trees=words=killed=newkills=0
for Ch in [ [(),(),(0,1)], [(),(),(),(0,1),(2,3)], [(),(0,),(1,),(),(2,3)],
            [(),(),(0,1),(),(),(3,4),(2,5)] ]:
    for k in range(8):
        n=len(Ch)
        ds=[2]*n
        if k==1: ds[-1]=1
        ks=[rng.randrange(1,3) for _ in range(n-1)]+[1]
        L=[]
        for v,C in enumerate(Ch):
            cols=prod(ks[c] for c in C)
            # Frobenius-averaged cap implies the row-covariance inequality.
            L.append([[[Q(rng.randrange(-4,5),8*ks[v]*cols) for j in range(cols)]
                        for i in range(ks[v])] for _ in range(ds[v])])
        a,b,c=check_round_tree(Ch,ds,ks,L,Q(1,2) if k%3 else Q(1,12),Q(1,8))
        trees+=1;words+=a;killed+=b;newkills+=c
# A single map expands a fixed message by a factor two; its uniform covariance cap is exact.
a,b,c=check_round_tree([(),(0,)], [4,4], [1,1],
                       [[[[Q(2)]]]+[[[Q(0)]]]*3]*2,Q(3,2),Q(1,16))
assert b==4
trees+=1;words+=a;killed+=b;newkills+=c
assert killed and newkills

def diagonal_gauge_cases():
    n=0
    for u in (1,2,5,8):
        for v in (1,3,7):
            for z in (2,6,9):
                # Three-node open tree: a virtual root, two physical leaves.
                # Left Gram diag(u^2,v^2), right Gram diag(z^2,0).
                left=[(Q(u),Q(0)),(Q(0),Q(v))]
                right=[(Q(z),Q(0)),(Q(0),Q(0))]
                a=Q(3,5*u*z);b=Q(4,5*v*z)
                root=(a,Q(7),b,Q(-9))
                true={x:dot(root,tvect([left[x[0]],right[x[1]]]))
                      for x in product(range(2),repeat=2)}
                assert sum(q*q for q in true.values())==1
                # Sqrt H kills the null right coordinate, regardless of root's hidden entries.
                Kroot=tuple(x*h for x,h in zip(root,(u*z,0,v*z,0)))
                Kl=[(Q(1),Q(0)),(Q(0),Q(1))]
                Kr=[(Q(1),Q(0)),(Q(0),Q(0))]
                changed={x:dot(Kroot,tvect([Kl[x[0]],Kr[x[1]]]))
                         for x in product(range(2),repeat=2)}
                assert true==changed and Kroot==(Q(3,5),Q(0),Q(4,5),Q(0))
                n+=1
    return n

norm_gauges=diagonal_gauge_cases()

def mixed(v,w):
    st={s for s,g in v}|{s for s,g in w}
    return sum(max((abs(v.get((ss,g),0)-w.get((ss,g),0))
                    for ss,g in set(v)|set(w) if ss==s),default=0) for s in st)
label_tests=readouts=0
for Ch in [[(),(),(0,1)], [(),(),(0,1),(),(),(3,4),(2,5)] ]:
    for _ in range(12):
        n=len(Ch);mod=131;W=3;h=Q(1,30)
        T=[{(x,s):rng.randrange(W) for x in range(2) for s in product(range(W),repeat=len(C))}
           for C in Ch]
        G=[[rng.randrange(mod) for x in range(2)] for v in Ch]
        coeff=[Q(rng.randrange(-8,9),4) for s in range(W)]
        M=max(abs(z) for z in coeff)
        exact=defaultdict(Q)
        for x in product(range(2),repeat=n):
            st=[]
            for v,C in enumerate(Ch):
                st.append(T[v][x[v],tuple(st[c] for c in C)])
            label=sum(G[v][x[v]] for v in range(n))%mod
            exact[st[-1],label]+=Q(1,2**n)
        ts=[]
        for v,C in enumerate(Ch):
            H=defaultdict(Q)
            for x in range(2):
                for tup in product(*(ts[c].items() for c in C)):
                    states=tuple(s for (s,g),a in tup)
                    label=(G[v][x]+sum(g for (s,g),a in tup))%mod
                    H[T[v][x,states],label]+=Q(1,2)*prod(a for sg,a in tup)
            tr={key:w for key,w in H.items() if w>=h}
            assert sum(tr.values())<=1 and mixed(H,tr)<=W*h
            ts.append(tr)
        app=ts[-1]
        assert all(w<=exact[sg] for sg,w in app.items())
        assert mixed(exact,app)<=n*W*h
        errs=defaultdict(Q)
        for s,g in set(exact)|set(app):
            errs[g]+=coeff[s]*(exact.get((s,g),0)-app.get((s,g),0))
        assert sum(e*e for e in errs.values())<=M*M*n*W*h
        label_tests+=1
        readouts+=len(set(exact)|set(app))

print("PASS tree covariances, words, killed worlds, new kills",trees,words,killed,newkills)
print("PASS singular gauged trees, sparse tree convolutions, weighted cells",
      norm_gauges,label_tests,readouts)
