"""Exact diagram-only output support and affine signed ratio fitting."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from fractions import Fraction as F
from math import prod
from random import Random
from time import monotonic
from verify_factor_support_normalized_buckets import DD,alt_prep
from verify_factor_constrained_signed_scaling import family
from verify_factor_regular_echo_stress import exact_circuit
from verify_factor_fixed_affine_guard_search import ix,out
from verify_factor_output_weighted_messages import nearest,weighted_round

class MarginalDD(DD):
    def __init__(self,n):
        super().__init__(n)
        self.sumc={};self.absc={}
    def sumone(self,q,v):
        key=(q,v)
        if key in self.sumc:return self.sumc[key]
        x,a,b=self.data[q]
        if x>v:F0=self.add(q,q)
        elif x==v:F0=self.add(a,b)
        else:F0=self.node(x,self.sumone(a,v),self.sumone(b,v))
        self.sumc[key]=F0
        return F0
    def sumscope(self,q,L):
        for v in sorted(L):q=self.sumone(q,v)
        return q
    def absmap(self,q):
        if q in self.absc:return self.absc[q]
        v,a,b=self.data[q]
        out=self.term(abs(a)) if v==self.n else self.node(v,self.absmap(a),self.absmap(b))
        self.absc[q]=out
        return out
    def quotient(self,a,b,shift,nbits):
        mem={}
        def go(r,s):
            if r==self.zero:
                assert s==self.zero
                return self.zero
            key=(r,s)
            if key in mem:return mem[key]
            x=min(self.data[r][0],self.data[s][0])
            if x==self.n:
                u,v=self.value(r),self.value(s)
                q=nearest(v,u<<shift)
                assert abs(q)<=1<<nbits
                out=self.term(q)
            else:
                p,q=self.co(r,x);l,m=self.co(s,x)
                out=self.node(x,go(p,l),go(q,m))
            mem[key]=out
            return out
        return go(a,b),len(mem)
    
def unsigned_model(D,V,C,P,seq):
    k={v:j for j,v in enumerate(seq)}
    assert set(V)==set(k)
    T=[];live=[]
    def leaf(B,fn,isphase):
        A=tuple(sorted((k[v],v) for v in B))
        r=D.lift(A,fn)
        live.append(len(T))
        T.append((tuple(j for j,v in A),(),None,D.one if isphase else r,r))
    for s in sorted(P):leaf(list(ix(s)),lambda x,s=s:1-2*(x&s==s),True)
    for Q in C:
        B=sorted(set(i for q in Q for i in ix(q)))
        leaf(B,lambda x,Q=Q:1-out(Q,x),False)
    n0=len(T)
    for i in range(len(seq)):
        J=[j for j in live if i in T[j][0]]
        B=tuple(sorted(set(v for j in J for v in T[j][0])-{i}))
        W=D.bucket([T[j][3] for j in J],i)
        live=[j for j in live if j not in J]+[len(T)]
        T.append((B,tuple(J),i,W,None))
    Z=prod(D.value(T[j][3]) for j in live)
    return T,n0,live,Z

def diagram_adjoint(D,T,n0,live,Z):
    W=[D.zero]*len(T)
    for i in live:W[i]=D.term(prod(D.value(T[j][3]) for j in live if i!=j))
    for j in range(len(T)-1,n0-1,-1):
        S,C,v,U,_=T[j]
        cs=set(S)|{v}
        B=[W[j]]
        for i in C:B.append(D.mul(B[-1],T[i][3]))
        suf=D.one
        for k in range(len(C)-1,-1,-1):
            i=C[k]
            Y=D.mul(B[k],suf)
            w=D.sumscope(Y,cs-set(T[i][0]))
            W[i]=D.add(W[i],w)
            suf=D.mul(suf,T[i][3])
    for j,(S,_,_,U,__) in enumerate(T):
        assert D.value(D.sumscope(D.mul(W[j],U),S))==Z
    return W

def scalar_weighted_error(D,U,W,V,Q,scope,shift):
    v=tuple(sorted(scope));N=len(v)
    used={}
    def go(j,u,w,s,q):
        if w==D.zero:return 0
        x=min(D.data[u][0],D.data[w][0],D.data[s][0],D.data[q][0])
        old=j
        while j<N and v[j]<x:j+=1
        if j==N:
            assert x==D.n
            a,b,c,d=(D.value(t) for t in (u,w,s,q))
            return (b*abs(c-((a*d)<<shift)))<<(j-old)
        assert x==v[j]
        key=(j,u,w,s,q)
        val=used.get(key)
        if val is None:
            a,b=D.co(u,x);c,d=D.co(w,x);l,r=D.co(s,x);f,g=D.co(q,x)
            val=go(j+1,a,c,l,f)+go(j+1,b,d,r,g)
            used[key]=val
        return val<<(j-old)
    ans=go(0,U,W,V,Q)
    return ans,len(used)

def diagram_fit(D,U,W,V,scope,shift,b,limit,fac):
    L=len(scope)
    A=D.mul(U,W);B=D.mul(V,W)
    keep=[(A,B)]
    for x in reversed(scope):
        A=D.sumone(A,x);B=D.sumone(B,x)
        keep.append((A,B))
    for k,(P,Q) in enumerate(reversed(keep)):
        N,good=D.quotient(P,Q,shift,b)
        S,visit=scalar_weighted_error(D,U,W,V,N,scope,shift)
        abs_err=fac*F(S,1<<(shift+b))
        if abs_err<=limit:
            return k,D.mul(U,N),abs_err,good+visit
    raise AssertionError((L,abs_err,limit))

def compact_weighted(V,C,P,seq,e,eps):
    D=MarginalDD(len(V))
    T,n0,live,Z=unsigned_model(D,V,C,P,seq)
    if not Z:return F(0),F(0),(0,)*9
    W=diagram_adjoint(D,T,n0,live,Z)
    counts0=len(D.data)
    fac=F(2)**(e-len(V))
    vol=fac*Z;b=0
    while vol*len(V)*F(2)**(-b-1)>eps:b+=1
    unit=D.term(1<<b)
    S=[D.mul(unit,r[4]) for r in T[:n0]]
    cost=F(0);maxw=0;maxreach=0;rows=0;projected=0;tests=0
    for j,(L,C,v,U,_) in enumerate(T[n0:],n0):
        if C:
            P=D.bucket([S[i] for i in C],v)
            sh=b*(len(C)-1)
        else:
            P=D.mul(U,unit);sh=0
        keepcost=(eps-cost)/(len(T)-j)
        # Match the dense checker's ascending original variable labels.
        scope=tuple(sorted(L,key=lambda i:seq[i]))
        k,G,err,vis=diagram_fit(D,U,W[j],P,scope,sh,b,keepcost,fac)
        cost+=err;S.append(G)
        rows+=1<<k;projected+=k<len(L);maxw=max(maxw,k)
        maxreach=max(maxreach,D.count((U,W[j],G)))
        tests+=vis
    val=fac*prod(F(D.value(S[j]),1<<b) for j in live)
    assert cost<=eps
    return val,cost,(b,maxw,rows,projected,maxreach,counts0,len(D.data),tests,
                     len(D.sumc))

def compact_tests():
    g=Random(414);improved=0
    for j in range(96):
        n=1+j%7
        P={a for a in range(1<<n) if a.bit_count()<=3 and g.randrange(9)==0}
        C=[{a for a in range(1<<n) if a.bit_count()<=3 and g.randrange(12)==0}
           for _ in range(j%4)]
        l=list(range(n));g.shuffle(l)
        e=j%5
        A=weighted_round(list(range(n)),C,P,l,e,F(1,20))
        B=compact_weighted(list(range(n)),C,P,l,e,F(1,20))
        assert A[:2]==B[:2]
        assert (A[2][0],A[2][3],A[2][5],A[2][6])==B[2][:4]
        improved+=bool(B[2][3])
    return improved

def large_rare(m,r):
    D=MarginalDD(m)
    def delta0():
        root=D.one
        for j in range(m-1,-1,-1):root=D.node(j,root,D.zero)
        return root
    def phase():
        mem={}
        def go(j,u,v):
            k=(j,u,v)
            if k in mem:return mem[k]
            if j==m:R=D.term(1-2*(u&v))
            else:R=D.node(j,go(j+1,u,v),go(j+1,u^(j%2),v^int(j%2==0)))
            mem[k]=R
            return R
        return go(0,0,0)
    Z=1<<(m+r);fac=F(1,Z);b=4;scope=tuple(range(m))
    U=D.one
    W=D.add(D.one,D.mul(D.term(((1<<r)-1)*(1<<m)),delta0()))
    assert D.value(D.sumscope(W,scope))==Z
    P=D.mul(D.term(1<<b),phase())
    k,N,err,vis=diagram_fit(D,U,W,P,scope,0,b,F(1,20),fac)
    assert k==0 and D.value(N)==1<<b and err==F(2)**(-1-r)
    return m,len(D.data),len(D.sumc),vis,err

def moment_pairs(D,a,b,scope,col,k):
    N=1<<k;mem={}
    def go(j,x,y):
        if x==D.zero or y==D.zero:return (0,)*N
        q=(j,x,y)
        if q in mem:return mem[q]
        if j==len(scope):
            R=(D.value(x)*D.value(y),)+(0,)*(N-1)
        else:
            v=scope[j]
            x1,x2=D.co(x,v);y1,y2=D.co(y,v)
            U=go(j+1,x1,y1);V=go(j+1,x2,y2)
            R=tuple(U[i]+V[i^col[j]] for i in range(N))
        mem[q]=R
        return R
    return go(0,a,b),len(mem)

def code_diagram(D,scope,col,C):
    mem={}
    def go(j,r):
        q=(j,r)
        if q in mem:return mem[q]
        if j==len(scope):v=D.term(C[r])
        else:v=D.node(scope[j],go(j+1,r),go(j+1,r^col[j]))
        mem[q]=v
        return v
    return go(0,0)

def affine_fit(D,U,W,V,vbits,scope,col,k,b,fac):
    assert tuple(sorted(scope))==tuple(scope)
    assert len(scope)==len(col)
    assert all(0<=x<1<<k for x in col)
    A,c=moment_pairs(D,U,W,scope,col,k)
    B,d=moment_pairs(D,V,W,scope,col,k)
    C=tuple(nearest(s<<b,u<<vbits) for u,s in zip(A,B))
    assert all(abs(x)<=1<<b for x in C)
    H=code_diagram(D,scope,col,C)
    r,q=scalar_weighted_error(D,U,W,D.mul(D.term(1<<b),V),H,scope,vbits)
    return H,C,fac*F(r,1<<(b+vbits)),(c,d,q)

def affine_fit_small():
    rng=Random(415);N=72
    for case in range(N):
        n=1+case%8;k=case%4;vbits=case%3;b=1+case%4;s=1<<n
        U=[rng.randrange(5) for _ in range(s)]
        W=[rng.randrange(5) for _ in range(s)]
        V=[rng.randrange(-u*(1<<vbits),u*(1<<vbits)+1) for u in U]
        D=MarginalDD(n);scope=tuple(range(n))
        def lift(x):return D.lift(tuple(zip(scope,scope)),lambda y:x[y])
        columns=tuple(rng.randrange(1<<k) for _ in scope)
        norm=F(1,s)
        res,C,e,cnt=affine_fit(D,lift(U),lift(W),lift(V),vbits,scope,columns,k,b,norm)
        labels=[]
        for x in range(s):
            lab=0
            for j in ix(x):lab^=columns[j]
            labels.append(lab)
        A=[0]*(1<<k);G=[0]*(1<<k)
        for a,u,w,v in zip(labels,U,W,V):A[a]+=u*w;G[a]+=v*w
        assert C==tuple(nearest(v<<b,u<<vbits) for u,v in zip(A,G))
        err=sum(w*abs((v<<b)-((u*C[a])<<vbits)) for a,u,w,v in zip(labels,U,W,V))
        assert e==F(err,1<<(b+vbits+n))
    return N

def affine_large(x,z,r):
    m=x+z;D=MarginalDD(m);scope=tuple(range(m))
    root=D.one
    for i in range(m-1,x-1,-1):root=D.node(i,root,D.zero)
    W=D.add(D.one,D.mul(root,D.term(((1<<r)-1)*(1<<z))))
    U=D.one
    memo={}
    def phase(i,t):
        k=(i,t)
        if k in memo:return memo[k]
        if i==m:
            v=D.term(1-2*(((t&3)==3)^((t>>2)==3)))
        else:
            b=1<<((i%2)+(0 if i<x else 2))
            v=D.node(i,phase(i+1,t),phase(i+1,t^b))
        memo[k]=v
        return v
    H=phase(0,0)
    cols=tuple((1<<(i%2)) if i<x else 0 for i in scope)
    b=4
    y,C,e,s=affine_fit(D,U,W,H,0,scope,cols,2,b,F(2)**(-m-r))
    assert C==(16,16,16,-16) and e==F(2)**(-r-1)
    assert D.count((H,W,U,y))<20*m
    return m,len(D.data),s,e

EXPECTED={
  6:(13,8,1855,0,520,8366,18974,3612,5888),
  9:(15,10,11123,5,629,21918,68234,18702,14323),
 12:(16,15,213637,8,6136,210030,520282,121258,178296),
 15:(17,16,368237,9,23723,481075,1083180,292203,382062),
}
if __name__=="__main__":
    import sys
    assert all(x=="--quick" for x in sys.argv[1:])
    assert compact_tests()==26
    assert affine_fit_small()==72
    A=[large_rare(m,6) for m in (16,32,64,128)]
    B=[affine_large(m,m,6) for m in (16,32,64,96)]
    assert B[-1]==(192,2930,(289,1322,1317),F(1,128))
    print("96 compact and 72 affine cases: PASS; large physical",A,B,flush=True)
    for n in ((6,9) if "--quick" in sys.argv else (6,9,12,15)):
        M,t,U=family(n)
        a,v,s,V,C,R,seq,e,b,w,piv=alt_prep(n,M,t)
        t0=monotonic()
        p,q,stats=compact_weighted(V,C,R,seq,e,F(1,20))
        tt=monotonic()
        A,B,ST=weighted_round(V,C,R,seq,e,F(1,20))
        dt=monotonic()
        truth=exact_circuit(n,U,t)
        assert (p,q)==(A,B) and abs(p-truth)<=q<=F(1,20)
        assert (ST[0],ST[3],ST[5],ST[6])==stats[:4]
        assert stats==EXPECTED[n]
        print("echo",n,p,q,stats,"diagram and dense seconds",
              round(tt-t0,5),round(dt-tt,5),flush=True)
    print("diagram affine weighted path certification: exact PASS")
