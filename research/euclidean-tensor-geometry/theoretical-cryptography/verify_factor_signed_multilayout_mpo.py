"""Signed readout-moment intervals with a separate exact MPO/layout per moment."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import isqrt
from random import Random
from statistics import median
from time import perf_counter
import sys
import numpy as np
from verify_factor_modular_readout_mpo import Train, Refusal, gate
from verify_factor_nonflat_matching_gram import matchings, phase
from verify_factor_alternating_fourier_frame import run as fast
from verify_factor_paired_suffix_sectors import refexact
from verify_factor_two_bank_readout_cone import baseline

if not __debug__:raise RuntimeError("Use ordinary Python mode.")
WORDS=(1,3,5,7)
SCHEDULE=WORDS+(2,4,6)
BUDGET=F(1,20)

def chi(m,s):
    return 1-2*((m&s).bit_count()&1)
def objective(s):
    return chi(1,s)*(1-2*((s&6)==6))
def triple(M,n,d):
    t=n//2
    return (t,)+tuple(x for x in next(g for g in M[(d-1)%len(M)] if t in g) if x!=t)

def solve(A,b):
    """Exact square linear system; return None on a singular basis."""
    T=[[F(q) for q in row]+[F(y)] for row,y in zip(A,b)];k=len(T)
    for j in range(k):
        i=next((i for i in range(j,k) if T[i][j]),None)
        if i is None:return None
        T[i],T[j]=T[j],T[i];v=T[j][j]
        T[j]=[w/v for w in T[j]]
        for i in range(k):
            if i!=j and T[i][j]:
                v=T[i][j];T[i]=[u-v*w for u,w in zip(T[i],T[j])]
    return tuple(row[-1] for row in T)

@lru_cache(None)
def duals(keys):
    """Data-independent dual candidates; verify all eight pointwise signs."""
    lower=set();upper=set()
    for ss in combinations(range(8),len(keys)):
        lam=solve([[chi(m,s) for m in keys] for s in ss],[objective(s) for s in ss])
        if lam is None:continue
        z=[sum(a*chi(m,s) for a,m in zip(lam,keys))-objective(s) for s in range(8)]
        if max(z)<=0:lower.add(lam)
        if min(z)>=0:upper.add(lam)
    assert lower and upper
    return sorted(lower),sorted(upper)

def bounds(moments,verify=True):
    """LP certificate from only supplied moments (no state vector or final value)."""
    assert all(1<=k<8 for k in moments)
    keys=(0,)+tuple(sorted(moments))
    def as_interval(v):
        a,b=map(F,v if isinstance(v,tuple) else (v,v))
        assert -1<=a<=b<=1
        return a,b
    ys=((F(1),F(1)),)+tuple(as_interval(moments[i]) for i in keys[1:])
    def low(lam):return sum(min(x*a,x*b) for x,(a,b) in zip(lam,ys))
    def high(lam):return sum(max(x*a,x*b) for x,(a,b) in zip(lam,ys))
    weights={1:F(1,2),3:F(1,2),5:F(1,2),7:F(-1,2)}
    complete=all(m in moments for m in WORDS)
    exact=all(a==b for m,(a,b) in zip(keys,ys) if m in WORDS)
    direct=tuple(weights.get(m,F(0)) for m in keys)
    if complete and exact:L=U=direct
    else:
        ls,us=duals(keys)
        one=(F(1),)+(F(0),)*(len(keys)-1)
        ls=ls+[tuple(-x for x in one)];us=us+[one]
        if complete:ls.append(direct);us.append(direct)
        L=max(ls,key=low);U=min(us,key=high)
    lo,hi=low(L),high(U)
    if verify:
        assert -1<=lo<=hi<=1
        for s in range(8):
            assert sum(x*chi(m,s) for m,x in zip(keys,L))<=objective(s)
            assert sum(x*chi(m,s) for m,x in zip(keys,U))>=objective(s)
    return lo,hi,(keys,L,U)

class One(Train):
    """A single Walsh moment. There are no contractions between moments."""
    def __init__(self,n,M,d,cap,mask,S,bias):
        self.p=S[0][0];self.S=[S[0][1],S[1][1]];assert S[1][0]==self.p
        self.n,self.M,self.d,self.cap=n,M,d,cap
        self.deadline=perf_counter()+6;self.bank=d-1;self.step='terminal'
        self.high=self.pressure=self.moves=self.merges=0
        self.ord=[x for j,x in enumerate(triple(M,n,d)) if mask>>j&1]
        codes=[c for j,c in enumerate((2,1,1)) if mask>>j&1]
        self.tt=[]
        for c in codes:
            X=np.zeros((1,4,1),dtype=np.int64);X[0,c,0]=1;self.tt.append(X)
        self.operator_cells=sum(x.size for x in self.S)
        self.observe();self.reached=d-1;self.bias=bias;self.turns=[]
    def order(self,G):
        """Minimal physical swaps with consecutive eligible triples and stable spectators."""
        pos={x:i for i,x in enumerate(self.ord)}
        G=[tuple(sorted(g,key=pos.get)) for g in G]
        taken={x for g in G for x in g};R=[x for x in self.ord if x not in taken]
        move=lambda g,h:sum(pos[x]>pos[y] for x in g for y in h)
        W=[[move(g,h) for h in G] for g in G]
        K=[[move((x,),g) for g in G] for x in R]
        B=[[move(g,R[k:]) for k in range(len(R)+1)] for g in G]
        @lru_cache(None)
        def dp(mask,k):
            if not mask:return 0,tuple(R[k:])
            options=[];J=[j for j in range(len(G)) if mask>>j&1]
            if k<len(R):
                w,l=dp(mask,k+1)
                options.append((w+sum(K[k][i] for i in J),(R[k],)+l))
            for j in J:
                w,l=dp(mask^(1<<j),k)
                options.append((w+B[j][k]+sum(W[j][i] for i in J if i!=j),G[j]+l))
            return min(options,key=lambda z:(z[0],tuple(-w for w in z[1]) if self.bias else z[1]))
        return dp((1<<len(G))-1,0),G
    def extract(self):
        for j in range(self.d-2,-1,-1):
            self.bank=j
            axis=(2,3) if j&1 else (1,3)
            eligible={x for x,Q in zip(self.ord,self.tt) if np.any(Q[:,axis,:])}
            G=[g for g in self.M[j%len(self.M)] if eligible.intersection(g)]
            if G:
                for x in sorted({x for g in G for x in g}-set(self.ord)):
                    I=np.zeros((1,4,1),dtype=np.int64);I[0,0,0]=1
                    self.ord.append(x);self.tt.append(I)
                self.observe()
                (swaps,out),Gs=self.order(G);old=self.moves
                for i,x in enumerate(out):
                    a=self.ord.index(x)
                    while a>i:self.swap(a-1);a-=1
                assert self.moves-old==swaps
                for g in Gs:
                    i=self.ord.index(g[0]);assert tuple(self.ord[i:i+3])==g
                    self.apply(i)
            self.turns.append((j,tuple(self.ord)))
            self.reached=j
        V=np.ones(1,dtype=np.int64)
        for X in self.tt:V=(V@((X[:,0,:]+X[:,1,:])%self.p))%self.p
        return int(V[0])

def prime_list(B):
    out=[];prod=1
    for p in range(65521,3,-2):
        if any(p%q==0 for q in range(3,isqrt(p)+1,2)):continue
        out.append(p);prod*=p
        if prod>1<<(B+1):return out
    raise AssertionError('no adequate CRT prime family')

def read_moment(n,M,d,cap,mask,data,reverse=False):
    assert d%2==0 and 2<=d<=20
    # The adjoint of one CCZ has coefficients in (1/2) Z in this basis.
    B=(d-1)*(n//3);D=1<<B
    N,P=0,1;stats=[]
    for p in data['ps']:
        if p not in data:
            S=[gate(p,False),gate(p,True)]
            assert set(map(int,np.unique(S)))<={0,1,p-1,(p+1)//2,(p-1)//2}
            data[p]=list(zip([p,p],S))
        T=One(n,M,d,cap,mask,data[p],bool((mask.bit_count()+(mask>>2))%2)^reverse)
        try:v=T.extract()
        except Refusal as e:
            return None,(stats,(T.reached,T.bank,T.step,e.args,T.high,T.pressure,T.moves,T.merges,tuple(T.turns)))
        stats.append((v,T.high,T.pressure,T.moves,T.merges))
        N+=P*((v*D-N)*pow(P,-1,p)%p);P*=p
    assert P>2*D
    if 2*N>P:N-=P
    assert abs(N)<=D
    return F(N,D),(stats,None)

def attempt(n,M,d,cap,reverse=False,do_all=False):
    assert n%3==0
    M0={};data={'ps':prime_list((d-1)*(n//3))};out=[];result=bounds(M0)
    for mask in SCHEDULE:
        start=perf_counter()
        v,log=read_moment(n,M,d,cap,mask,data,reverse)
        if v is not None:
            M0[mask]=v;result=bounds(M0)
        out.append((mask,perf_counter()-start,v,log))
        if not do_all and result[1]-result[0]<=2*BUDGET:break
    ok=result[1]-result[0]<=2*BUDGET
    return (result,M0,out,ok)

def signed_masses(n,M,d):
    """Exact independent diagnostic only, never called from attempt/read_moment."""
    X=np.arange(1<<n,dtype=np.int32);A=np.ones(len(X),dtype=np.int64);h=0
    D=[phase(X,g).astype(np.int8) for g in M]
    for j in range(d-1):
        if not j&1:
            A*=D[j%len(M)];continue
        R=A.reshape((2,)*n)
        for g in M[j%len(M)]:
            pieces=[]
            for i in range(8):
                idx=[slice(None)]*n
                for k,w in enumerate(g):
                    b=(i>>k)&1;idx[n-1-w]=slice(b,b+1)
                pieces.append(R[tuple(idx)])
            assert np.max(np.abs(A))<1<<56
            w=pieces[0].copy()
            for i,a in enumerate(pieces[1:],1):
                if i.bit_count()&1:w-=a
                else:w+=a
            for i,q in enumerate(pieces):
                q*=4
                if i.bit_count()&1:q+=w
                else:q-=w
            h+=2
            while h and not np.any(A&1):A//=2;h-=1
    t,u,v=triple(M,n,d)
    for w in (u,v):
        assert np.max(np.abs(A))<1<<60
        R=A.reshape(-1,2,1<<w);a=R[:,0,:].copy();b=R[:,1,:].copy()
        R[:,0,:]=a+b;R[:,1,:]=a-b
    labels=((X>>t)&1)+2*((X>>u)&1)+4*((X>>v)&1)
    P=[F(sum(int(x)**2 for x in A[labels==i]),1<<(n+2*h+2)) for i in range(8)]
    assert min(P)>=0 and sum(P)==1
    return P

def omit_one(P,mask):
    """Minimum possible width in bias even with all *other* moments exact."""
    assert mask in WORDS
    r=min(P[s] for s in range(8) if chi(mask,s)==1)
    l=min(P[s] for s in range(8) if chi(mask,s)==-1)
    a=[P[s]-r*chi(mask,s) for s in range(8)]
    b=[P[s]+l*chi(mask,s) for s in range(8)]
    for z in (a,b):
        assert min(z)==0 and sum(z)==1
        for j in range(8):
            if j!=mask:assert sum((z[s]-P[s])*chi(j,s) for s in range(8))==0
    vv=sorted(sum(P[s]*objective(s) for s in range(8)) for P in (a,b))
    assert vv[1]-vv[0]==4*(r+l)
    return tuple(vv)

def self_test():
    R=Random(980311);counts=[0,0]
    for n in (3,6):
        for _ in range(6):
            M=[]
            for j in range(3):
                a=R.sample(range(n),n);M.append([tuple(a[i:i+3]) for i in range(0,n,3)])
            d=R.choice((2,4,6,8))
            result,ms,log,ok=attempt(n,M,d,1<<20,do_all=True)
            P=signed_masses(n,M,d);truth=sum(P[s]*objective(s) for s in range(8))
            assert ok and len(ms)==7 and result[:2]==(truth,truth)
            assert truth==F(baseline(n,M,d))
            assert ms=={m:sum(P[s]*chi(m,s) for s in range(8)) for m in SCHEDULE}
            E=F(1,100)
            loose={m:(max(F(-1),ms[m]-E),min(F(1),ms[m]+E)) for m in WORDS}
            l,u,_=bounds(loose)
            assert l<=truth<=u and u-l<=4*E
            for m in WORDS:
                q={k:v for k,v in ms.items() if k!=m}
                assert bounds(q)[:2]==omit_one(P,m);counts[1]+=1
            counts[0]+=1
    return counts

def bench(n,d):
    def trial():
        duals.cache_clear()
        return attempt(n,matchings(n),d,1<<n)
    forward=[];candidate=[];first=[]
    for j in range(9):
        for k in (j&1,(j&1)^1):
            t=perf_counter()
            if k:
                r=trial();candidate.append(perf_counter()-t);first.append(r[2][0][1])
            else:
                f=fast(n,matchings(n),d,True);forward.append(perf_counter()-t)
                assert abs(F(f[0])-refexact(n))<=f[1]
    result,ms,log,ok=r
    print(n,d,'interval',result[:2],'done',sorted(ms),'success',ok,flush=True)
    print('median full, candidate, first Z branch ms',*(1000*median(T) for T in (forward,candidate,first)),flush=True)
    for mask,_,v,z in log:
        stats,fail=z
        if fail:
            reach,j,step,reasons,H,Q,w,g,orders=fail
            print('branch',mask,'residues',len(stats),'reached/refused',reach,j,step,reasons,'peak cells',H,Q,
                  'swaps/gates',w,g,'last order',orders[-1] if orders else None,flush=True)
    for cap,rev in ((1<<n,True),(4<<n,False)):
        t=perf_counter();s=attempt(n,matchings(n),d,cap,rev)
        print('alternate',n,cap,rev,'seconds',perf_counter()-t,
              'completed',sorted(s[1]),'per-mask reach',[(m,z[1][0] if z[1] else 0) for m,_,_,z in s[2]],flush=True)
    P=signed_masses(n,matchings(n),d);B=sum(P[s]*objective(s) for s in range(8))
    assert B==refexact(n)
    print('independent exact masses',P,flush=True)
    for m in WORDS:
        lo,hi=omit_one(P,m)
        a={j:sum(P[s]*chi(j,s) for s in range(8)) for j in SCHEDULE if j!=m}
        assert bounds(a)[:2]==(lo,hi)
        print('one omitted',m,'lo hi width',float(lo),float(hi),float(hi-lo),flush=True)
    print('exact audit bias',B,flush=True)

if __name__=='__main__':
    assert sys.argv[1:] in ([],['--test'])
    if sys.argv[1:]:print('independent end-to-end controls and omitted-term checks',self_test(),flush=True)
    for n,d in ((15,16),(18,10)):bench(n,d)
