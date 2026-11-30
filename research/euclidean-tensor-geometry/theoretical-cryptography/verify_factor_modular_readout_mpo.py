"""Exact modular Heisenberg MPO on the actual alternating-frame readout."""
import sys
from fractions import Fraction as F
from math import isqrt
from random import Random
from functools import lru_cache
from time import perf_counter
from statistics import median
import numpy as np
from verify_factor_nonflat_matching_gram import matchings,phase
from verify_factor_two_bank_readout_cone import baseline
from verify_factor_alternating_fourier_frame import run as fast
if not __debug__:raise RuntimeError("Use ordinary Python mode.")

def bits(code):
    ds=[(code>>(2*(2-j)))&3 for j in range(3)]
    return sum((x&1)<<j for j,x in enumerate(ds)),sum((x>>1)<<j for j,x in enumerate(ds))
def which(a,b):
    return sum((((a>>j)&1)+2*((b>>j)&1))<<(2*(2-j)) for j in range(3))

def gate(p,reflect):
    S=np.zeros((64,64),dtype=np.int64);iv=pow(8,-1,p)
    for k in range(64):
        a,b=bits(k);pref=1
        if reflect:pref=(-1)**((a&b).bit_count()&1);a,b=b,a
        for g in range(8):
            c=sum((-1)**(int(x==7)+int((x^a)==7)+((x&g).bit_count()&1)) for x in range(8))
            if not c:continue
            u,v=a,b^g;sg=pref
            if reflect:sg*=(-1)**((u&v).bit_count()&1);u,v=v,u
            S[which(u,v),k]=(sg*c*iv)%p
    assert np.array_equal((S.T@S)%p,np.eye(64,dtype=np.int64))
    return S

def terminal(M,n,d,p):
    t=n//2;u,v=[q for q in next(g for g in M[(d-1)%len(M)] if t in g) if q!=t]
    steps=[t,u,v];S=np.zeros((4,4,4),dtype=np.int64)
    a=2 if (d-1)&1 else 1
    b=1 if (d-1)&1 else 2
    for i in (0,1):
        for j in (0,1):S[a,b*i,b*j]=((-1)**(i*j)*pow(2,-1,p))%p
    return steps,S

class Refusal(Exception):pass

class Train:
    def __init__(self,M,n,d,p,cap,timeout,order_bias):
        self.p=p;self.cap=cap;self.n=n;self.M=M;self.d=d;self.deadline=perf_counter()+timeout
        self.ord=[];self.tt=[];self.bank=d-1;self.step="terminal";self.moves=0
        self.merges=0;self.high=0;self.pressure=0;self.back=[];self.bias=order_bias;self.orders=[]
        self.S=[gate(p,False),gate(p,True)]
        self.ord,T=terminal(M,n,d,p)
        self.operator_cells=sum(x.size for x in self.S)
        self.tt=self.split3(T,1,1)
        self.observe();self.boundary(d-1)

    def boundary(self,j):
        rest=[i for i in range(self.n) if i not in self.ord]
        self.orders.append((j,tuple(self.ord+rest),self.live()))

    def live(self):return sum(x.size for x in self.tt)
    def observe(self):
        self.high=max(self.high,self.live())
        if self.high>self.cap:raise Refusal('core tensors',self.high)
    def budget(self,n,stage):
        q=self.live()+self.operator_cells+n
        self.pressure=max(q,self.pressure)
        if q>self.cap:raise Refusal(stage,q)
        if perf_counter()>self.deadline:raise Refusal('time cap',q)

    def split(self,T):
        p=self.p;m,n=T.shape
        # Input, residual, simultaneous outer-update temporary(s), and
        # factor columns all count. Modular rank is obtained exactly.
        self.budget(4*m*n+m+n,'rank factor allocation')
        B=T.copy();L=[];R=[]
        while True:
            nz=np.flatnonzero(np.any(B,axis=0))
            if not len(nz):break
            j=int(nz[0]);i=int(np.flatnonzero(B[:,j])[0]);v=B[i].copy()
            z=(B[:,j]*pow(int(v[j]),-1,p))%p
            self.budget(4*m*n+(len(L)+3)*(m+n),'rank factors')
            B-=(z[:,None]*v[None,:])%p;B%=p
            L.append(z);R.append(v)
        if not L:return np.zeros((m,1),dtype=np.int64),np.zeros((1,n),dtype=np.int64)
        return np.column_stack(L),np.stack(R)

    def split3(self,T,a,b):
        X,Y=self.split(T.reshape(4*a,16*b))
        r=X.shape[1]
        P,Q=self.split(Y.reshape(r*4,4*b))
        s=P.shape[1]
        return [X.reshape(a,4,r),P.reshape(r,4,s),Q.reshape(s,4,b)]

    def blend(self,A,B):
        a,k,b=A.shape;c,l,d=B.shape;assert b==c
        assert b*(self.p-1)**2<1<<63
        T=A.reshape(a*k,b)@B.reshape(b,l*d);T%=self.p
        return T.reshape(a,k,l,d)

    def swap(self,i):
        a,k,b=self.tt[i].shape;c,l,d=self.tt[i+1].shape
        self.step=f'swap {self.ord[i]},{self.ord[i+1]}'
        self.budget(6*a*k*l*d,'swap merge')
        T=self.blend(self.tt[i],self.tt[i+1]).transpose(0,2,1,3)
        X,Y=self.split(T.reshape(a*l,k*d));r=X.shape[1]
        self.tt[i:i+2]=[X.reshape(a,l,r),Y.reshape(r,k,d)]
        self.ord[i:i+2]=reversed(self.ord[i:i+2]);self.moves+=1;self.observe()

    def apply(self,i):
        Q=[tuple(self.ord[i:i+3]),self.bank]
        self.step=f'bank {Q[1]} gate {Q[0]}'
        a,_,b=self.tt[i].shape;c,_,d=self.tt[i+1].shape;e,_,f=self.tt[i+2].shape
        assert b==c and d==e
        self.budget(6*a*64*f+2*a*16*d,'three-site merge')
        T=self.blend(self.tt[i],self.tt[i+1]).reshape(a,16,d)
        T=self.blend(T,self.tt[i+2]).reshape(a,64,f)
        S=self.S[self.bank&1]
        T1=np.einsum('ij,ajb->aib',S,T,dtype=np.int64,optimize=True)%self.p
        self.tt[i:i+3]=self.split3(T1,a,f);self.merges+=1;self.observe()

    def grouping(self,G):
        ranks={x:i for i,x in enumerate(self.ord)}
        G=[tuple(sorted(g,key=ranks.get)) for g in G];m=len(G)
        W=[[sum(ranks[u]>ranks[v] for u in g for v in h) for h in G] for g in G]
        @lru_cache(None)
        def dp(mask):
            if not mask:return 0,()
            cmd=[]
            for j in range(m):
                if mask>>j&1:
                    z=mask^(1<<j);c,seq=dp(z)
                    cmd.append((c+sum(W[j][k] for k in range(m) if z>>k&1),(j,)+seq))
            return min(cmd,key=lambda v:(v[0],tuple((-1 if self.bias else 1)*q for q in v[1])))
        swaps,seq=dp((1<<m)-1)
        return swaps,[x for j in seq for x in G[j]]

    def extract(self):
        for j in range(self.d-2,-1,-1):
            self.bank=j;act=set(self.ord)
            G=[g for g in self.M[j%len(self.M)] if act&set(g)]
            new=sorted({x for g in G for x in g}-act)
            for x in new:
                z=np.zeros((1,4,1),dtype=np.int64);z[0,0,0]=1
                self.ord.append(x);self.tt.append(z)
            ns,out=self.grouping(G);old=self.moves
            for i,x in enumerate(out):
                a=self.ord.index(x)
                while a>i:self.swap(a-1);a-=1
            assert self.moves-old==ns
            for k in range(0,len(self.ord),3):self.apply(k)
            self.back.append((j,len(self.ord),self.live(),max(t.shape[2] for t in self.tt)));self.boundary(j)
        V=np.ones(1,dtype=np.int64)
        for X in self.tt:V=(V@((X[:,0,:]+X[:,1,:])%self.p))%self.p
        return int(V[0])


def static_order(M,d,n,mode=0):
    if mode==0:return list(range(n))
    def score(o):
        I={x:i for i,x in enumerate(o)}
        return sum(max(I[x] for x in g)-min(I[x] for x in g) for j in range(d-1) for g in M[j%len(M)])
    return min([list(range(n))]+[[x for g in G for x in g] for G in M],key=score)

class Nonswap(Train):
    def __init__(self,M,n,d,p,cap,timeout,bias):
        super().__init__(M,n,d,p,cap,timeout,bias)
        for x in sorted(set(range(n))-set(self.ord)):
            u=np.zeros((1,4,1),dtype=np.int64);u[0,0,0]=1
            self.ord.append(x);self.tt.append(u)
        order=static_order(M,d,n,bias)
        for i,x in enumerate(order):
            j=self.ord.index(x)
            while j>i:self.swap(j-1);j-=1
        self.sites={x:i for i,x in enumerate(self.ord)}
        self.orders=[];self.boundary(d-1)
        self.v=[self.supercore(S) for S in self.S]
        self.operator_cells+=sum(X.size for V in self.v for X in V)
        self.sizes=[[(T.shape[0],T.shape[-1]) for T in V] for V in self.v]

    def supercore(self,S):
        X=S.reshape((4,)*6).transpose(0,3,1,4,2,5).reshape(16,256)
        A,B=self.split(X);a=A.shape[1]
        C,D=self.split(B.reshape(a*16,16));b=C.shape[1]
        return [A.reshape(1,4,4,a),C.reshape(a,4,4,b),D.reshape(b,4,4,1)]

    def apply_zip(self,g):
        idx=sorted(self.sites[x] for x in g);i,j=idx[0],idx[-1]
        self.step=f'bank {self.bank} zip gate {g}, span {i}:{j}'
        V=self.v[self.bank&1];E=np.eye(self.tt[i].shape[0],dtype=np.int64).reshape(self.tt[i].shape[0],self.tt[i].shape[0],1)
        p=self.p
        for k in range(i,j+1):
            A=self.tt[k];x,a,b=E.shape;d,_,r=A.shape;assert a==d
            gr=V[idx.index(k)] if k in idx else None
            end=gr.shape[-1] if gr is not None else b
            self.budget(E.size+6*x*4*r*max(b,end),'zip block assembly')
            U=np.einsum('xab,aic->xibc',E,A,dtype=np.int64,optimize=True)%p
            if gr is None:
                Z=U.transpose(0,1,3,2).reshape(x*4,r*b)
            else:
                assert b==gr.shape[0]
                Z=(np.einsum('xibc,boid->xocd',U,gr,dtype=np.int64,optimize=True)%p).reshape(x*4,r*end)
            if k<j:
                L,R=self.split(Z);y=L.shape[1]
                self.tt[k]=L.reshape(x,4,y);E=R.reshape(y,r,end)
            else:
                assert end==1
                self.tt[k]=Z.reshape(x,4,r)
            self.observe()
        for k in range(j,i,-1):
            A=self.tt[k];a,_,b=A.shape;L,R=self.split(A.reshape(a,4*b));r=R.shape[0]
            X=self.tt[k-1];z,_,s=X.shape;assert s==a
            self.tt[k]=R.reshape(r,4,b)
            self.budget(2*z*4*r+L.size,'right compression merge')
            self.tt[k-1]=((X.reshape(-1,a)@L)%p).reshape(z,4,r)
            self.observe()
        self.merges+=1

    def extract(self):
        t=self.n//2;active=set(next(g for g in self.M[(self.d-1)%len(self.M)] if t in g))
        for j in range(self.d-2,-1,-1):
            self.bank=j;G=[g for g in self.M[j%len(self.M)] if active&set(g)]
            active.update(x for g in G for x in g)
            for g in G:self.apply_zip(g)
            self.back.append((j,len(active),self.live(),max(t.shape[2] for t in self.tt)));self.boundary(j)
        V=np.ones(1,dtype=np.int64)
        for X in self.tt:V=(V@((X[:,0,:]+X[:,1,:])%self.p))%self.p
        return int(V[0])

def residue(n,M,d,p,cap,timeout=100,bias=False,nonswap=False):
    assert 3<=p<2**16 and p&1 and all(p%i for i in range(3,isqrt(p)+1,2))
    start=perf_counter()
    T=None
    try:
        T=(Nonswap if nonswap else Train)(M,n,d,p,cap,timeout,bias);x=T.extract();Y=('exact residue',x)
    except Refusal as exc:Y=tuple(exc.args)
    if T is None:return (Y,None,None,None,perf_counter()-start)
    return Y,(T.bank,T.step),T.high,T.pressure,perf_counter()-start,T.back,T.moves,T.merges,T.orders


def mmrank(B,p):
    B=B.copy();m,n=B.shape;c=0
    for j in range(n):
        I=np.flatnonzero(B[c:,j])
        if not len(I):continue
        i=int(I[0])+c
        if i!=c:B[[i,c]]=B[[c,i]]
        z=(B[c+1:,j]*pow(int(B[c,j]),-1,p))%p
        B[c+1:,j:]-=z[:,None]*B[c,j:][None,:]
        B[c+1:,j:]%=p;c+=1
        if c==m:break
    return c

def joint_counts(n,M,d,p,orders):
    # A diagnostic (not the proposed train implementation): advance
    # one exact dense modular column and verify lower bounds on
    # the minimal MPS core sizes needed at stated meeting cuts.
    schedule={}
    for j,o,C in orders:schedule.setdefault(j,[]).append((o,C))
    assert schedule
    T=np.ones(1<<n,dtype=np.int64);X=np.arange(len(T),dtype=np.int32)
    D=[phase(X,g).astype(np.int8) for g in M];iv=pow(4,-1,p)
    checked=[]
    for j in range(d):
        for ord,co in schedule.get(j,[]):
            A=T.reshape((2,)*n).transpose(tuple(n-1-x for x in ord)).reshape(-1)
            if n%2==0:cuts=[n//2-1,n//2,n//2+1];adj=[cuts[0],cuts[1]]
            else:cuts=[n//2,n//2+1];adj=cuts
            rs={w:mmrank(A.reshape(1<<w,-1),p) for w in cuts}
            measured=2*rs[adj[0]]*rs[adj[1]]
            checked.append((j,co,tuple(rs[k] for k in cuts),measured))
        if j>=max(schedule):break
        if j&1:
            A=T.reshape((2,)*n)
            for g in M[j%len(M)]:
                V=[]
                for i in range(8):
                    a=[slice(None)]*n
                    for k,w in enumerate(g):a[n-1-w]=(i>>k)&1
                    V.append(A[tuple(a)])
                z=V[0].copy()
                for i,u in enumerate(V[1:],1):
                    if i.bit_count()&1:z-=u
                    else:z+=u
                z=(z*iv)%p
                for i,u in enumerate(V):
                    if i.bit_count()&1:u+=z
                    else:u-=z
                    u%=p
        else:
            T*=D[j%len(M)];T%=p
    return checked

def self_test():
    r=Random(820259)
    for n in (3,6):
        for z in range(9):
            M=[]
            for j in range(3):
                w=r.sample(range(n),n);M.append([tuple(w[i:i+3]) for i in range(0,n,3)])
            d=r.randrange(2,8);p=65521
            y=residue(n,M,d,p,1<<20)
            z=residue(n,M,d,p,1<<20,nonswap=True);assert y[0]==z[0]
            assert y[0][0]=='exact residue'
            f=F(baseline(n,M,d))
            assert y[0][1]==(f.numerator*pow(f.denominator,-1,p))%p
    return 18

def bench(n,d):
    M=matchings(n);p=65521;baseline_times=[]
    for i in range(5):
        t=perf_counter();M=matchings(n);fast(n,M,d,True);baseline_times.append(perf_counter()-t)
    print(n,d,'full physical baseline ms',1000*median(baseline_times),flush=True)

    for b,ns in [(False,False),(False,True),(True,True)]:
        for c in (1<<n,4<<n):
            t=perf_counter();M=matchings(n);r=residue(n,M,d,p,c,5,b,ns)
            w=perf_counter()-t
            print('candidate shape',b,ns,c,'full probe seconds',w,r[:-1],flush=True)
            if c==(1<<n):
                t=perf_counter();C=joint_counts(n,M,d,p,r[-1])
                assert C and all(z[-1]==1<<n for z in C)
                print('exact prefix central MPS rank lower witnesses at joins',C,'seconds',perf_counter()-t,flush=True)
if __name__=='__main__':
    assert sys.argv[1:] in ([],['--test'])
    if sys.argv[1:]:print('small controls',self_test())
    for n,d in ((15,16),(18,10)):bench(n,d)
