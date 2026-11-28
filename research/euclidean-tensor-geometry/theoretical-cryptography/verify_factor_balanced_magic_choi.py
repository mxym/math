#!/usr/bin/env python3
"""Exact small Clifford-isometry and Choi checks."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import isqrt
from random import Random
if not __debug__:
    raise RuntimeError("Run without -O")

class Q:
    __slots__=('r','i')
    def __init__(self,r=0,i=0):
        self.r,self.i=F(r),F(i)
    def __add__(self,other):
        z=other if isinstance(other,Q) else Q(other)
        return Q(self.r+z.r,self.i+z.i)
    __radd__=__add__
    def __neg__(self):
        return Q(-self.r,-self.i)
    def __sub__(self,other):
        z=other if isinstance(other,Q) else Q(other)
        return self+-z
    def __rsub__(self,other):
        return -self+other
    def __mul__(self,other):
        z=other if isinstance(other,Q) else Q(other)
        return Q(self.r*z.r-self.i*z.i,self.r*z.i+self.i*z.r)
    __rmul__=__mul__
    def __truediv__(self,other):
        return Q(self.r/other,self.i/other)
    def star(self):
        return Q(self.r,-self.i)
    def __eq__(self,other):
        z=other if isinstance(other,Q) else Q(other)
        return self.r==z.r and self.i==z.i
    def __bool__(self):
        return bool(self.r or self.i)
    def __repr__(self):
        return f'Q({self.r},{self.i})'

def eye(n):
    return [[Q(i==j) for j in range(n)] for i in range(n)]
def zero(n):
    return [[Q(0)]*n for _ in range(n)]
def star(A):
    return [[x.star() for x in col] for col in zip(*A)]
def trace(A):
    return sum(A[i][i] for i in range(len(A)))
def add(A,B,s=1,t=1):
    return [[x*s+y*t for x,y in zip(a,b)] for a,b in zip(A,B)]
def mm(A,B):
    n=len(A)
    C=zero(n)
    for i in range(n):
        for j,u in enumerate(A[i]):
            if u:
                for k,v in enumerate(B[j]):
                    if v:
                        C[i][k]+=u*v
    return C
def ten(A,B):
    return [[x*y for x in a for y in b] for a in A for b in B]
def kron(As):
    A=[[Q(1)]]
    for B in As:
        A=ten(A,B)
    return A

from functools import lru_cache

def bits(x,inds):
    return sum(((x>>i)&1)<<j for j,i in enumerate(inds))
def indices(x,n):
    return [i for i in range(n) if (x>>i)&1]
def intlog2(k):
    assert k>0 and k&(k-1)==0
    return k.bit_length()-1
def eapply(G,n,vec):
    # Clifford computational action, omitting the H normalization.
    kind,*pos=G
    a=pos[0]
    out=[Q() for _ in vec]
    for i,v in enumerate(vec):
        if not v:
            continue
        g=(i>>a)&1
        if kind=="h":
            out[i&~(1<<a)]+=v
            out[i|(1<<a)]+=(-1)**g*v
        elif kind=="s":
            out[i]+=v*(Q(0,1) if g else Q(1))
        elif kind=="x":
            out[i^(1<<a)]+=v
        elif kind=="cx":
            out[i^(g<<pos[1])]+=v
        elif kind=="cz":
            out[i]+=(-1)**(g*((i>>pos[1])&1))*v
        else:
            raise ValueError(G)
    return out

def symp(G,n,label):
    kind,*pos=G
    x,z=label&((1<<n)-1),label>>n
    i=pos[0]
    a,b=(x>>i)&1,(z>>i)&1
    if kind=="h":
        x^=(a^b)<<i
        z^=(a^b)<<i
    elif kind=="s":
        z^=a<<i
    elif kind=="cx":
        j=pos[1]
        x^=a<<j
        z^=((z>>j)&1)<<i
    elif kind=="cz":
        j=pos[1]
        z^=(((x>>j)&1)<<i)^(a<<j)
    return x|(z<<n)

def full(u,v):
    return [a*b for b in v for a in u]
def inner(u,v):
    return sum((a.star()*b for a,b in zip(u,v)),Q())
def norm(u):
    w=inner(u,u)
    assert not w.i
    return w.r
def reduce_state(psi,W,H):
    # Unnormalized vector; groups indexed by complement computational word.
    keep=indices(H,W)
    lost=indices(((1<<W)-1)^H,W)
    rows=[[Q() for _ in range(1<<len(keep))] for _ in range(1<<len(lost))]
    for i,a in enumerate(psi):
        rows[bits(i,lost)][bits(i,keep)]=a
    return rows
def redpurity(rows):
    return sum(norm([inner(a,b)]) for a in rows for b in rows)

def state_weight(x,z):
    # (17,6+6i)/19 is a pure state with Bloch (204,204,217)/361.
    s=(x,z)
    if s==(0,0):
        return F(1)
    return F(217 if s==(0,1) else 204,361)**2

def purity_test(n,t,gate_list):
    allO=(1<<n)-1
    allI=(1<<t)-1
    back={}
    for z in range(1<<(2*n)):
        h=z
        for g in gate_list:
            h=symp(g,n,h)
        assert h not in back
        back[h]=z
    ket=[Q() for _ in range(1<<n)]
    sir=[Q(F(17,19)),Q(F(6,19),F(6,19))]
    cv=[Q(1)]
    for _ in range(t):
        cv=full(cv,sir)
    for i,s in enumerate(cv):
        ket[i]=s
    choi=[Q() for _ in range(1<<(n+t))]
    for x in range(1<<t):
        choi[x|(x<<n)]=Q(1)
    degree=0
    for g in gate_list:
        ket=eapply(g,n,ket)
        choi=eapply(g,n,choi)
        degree+=g[0]=="h"
    assert norm(ket)==2**degree
    assert norm(choi)==2**(degree+t)
    Tbest={}
    counter=0
    for A in range(1<<n):
        L=set()
        kA=0
        a=A.bit_count()
        for z in back:
            zx,zz=z&allO,z>>n
            if ((zx|zz)&(allO^A)):
                continue
            zz,xx=back[z]>>n,back[z]&allO
            if xx&(allO^allI):
                continue
            h=(xx&allI)|((zz&allI)<<t)
            L.add(h)
            if h==0:
                kA+=1
        k=intlog2(kA)
        dim=intlog2(len(L))
        assert dim<=2*(a-k)
        c0=F(0)
        for h in L:
            p=F(1)
            for i in range(t):
                p*=state_weight((h>>i)&1,(h>>(t+i))&1)
            c0+=p
        actual=redpurity(reduce_state(ket,n,A))/2**(2*degree)
        assert actual==F(2)**(k-a)*c0
        dist=[]
        for T in range(1<<t):
            li=intlog2(sum(not (((h&allI)|(h>>t)) & (allI^T)) for h in L))
            E=a+T.bit_count()-k-li
            assert E>=0
            assert redpurity(reduce_state(choi,n+t,A|(T<<n))) == F(2)**(2*(degree+t)-E)
            dist.append(E)
            counter+=1
        e=min(dist)
        winners=[j for j,val in enumerate(dist) if val==e]
        point=allI
        for j in winners:
            point&=j
        assert dist[point]==e
        Tbest[A]=e,point
        best=0
        for picks in product((0,1,2),repeat=t):
            mats=[i+(t if u==2 else 0) for i,u in enumerate(picks) if u]
            if len({bits(h,mats) for h in L})==2**len(mats):
                best=max(best,len(mats))
        assert e==a-k-dim+best
        beta=F(2,5)
        assert max(state_weight(1,0),state_weight(1,1),state_weight(0,1))<beta
        assert actual<=(((1+beta)**2)/2)**e
    for A in Tbest:
        for B in Tbest:
            if A&B==A:
                assert Tbest[A][1]&Tbest[B][1]==Tbest[A][1]
            if not (A&B):
                assert not (Tbest[A][1]&Tbest[B][1])
    return ket,choi,degree,Tbest,counter,cv

def orthogonalize(G):
    # Exact nonnormalized orthogonal basis. No square roots needed.
    basis=[]
    for g in G:
        v=list(g)
        for b in basis:
            z=inner(b,v)/norm(b)
            v=[p-z*q for p,q in zip(v,b)]
        if norm(v):
            basis.append(v)
    return basis

def recover_terms(n,t,S,choi,Tbest):
    N=n+t
    T=Tbest[S][1]
    Y=S|(T<<n)
    Z=((1<<N)-1)^Y
    root_b=orthogonalize(reduce_state(choi,N,Y))
    assert len(root_b)==2**Tbest[S][0]
    out=[Q(F(3,5)),Q(0,F(4,5))]
    src=[Q(F(17,19)),Q(F(6,19),F(-6,19))]
    # Product data factors on the conjugated reference, arbitrary product
    # measurement vector on output. Flags can have different local values.
    def lp(H):
        p=[Q(1)]
        for i in indices(H,N):
            p=full(p,src if i>=n else out)
        return p

    @lru_cache(None)
    def tree(A):
        mask=A|(Tbest[A][1]<<n)
        sector=orthogonalize(reduce_state(choi,N,mask))
        assert len(sector)==2**Tbest[A][0]
        if not (A&(A-1)):
            assert mask.bit_count()<=Tbest[A][0]+2
            return mask,sector,[inner(lp(mask),x) for x in sector]
        A0=A&(-A)
        A1=A^A0
        m0,b0,a0=tree(A0)
        m1,b1,a1=tree(A1)
        bmask=mask^(m0|m1)
        assert m0&m1==0 and not (bmask&((1<<n)-1))
        assert bmask.bit_count()<=Tbest[A][0]+Tbest[A0][0]+Tbest[A1][0]
        order=indices(mask,N)
        find=lambda mask2:[order.index(i) for i in indices(mask2,N)]
        j0,j1,j2=find(m0),find(m1),find(bmask)
        p=lp(bmask)
        ans=[]
        for v in sector:
            s=Q(0)
            for x,l in enumerate(b0):
                for y,r in enumerate(b1):
                    for j,z in enumerate(p):
                        coeff=sum((w*l[bits(i,j0)].star()*r[bits(i,j1)].star()
                                   for i,w in enumerate(v) if bits(i,j2)==j),Q())
                        s+=coeff*a0[x]*a1[y]*z.star()/ (norm(l)*norm(r))
            assert s==inner(lp(mask),v)
            ans.append(s)
        return mask,sector,ans

    _,bb,A=tree(S)
    assert bb==root_b
    # Paired residual vectors for this nonnormalized orthogonal basis.
    yr,zr=indices(Y,N),indices(Z,N)
    other=[]
    for b in root_b:
        vec=[Q() for _ in range(1<<len(zr))]
        for i,c in enumerate(choi):
            vec[bits(i,zr)]+=b[bits(i,yr)].star()*c/norm(b)
        other.append(vec)
    J=Z&(((1<<t)-1)<<n)
    O=Z&((1<<n)-1)
    lJ=[zr.index(i) for i in indices(J,N)]
    lO=[zr.index(i) for i in indices(O,N)]
    yy=lp(J)
    proj=[]
    for vv in other:
        z=[Q() for _ in range(1<<len(lO))]
        for i,u in enumerate(vv):
            z[bits(i,lO)]+=yy[bits(i,lJ)].star()*u
        proj.append(z)
        assert norm(z)*2**J.bit_count()<=len(other)*norm(vv)
    for v in range(len(proj)):
        for w in range(v):
            for k in (Q(1),Q(-1),Q(0,1),Q(0,-1)):
                ov=[a+k*b for a,b in zip(other[v],other[w])]
                pv=[a+k*b for a,b in zip(proj[v],proj[w])]
                assert norm(pv)*2**J.bit_count()<=len(other)*norm(ov)
    merged=[sum((A[i]*v[j] for i,v in enumerate(proj)),Q())
            for j in range(1<<len(lO))]
    return norm(merged),len(proj)

rng=Random(561902)
allcount=0
allcut=0
maxD=0
for n,t in [(2,0),(2,1),(3,2),(3,3),(4,2)]:
    for trial in range(3):
        gates=[]
        for _ in range(8):
            k=rng.choice(("h","s","x","cx","cz"))
            seq=rng.sample(range(n),2 if k in ("cx","cz") else 1)
            gates.append((k,*seq))
        if n==4 and t==2 and trial==0:
            gates=[('cx',0,1),('h',2),('cx',2,3)]
        ket,choi,h,data,cnt,cv=purity_test(n,t,gates)
        allcount+=cnt
        choices={1,(1<<n)-1,(1<<(n-1))-1}
        if n>=3:
            choices.add(5)
        for S in choices:
            if not S:
                continue
            K=indices(S,n)
            O=indices(((1<<n)-1)^S,n)
            test=[Q(1)]
            for _ in K:
                test=full(test,[Q(F(3,5)),Q(0,F(4,5))])
            direct=[Q() for _ in range(1<<len(O))]
            for x,z in enumerate(ket):
                direct[bits(x,O)]+=test[bits(x,K)].star()*z
            val,D=recover_terms(n,t,S,choi,data)
            assert val==norm(direct)
            maxD=max(maxD,D)
            allcut+=1

assert maxD>=4
print("PASS",allcount,"exact subset entropy/purity tests;",allcut,
      "consistent Choi tree and partial contractions; max Schmidt dimension",maxD)
