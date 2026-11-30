"""Bit-sliced signed Gaussian census on exact binary phase truth masks."""
if not __debug__:
    raise RuntimeError("Run Python in normal mode, not -O.")
import sys
from collections import Counter,defaultdict
from itertools import combinations
from fractions import Fraction as F
from random import Random
from time import monotonic
from verify_factor_terminal_cubic_blocks import affine, average, gauss, ix, mul, out, rank, sample_poly, subst
from verify_factor_signed_role_contraction import OLD, NEW, residual
from verify_factor_constrained_activation_hulls import CHART, qmatrix

def fgauge(f,W):
    Wm=sum(1<<i for i in W)
    q=set()
    R=set()
    L=[set() for _ in W]
    idx={p:i for i,p in enumerate(W)}
    for t in f:
        x,y=t&Wm,t&~Wm
        if not x:
            R.add(t)
        elif not y:
            q.add(sum(1<<idx[i] for i in ix(x)))
        else:
            assert x.bit_count()==1
            L[idx[next(ix(x))]].add(y)
    assert len(W)%2==0 and all(t.bit_count()<=2 for t in q)
    B=qmatrix(q,len(W));assert rank(B)==len(W)
    H=[set() for _ in W]
    for j,v in enumerate(L):
        col,free=affine(((b,int(i==j)) for i,b in enumerate(B)),len(W))
        assert not free
        for i in ix(col):H[i]^=v
    wt=gauss(q);assert abs(wt)==F(1,1<<(len(W)//2))
    return R^subst(q,H),wt

def residuals():
    for w,patterns,src in ((9,OLD,0),(12,NEW,1)):
        n,f,gamma=residual(w,patterns,src,6)
        W,Z=CHART[w]
        Y=sorted(set(range(n))-set(W)-set(Z))
        assert n==len(W)+len(Y)+len(Z)
        G,scale=fgauge(f,W)
        assert scale==F(1,1<<(len(W)//2))
        lookup={v:i for i,v in enumerate(Y+Z)}
        g={sum(1<<lookup[i] for i in ix(t)) for t in G}
        assert max((t&((1<<len(Y))-1)).bit_count() for t in g)<=2
        assert max((t>>len(Y)).bit_count() for t in g)<=2
        yield w,g,len(Y),len(Z),gamma-len(W)//2

def truthvar(i,b):
    assert b>=3
    if i<3:return int.from_bytes(bytes(([0xaa,0xcc,0xf0][i],))*(1<<(b-3)),'little')
    k=1<<(i-3)
    return int.from_bytes((b'\x00'*k+b'\xff'*k)*(1<<(b-i-1)),'little')

class Tables:
    def __init__(self,f,y,z,b):
        assert b<=y
        self.y,self.z,self.b=y,z,b
        self.context=defaultdict(set)
        for t in f:
            yu,zo=t&((1<<y)-1),t>>y
            assert zo.bit_count()<=2
            self.context[zo].add((yu&((1<<b)-1),yu>>b))
        self.ones=(1<<(1<<b))-1
        if b>=3:
            V=[truthvar(i,b) for i in range(b)]
        else:
            V=[sum(1<<s for s in range(1<<b) if (s>>i)&1) for i in range(b)]
        self.bits={0:self.ones}
        for v in set(a for a,h in set().union(*self.context.values())):
            t=self.ones
            for j in ix(v):t&=V[j]
            self.bits[v]=t
    def get(self,p):
        assert 0<=p<(1<<(self.y-self.b))
        val={}
        for u,T in self.context.items():
            s=0
            for a,h in T:
                if h&p==h:s^=self.bits[a]
            if s:val[u]=s
        const=val.get(0,0)
        linear=[val.get(1<<i,0) for i in range(self.z)]
        mat=[[0]*self.z for i in range(self.z)]
        for i,j in combinations(range(self.z),2):mat[i][j]=mat[j][i]=val.get((1<<i)|(1<<j),0)
        return const,linear,mat

def bitsigned(tables,prefix):
    const,line,M=tables.get(prefix)
    d=len(line);live=tables.ones;hist=[]
    def swap(i,j,mask):
        if i==j:return
        h=(line[i]^line[j])&mask
        line[i]^=h
        line[j]^=h
        for k in range(first,d):
            if k==i or k==j:continue
            h=(M[i][k]^M[j][k])&mask
            if h:
                M[i][k]^=h;M[k][i]=M[i][k]
                M[j][k]^=h;M[k][j]=M[j][k]
    for first in range(0,d+1,2):
        todo=live
        for j in range(first,d-1):
            r=0
            for k in range(j+1,d):r|=M[j][k]
            m=r&todo
            if m:
                swap(first,j,m)
                todo^=m
                if not todo:break
        # Here todo consists exactly of assignments whose residual polar is zero.
        bad=0
        for l in line[first:]:bad|=l
        z=todo&bad
        done=todo^z
        n=done&const
        hist.append(((done^n).bit_count(),n.bit_count(),z.bit_count()))
        live^=todo
        if not live:break
        need=live
        second=first+1
        for j in range(second,d):
            mask=M[first][j]&need
            if mask:
                swap(second,j,mask)
                need^=mask
                if not need:break
        assert not need and M[first][second]&live==live
        ll,rr=line[first],line[second]
        const^=ll&rr
        for j in range(second+1,d):
            x,y=M[first][j],M[second][j]
            line[j]^=(x&rr)^(y&ll)^(x&y)
            for k in range(j+1,d):
                M[j][k]^=(x&M[second][k])^(y&M[first][k])
                M[k][j]=M[j][k]
    assert sum(sum(r) for r in hist)==1<<tables.b
    return hist

def scalar(P):
    """Independent normal-form pair removal also records the terminated zero rank."""
    p=set(P);k=0
    while (u:=next((v for v in p if v.bit_count()==2),None)) is not None:
        a=u&-u;b=u^a
        L={v^a for v in p if v&u==a}
        R={v^b for v in p if v&u==b}
        p={v for v in p if not v&u}^mul(L,R)
        k+=1
    return k,(2 if p-{0} else int(0 in p))

def addhist(dst,h0):
    for j,r in enumerate(h0):
        for s,v in enumerate(r):dst[j][s]+=v

def sanity():
    g=Random(384)
    count=0
    for tr in range(112):
        y,z=g.randrange(0,6),g.randrange(0,7)
        f={t for t in sample_poly(y+z,g,3) if (t>>y).bit_count()<=2}
        b=g.randrange(y+1)
        T=Tables(f,y,z,b)
        hc=[[0,0,0] for j in range(z//2+1)]
        for p in range(1<<(y-b)):addhist(hc,bitsigned(T,p))
        hd=[[0,0,0] for j in range(z//2+1)]
        for yy in range(1<<y):
            g0=set()
            for t in f:
                if t&((1<<y)-1)&yy==t&((1<<y)-1):
                    g0.symmetric_difference_update({t>>y})
            j,s=scalar(g0)
            hd[j][s]+=1
            v=average(g0,z)
            assert v==(F(0) if s==2 else F(1-2*s,1<<j))
        assert hc==hd
        count+=1
    return count

def census(f,y,z,phys,b=None,limit=None):
    b=min(y,19) if b is None else b
    T=Tables(f,y,z,b);h=[[0,0,0] for j in range(z//2+1)]
    num=1<<(y-b)
    if limit is not None:num=min(num,limit)
    for i in range(num):addhist(h,bitsigned(T,i))
    total=F(1<<phys,1<<y)
    signed=total*sum(F(x-y,1<<j) for j,(x,y,k) in enumerate(h))
    absolute=total*sum(F(x+y,1<<j) for j,(x,y,k) in enumerate(h))
    assert sum(sum(r) for r in h)==num*(1<<b)
    return h,signed,absolute

EXPECTED={
 9:(7,[[16,32,20256],[468,331,350972],[1766,1452,843426],
       [5381,4871,663500],[5267,5085,181553],[1513,1494,9617],[79,73,0]],
       F(3309,8192),F(104859,16384)),
 12:(8,[[4,12,176112],[252,248,3017484],[2815,2506,15907575],
     [14737,13702,34596449],[52246,48768,40813896],[115325,112829,27709173],
     [161728,159506,9707368],[95653,94833,1338179],[18759,18563,39006]],
     F(34425,131072),F(3231687,262144))
}

def reverse_data(f,y,z):
    return {sum(1<<(i if i<y else 2*y+z-1-i) for i in ix(t)) for t in f}

if __name__=="__main__":
    args=sys.argv[1:]
    assert all(x in {"--quick","--cross-check"} for x in args)
    print("exact independent scalar and brute sign checks:",sanity(),flush=True)
    for w,f,y,z,phys in residuals():
        if "--quick" in args and w==12:continue
        time=monotonic()
        print("starting actual echo",w,"phase terms",len(f),"flags,data,physical exponent",y,z,phys,flush=True)
        count,signed,absolute=census(f,y,z,phys)
        first,e,p,q=EXPECTED[w]
        assert count==[[0,0,0]]*first+e
        assert signed==p and absolute==q
        print("rank/sign census",w,(count,signed,absolute),"seconds",round(monotonic()-time,3),flush=True)
        if "--cross-check" in args:
            alt=census(reverse_data(f,y,z),y,z,phys,b=min(y,18))
            assert alt==(count,signed,absolute)
            print("reversed data pivots and different batching PASS:",w,flush=True)
    print("exact signed Gaussian census: PASS")
