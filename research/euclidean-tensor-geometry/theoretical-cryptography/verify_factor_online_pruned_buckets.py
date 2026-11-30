
"""Deterministically bounded online signed-message pruning."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from fractions import Fraction as F
from math import prod
from time import monotonic
import resource
import numpy as np
from verify_factor_fixed_affine_guard_search import affine, ix, out
from verify_factor_signed_depth_profile import deep_family, big_grid
from verify_factor_vectorized_six_layer_scaling import (
    plan_scopes, choose_factors, pauli_cone, reference_float)

def bits(W):
    return sum(1<<i for i in W)

def rank2(V):
    piv={}
    for x in V:
        while x and x.bit_length() in piv:x^=piv[x.bit_length()]
        if x:piv[x.bit_length()]=x
    return len(piv)

def affine_possible(rows):
    p={}
    for v,b in rows:
        while v and v.bit_length() in p:
            u,a=p[v.bit_length()];v^=u;b^=a
        if v:p[v.bit_length()]=v,b
        elif b:return False
    return True

def conditional_single(q,X):
    # Supremum over the uneliminated separator's assignment.
    S=0;Q=[];B={}
    for a in q:
        w=a&X
        if not w:continue
        S|=w
        if w.bit_count()==2:
            assert w==a
            Q.append(w)
        else:
            b,c=B.get(w,(0,0))
            B[w]=(b^(a^w),c^int(a==w))
    if Q:
        D={}
        for a in Q:
            t=a&-a;u=a^t
            D[t]=D.get(t,0)^u
            D[u]=D.get(u,0)^t
        k=rank2(D.values())
        assert k>=2 and k%2==0
        return S,(1+F(2)**(-k//2))/2
    if not affine_possible(B.values()):return S,F(1,2)
    return S,F(1)

def suffix_caps(V,C,P,S,n0,vol):
    N=len(S);leaves=[0]*N;inside=[0]*N
    first=n0-len(C);allc=bits(range(len(C)));allv=bits(V)
    L=[]
    for i in range(first,n0):leaves[i]=1<<(i-first)
    for j in range(n0,N):
        R,J,v=S[j]
        T=0;F0=0
        for i in J:
            assert not (T&inside[i]) and not (F0&leaves[i])
            T|=inside[i];F0|=leaves[i]
        assert not (T&(1<<v))
        T|=1<<v;leaves[j]=F0;inside[j]=T
        B=bits(R);X=allv&~(T|B)
        assert not (B&T)
        cover=0;q=F(1);used=0
        A=[]
        for c in ix(allc^leaves[j]):
            assert not any(a&T for a in C[c])
            mask,alpha=conditional_single(C[c],X)
            if alpha<1:A.append((alpha,mask.bit_count(),mask))
        for a,_,u in sorted(A):
            if not u&cover:
                cover|=u;q*=a;used+=1
        cap=vol*(1<<X.bit_count())*q
        L.append((cap,used,X.bit_count(),T.bit_count()))
    return L


def metadata(S,n0,V,C,e):
    A=[];B=[];W=bits(V);N=[]
    for j,(R,J,v) in enumerate(S):
        if j<n0:
            A.append(1<<j);B.append(0);continue
        d=c=0
        for i in J:d|=A[i];c|=B[i]
        c|=1<<v
        X=W&~(c|bits(R))
        N.append((tuple(ix(X)),tuple(i for i in range(n0) if not d>>i&1)))
        A.append(d);B.append(c)
    return N

def small_factors_maxsum(R,X,F0,k=10):
    # One sum group and each other group gets max; all signs already removed.
    work=F0.copy();depth=0;split=0;maxcells=0
    for Y,tag in ((set(X),"sum"),(set(R),"max")):
        while Y:
            Z={v:set() for v in Y}
            for A,u in work:
                for v in A:
                    if v in Y:Z[v].update(A)
            v=min(Y,key=lambda x:(len(Z[x]),x))
            Y.remove(v)
            J=[(A,u) for A,u in work if v in A]
            work=[(A,u) for A,u in work if v not in A]
            if not J:
                if tag=="sum":work.append(((),np.array(2,dtype=np.int64)))
                continue
            buckets=[]
            for A,u in sorted(J,key=lambda x:-len(x[0])):
                B=set(A)-{v}
                cand=[(len(B|C),i) for i,(C,L) in enumerate(buckets) if len(B|C)<=k]
                if cand:
                    _,i=min(cand);buckets[i][0].update(B);buckets[i][1].append((A,u))
                else:
                    buckets.append((B,[(A,u)]))
            depth=max(depth,max(len(c) for c,d in buckets));split+=len(buckets)-1
            opts=[]
            for D,L in buckets:
                D=tuple(sorted(D));S=D+(v,)
                bounds=[int(u.max()) for A,u in L]
                typ=np.int64 if 2*prod(max(1,a) for a in bounds)<1<<63 and all(u.dtype==np.int64 for A,u in L) else object
                z=np.ones((2,)*len(S),dtype=typ)
                for A,u in L:
                    z*=u.transpose(tuple(A.index(i) for i in S if i in A)).reshape(tuple(2 if i in A else 1 for i in S))
                a=np.asarray(z.max(axis=-1),dtype=typ)
                b=np.asarray(z.sum(axis=-1),dtype=typ)
                aa,bb=int(a.max()),int(b.max())
                if aa==0:return 0,(depth,split,maxcells)
                opts.append((F(bb,aa),D,a,b))
            take=min(range(len(opts)),key=lambda i:(opts[i][0],len(opts[i][1])))
            for i,(_,D,a,b) in enumerate(opts):
                m=b if tag=="sum" and i==take else a
                if not (int(m.max())==1 and int(m.min())==1):work.append((D,m))
            maxcells=max(maxcells,sum(u.size for A,u in work))
    assert all(not A for A,u in work)
    return prod(int(u.item()) for A,u in work),(depth,split,maxcells)


def refine_caps(U,S,A,n0,V,C,f):
    M=metadata(S,n0,V,C,0)
    K=U.copy()
    for j,(R,J,v) in enumerate(S[n0:]):
        b,*stats=U[j]
        if len(R)<17 or b<=F(1,10**10):continue
        X,L=M[j]
        W=[(S[i][0],A[i][0]) for i in L if not A[i][1]]
        if not W:continue
        z=min(f*small_factors_maxsum(R,X,W,d)[0] for d in (8,11,14))
        K[j]=(min(b,z),*stats)
    return K

class Msg:
    def __init__(self,v,k=None,maxabs=None):
        self.v=v;self.k=k
        if maxabs is not None:self.ma=maxabs
        elif not len(v):self.ma=0
        else:self.ma=max(abs(int(v.min())),abs(int(v.max())))
    def gather(self,q):
        if self.k is None:return self.v[q]
        if not len(self.k):return np.zeros(len(q),dtype=self.v.dtype)
        j=np.searchsorted(self.k,q)
        j=np.minimum(len(self.k)-1,j)
        return np.where(self.k[j]==q,self.v[j],0)
    def indices(self):
        return np.flatnonzero(self.v).astype(np.uint32) if self.k is None else self.k
    def cells(self):return len(self.v)
    def size(self):
        return self.v.nbytes+(0 if self.k is None else self.k.nbytes)+(len(self.v)*((self.ma.bit_length()+7)//8+26) if self.v.dtype==object else 0)

def route(src,dst):
    a={v:len(src)-i-1 for i,v in enumerate(src)}
    G={}
    for i,w in enumerate(dst):
        if w in a:
            b=a[w];r=len(dst)-i-1-b;G[r]=G.get(r,0)|(1<<b)
    return tuple(G.items())

def bitroute(q,r):
    if len(r)==1 and r[0][0]==0:return q&r[0][1]
    n=np.zeros_like(q)
    for d,m in r:
        t=q&m
        n|=(t<<d) if d>=0 else (t>>(-d))
    return n

def candidates(B,S,J,v,R):
    total=1<<len(R);anchor=None
    for i in J:
        C=S[i][0]
        m=B[i]
        local=tuple(v0 for v0 in C if v0!=v)
        remain=tuple(v0 for v0 in R if v0 not in local)
        if m.k is not None and ((m.cells()+1)//2)*(1<<len(remain))>=total:continue
        k=m.indices()
        idx=len(C)-C.index(v)-1
        u=np.unique(((k>>(idx+1))<<idx)|(k&((1<<idx)-1)))
        new=len(u)*(1<<len(remain))
        if new<total:
            total=new
            anchor=(u,len(remain),route(local,R),route(remain,R))
    return total,anchor

def sparse_prune(V,C,P,seq,e,eps=F(1,20),limit=3000000,chunk=16384,max_generated=200000000,dense=4096,verbose=False,exit_mode=False,tighter=False):
    f=F(2)**(e-len(V))
    S,A,n0,live=plan_scopes(V,P,C,seq)
    U=suffix_caps(V,C,P,S,n0,f)
    if tighter:U=refine_caps(U,S,A,n0,V,C,f)
    exit_j=-1;active=None;edge=None;exit_num=0
    if exit_mode:
        M=metadata(S,n0,V,C,e)
        cand=[(len(R),j) for j,(R,J,v) in enumerate(S[n0:]) if len(M[j][0])<=2]
        if cand:
            _,w=max(cand)
            exit_j=n0+w
            E,L=M[w]
            R=S[exit_j][0]
            edge=[(a.reshape(-1),route(R,S[k][0]),route(E,S[k][0])) for k in L for a,_ in (A[k],)]
            active={exit_j};todo=[exit_j]
            while todo:
                j=todo.pop()
                for k in S[j][1]:
                    if k>=n0 and k not in active:
                        active.add(k);todo.append(k)
    priorities=[(1<<len(R)) if len(R)>=4 and s[0]<=eps else 0 for (R,child,v),s in zip(S[n0:],U)]
    if active is not None:priorities=[p if n0+j in active and n0+j!=exit_j else 0 for j,p in enumerate(priorities)]
    pri=sum(priorities)
    B=[Msg(a.reshape(-1)) for a,signed in A]
    # No internal unsigned table or environment table is allocated.
    carry=paid=F(0);rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    gen=nz=drop=slots=peak=0;storage=sum(b.size() for b in B);maxstore=storage
    details=[]
    st=monotonic()
    for j,(R,J,v) in enumerate(S[n0:],n0):
        if active is not None and j not in active:B.append(None);continue
        w=len(R);slots+=1<<w
        if w>30:return None,paid,("key width cap",gen,nz,drop,slots,peak,maxstore,details,monotonic()-st,j-n0,w)
        TT=monotonic()
        b,ct,outer,inside=U[j-n0]
        rights=carry+eps*priorities[j-n0]/pri if pri else F(0)
        q0=(rights//b) if b and priorities[j-n0] else 0
        right=q0
        m,source=candidates(B,S,J,v,R)
        peak=max(peak,w)
        if gen+m>max_generated:
            return None,paid,("generation cap",gen,nz,drop,slots,peak,maxstore,details,monotonic()-st,j-n0,w,m)
        rem=max(1,min(q0,16*q0//max(1,m))) if q0 else 0
        use_small=(1<<w)<=dense
        typ=np.int64 if 2*prod(max(1,B[i].ma) for i in J)<1<<63 else object
        map0=[(route(R,S[i][0]),1<<(len(S[i][0])-1-S[i][0].index(v))) for i in J]
        storek=[];storev=[];count=0;pruned=0;true_count=0;ma=0
        if use_small:flat=np.zeros(1<<w,dtype=typ)
        for q in range(0,m,chunk):
            I=np.arange(q,min(q+chunk,m),dtype=np.uint32)
            gen+=len(I)
            if source is not None:
                U0,k,p1,p2=source
                I0=bitroute(U0[I>>k],p1)
                I=I0|bitroute(I&((1<<k)-1),p2)
            Z=np.ones(len(I),dtype=typ);W=Z.copy()
            for i,(s,a) in zip(J,map0):
                A0=bitroute(I,s)
                v0=B[i].gather(A0);v1=B[i].gather(A0^a)
                if typ is np.int64 and v0.dtype==object:v0=v0.astype(np.int64);v1=v1.astype(np.int64)
                np.multiply(Z,v0,out=Z);np.multiply(W,v1,out=W)
            Z+=W
            mask=Z!=0
            true_count+=int(np.count_nonzero(mask))
            if j==exit_j:
                if len(I) and np.any(mask):
                    I=I[mask];Z=Z[mask]
                    U0=[bitroute(I,pr) for a,pr,pf in edge]
                    Y=np.zeros(len(I),dtype=np.int64)
                    for k in range(1<<len(E)):
                        T1=np.ones(len(I),dtype=np.int64)
                        z0=np.array([k],dtype=np.uint32)
                        for s0,(a,pr,pf) in zip(U0,edge):
                            X0=int(bitroute(z0,pf)[0])
                            T1*=a[s0|X0]
                        Y+=T1
                    exit_num+=int(np.dot(Z.astype(object),Y.astype(object)))
                continue
            if right and rem:
                abs0=np.abs(Z)
                if abs0.dtype==np.int64 and min(rem,right)>=(1<<63)-1:
                    d=mask.copy()
                else:d=mask&(abs0<=min(rem,right))
                cand=np.flatnonzero(d)
                if len(cand):
                    weights=abs0[cand]
                    if weights.dtype==np.int64 and int(weights.max())*len(cand)<1<<63:
                        cs=np.cumsum(weights,dtype=np.int64)
                        k=len(cand) if right>=(1<<63)-1 else int(np.searchsorted(cs,right,side="right"))
                    else:
                        cs=np.cumsum(weights.astype(object),dtype=object);k=int(np.searchsorted(cs,right,side="right"))
                    if k:
                        right-=int(cs[k-1]);mask[cand[:k]]=False;pruned+=k
            if use_small:
                flat[I[mask]]=Z[mask]
                count+=int(np.count_nonzero(mask))
            else:
                K=I[mask];A1=Z[mask];count+=len(K)
                if len(K):storek.append(K);storev.append(A1)
                if len(A1):ma=max(ma,abs(int(A1.min())),abs(int(A1.max())))
            if count>limit or storage+count*(12 if typ is np.int64 else 50)>768*(1<<20):
                return None,paid,("retention cap",gen,nz+true_count,drop+pruned,slots,peak,maxstore,details,monotonic()-st,
                    j-n0,w,m,count,round(TT-st,3),b)
        nz+=true_count;drop+=pruned
        t0=(q0-right)*b;paid+=t0;carry=rights-t0
        assert paid<=eps and carry>=0
        if j==exit_j:
            row=(j-n0,w,m,true_count,0,0,storage,"0 (no exit table)",round(monotonic()-TT,4),ct,b.numerator.bit_length()-b.denominator.bit_length())
            details.append(row)
            if verbose:print("fused exit",row,"actual exterior",len(E),len(edge),flush=True)
            return f*exit_num,paid,("complete",gen,nz,drop,slots,peak,maxstore,details,monotonic()-st)
        if use_small:msg=Msg(flat)
        else:
            K=np.concatenate(storek) if storek else np.empty(0,dtype=np.uint32)
            A2=np.concatenate(storev) if storev else np.empty(0,dtype=typ)
            del storek,storev
            if source is not None and len(K):
                a=np.argsort(K,kind="stable")
                K=K[a];A2=A2[a];del a
            msg=Msg(A2,K,ma)
        B.append(msg)
        maxstore=max(maxstore,storage+msg.size())
        storage+=msg.size()
        for i in J:storage-=B[i].size();B[i]=None
        row=(j-n0,w,m,true_count,pruned,count,storage,str(t0),round(monotonic()-TT,4),ct,b.numerator.bit_length()-b.denominator.bit_length())
        if verbose and (w>=16 or pruned):print("online bucket",row,flush=True)
        details.append(row)
    ans=f
    for i in live:
        a=B[i]
        if a.k is not None:ans*=int(a.v[0]) if len(a.k) else 0
        else:ans*=int(a.v[0])
    return ans,paid,("complete",gen,nz,drop,slots,peak,maxstore,details,monotonic()-st)

def tiny_online():
    from random import Random
    R=Random(432);C0=0;used=0;changed=0
    for j in range(100):
        n=2+j%8
        V=list(range(n));seq=V.copy();R.shuffle(seq)
        P={x for x in range(1<<n) if x.bit_count()<=3 and R.randrange(10)==0}
        C=[{x for x in range(1<<n) if x.bit_count()<=2 and R.randrange(8)==0} for _ in range(j%5)]
        e=(j%6)-5
        exact=F(2)**(e-n)*sum((1-2*out(P,x)) for x in range(1<<n) if not any(out(y,x) for y in C))
        x,d,T=sparse_prune(V,C,P,seq,e,F(1,20),100000,chunk=7,dense=4)
        assert x is not None and abs(exact-x)<=d<=F(1,20)
        C0+=len(T[-2]);used+=T[3];changed+=(x!=exact)
        x,z,M=sparse_prune(V,C,P,seq,e,F(0),100000,chunk=7,dense=4)
        assert x==exact and z==0
        if j<40:
            x,z,_=sparse_prune(V,C,P,seq,e,F(0),100000,chunk=7,dense=4,exit_mode=True)
            assert x==exact and z==0
        if j<40:
            S,A,n0,roots=plan_scopes(V,P,C,seq)
            T0=metadata(S,n0,V,C,e)
            b0=suffix_caps(V,C,P,S,n0,F(2)**(e-n))
            for k,(X,L) in enumerate(T0):
                C0scope=S[n0+k][0]
                outside=[C[i-(n0-len(C))] for i in L if i>=n0-len(C)]
                M=max(sum(all(not out(q,sum(1<<X[i] for i in ix(w))|sum(1<<C0scope[i] for i in ix(a))) for q in outside)
                          for w in range(1<<len(X))) for a in range(1<<len(C0scope)))
                assert F(2)**(e-n)*M<=b0[k][0]
                Q,_=small_factors_maxsum(C0scope,X,[(S[i][0],A[i][0]) for i in L if not A[i][1]],2+j%3)
                assert Q>=M
    return C0,used,changed


def dense_signed(V,C,P,seq,e,cap=900*(1<<20),eval_limit=25):
    from verify_factor_vectorized_six_layer_scaling import support_products
    S,A,n0,roots=plan_scopes(V,P,C,seq)
    B=[a for a,signed in A]
    caps=[max(abs(int(a.min())),abs(int(a.max()))) for a,signed in A]
    peak=nonzero=signbits=0;slots=0;big=0;T=monotonic()
    for j,(R,J,v) in enumerate(S[n0:],n0):
        ty=np.int64 if 2*prod(max(1,caps[i]) for i in J)<1<<63 and all(B[i].dtype==np.int64 for i in J) else object
        live_mem=sum(a.nbytes for a in B if a is not None)
        # A conservative allocation guard, not an actual RSS estimator.
        if len(R)>eval_limit or live_mem+(2<<len(R))*(8 if ty is np.int64 else 54)>cap:
            return None,(j-n0,len(R),peak,nonzero,slots,big,monotonic()-T)
        S0=support_products(B,S,j,0,ty);S1=support_products(B,S,j,1,ty)
        np.add(S0,S1,out=S0);del S1
        B.append(S0);caps.append(max(abs(int(S0.min())),abs(int(S0.max()))))
        for i in J:B[i]=None
        big+=ty is object
        nonzero+=int(np.count_nonzero(S0));slots+=int(S0.size);peak=max(peak,len(R))
    return F(2)**(e-len(V))*prod(int(B[i].item()) for i in roots),(peak,nonzero,slots,big,monotonic()-T)


def bench(n,d,mode,verbose=False):
    t,U=deep_family(n,d)
    T=monotonic();X,V,C,P,seq,e=choose_factors(n,U,t);p=monotonic()-T
    print("frozen structural data",n,d,X,"planning s",round(p,5),flush=True)
    T=monotonic();a=None;err=None
    if mode=="old":
        if X[6]>23 or X[7]>30000000:
            R=("old static cap",X[6],X[7])
        else:
            a,err,K=big_grid(V,C,P,seq,e,F(1,20));R=("old multiprecision grid",K)
    elif mode=="raw":
        a,K=dense_signed(V,C,P,seq,e)
        if a is not None:err=F(0)
        R=("raw dense",K)
    else:
        a,err,Q=sparse_prune(V,C,P,seq,e,F(0) if mode=="exact" else F(1,20),
            limit=20000000 if n>=18 else 3000000,
            chunk=65536 if n>=18 else 16384,verbose=verbose,
            exit_mode=mode=="exit",tighter=mode=="mini")
        retained=max((b[5] for b in Q[7]),default=0)
        R=Q[:7]+("max completed retained in one output",retained)+Q[8:]
    dt=monotonic()-T
    T=monotonic();G,_=pauli_cone(U,t);Y,z=reference_float(n,G,t);r=monotonic()-T
    if a is not None:
        assert abs(a-Y)<=err+z<=F(1,20)+z
        if mode in ("raw","exact","exit") and n==18 and d==10:
            assert a==F(42647995605099,281474976710656) and err==0
    print("online bucket replay",n,d,mode,"bias",str(a),"cert",float(err) if err is not None else None,
          "full reference difference upper",float(abs(a-Y)+z) if a is not None else None,
          "seconds plan,solve,reference",round(p,5),round(dt,5),round(r,5),
          "process peak RSS KiB on Linux",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
          "benchmark stats",R,flush=True)
    return a,R

if __name__=="__main__":
    import sys
    if len(sys.argv)==1:
        assert tiny_online()==(542,1181,44)
        print("100 direct signed network fixtures including exact, pruned and fused, plus envelope checks: PASS",flush=True)
    else:
        n,d=int(sys.argv[1]),int(sys.argv[2])
        mode=sys.argv[3];assert (n,d) in ((15,16),(18,10))
        assert mode in ("old","raw","exact","sparse","mini","exit")
        assert all(x=="--verbose" for x in sys.argv[4:])
        a,R=bench(n,d,mode,"--verbose" in sys.argv[4:])
        assert a is not None or (mode=="old" and n==18)
        print("frozen online bucket replay: PASS",flush=True)
