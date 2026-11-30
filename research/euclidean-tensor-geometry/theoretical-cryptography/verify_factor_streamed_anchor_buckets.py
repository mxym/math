"""Streaming complementary-key projection for exactly packed signed buckets."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from fractions import Fraction as F
from math import prod
from time import monotonic
from random import Random
import resource
import numpy as np
from verify_factor_fixed_affine_guard_search import out
from verify_factor_online_pruned_buckets import (
    route, bitroute, plan_scopes, suffix_caps, deep_family, choose_factors, pauli_cone, reference_float
)

class Msg:
    def __init__(self,v,k=None,maxabs=None,pack=0):
        self.v=v;self.k=k;self.pack=pack
        if maxabs is not None:self.ma=maxabs
        elif not len(v):self.ma=0
        else:self.ma=max(abs(int(v.min())),abs(int(v.max())))
    def gather(self,q):
        if self.pack:
            b=self.pack
            seek=q.astype(np.uint64)<<b
            m=np.minimum(len(self.v)-1,np.searchsorted(self.v,seek))
            out=self.v[m]
            z=(out&((1<<b)-1)).astype(np.int64)-(1<<(b-1))
            return np.where(out>>b==q,z,0)
        if self.k is None:return self.v[q]
        if not len(self.k):return np.zeros(len(q),dtype=self.v.dtype)
        j=np.searchsorted(self.k,q)
        j=np.minimum(len(self.k)-1,j)
        return np.where(self.k[j]==q,self.v[j],0)
    def indices(self):
        if self.pack:return (self.v>>self.pack).astype(np.uint32)
        return np.flatnonzero(self.v).astype(np.uint32) if self.k is None else self.k
    def cells(self):return len(self.v)
    def size(self):
        return self.v.nbytes+(0 if self.k is None else self.k.nbytes)+(len(self.v)*((self.ma.bit_length()+7)//8+26) if self.v.dtype==object else 0)

def key_batches(m,k=32768):
    if m.pack:
        for a in range(0,m.cells(),k):
            yield (m.v[a:a+k]>>m.pack).astype(np.uint32)
    elif m.k is not None:
        for a in range(0,m.cells(),k):yield m.k[a:a+k]
    else:
        yield np.flatnonzero(m.v).astype(np.uint32)

def projected_batches(m,idx,telemetry=None):
    s=1<<idx
    for k in key_batches(m):
        U=(k&s)!=0
        change=np.flatnonzero(U)
        if telemetry is not None:
            telemetry[0]+=len(k)
            telemetry[1]+=len(change)
        if len(change):U[change]=m.gather(k[change]^s)!=0
        z=k[~U]
        yield ((z>>(idx+1))<<idx)|(z&(s-1))

def count_projected(m,idx,counters):
    return sum(len(z) for z in projected_batches(m,idx,counters))

def candidates(B,S,J,v,R,counters):
    total=1<<len(R);anchor=None
    for i in J:
        C=S[i][0]
        m=B[i]
        local=tuple(v0 for v0 in C if v0!=v)
        remain=tuple(v0 for v0 in R if v0 not in local)
        if (m.k is not None or m.pack) and ((m.cells()+1)//2)*(1<<len(remain))>=total:continue
        idx=len(C)-C.index(v)-1
        new=count_projected(m,idx,counters)*(1<<len(remain))
        if new<total:
            total=new
            anchor=(m,idx,len(remain),route(local,R),route(remain,R))
    return total,anchor

def candidate_chunks(m,source,chunk,counters):
    if source is None:
        for q in range(0,m,chunk):yield np.arange(q,min(q+chunk,m),dtype=np.uint32)
        return
    msg,idx,k,p1,p2=source
    for U0 in projected_batches(msg,idx,counters):
        if not len(U0):continue
        a=len(U0)<<k
        for q in range(0,a,chunk):
            I=np.arange(q,min(q+chunk,a),dtype=np.uint32)
            I0=bitroute(U0[I>>k],p1)
            yield I0|bitroute(I&((1<<k)-1),p2)

def streamed(V,C,P,seq,e,eps=F(1,20),limit=3000000,chunk=16384,max_generated=200000000,dense=4096,verbose=False):
    f=F(2)**(e-len(V))
    S,A,n0,live=plan_scopes(V,P,C,seq)
    U=suffix_caps(V,C,P,S,n0,f)
    priorities=[(1<<len(R)) if len(R)>=4 and s[0]<=eps else 0 for (R,child,v),s in zip(S[n0:],U)]
    pri=sum(priorities)
    B=[Msg(a.reshape(-1)) for a,signed in A]
    # No internal unsigned table or environment table is allocated.
    carry=paid=F(0);rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    gen=nz=drop=slots=peak=0;storage=sum(b.size() for b in B);maxstore=storage
    details=[];probe=[[0,0],[0,0]];pack_messages=0
    st=monotonic()
    for j,(R,J,v) in enumerate(S[n0:],n0):
        w=len(R);slots+=1<<w
        if w>30:return None,paid,("key width cap",gen,nz,drop,slots,peak,maxstore,details,monotonic()-st,j-n0,w)
        TT=monotonic()
        b,ct,outer,inside=U[j-n0]
        rights=carry+eps*priorities[j-n0]/pri if pri else F(0)
        q0=(rights//b) if b and priorities[j-n0] else 0
        right=q0
        m,source=candidates(B,S,J,v,R,probe[0])
        peak=max(peak,w)
        if gen+m>max_generated:
            return None,paid,("generation cap",gen,nz,drop,slots,peak,maxstore,details,monotonic()-st,j-n0,w,m)
        rem=max(1,min(q0,16*q0//max(1,m))) if q0 else 0
        use_small=(1<<w)<=dense
        typ=np.int64 if 2*prod(max(1,B[i].ma) for i in J)<1<<63 else object
        map0=[(route(R,S[i][0]),1<<(len(S[i][0])-1-S[i][0].index(v))) for i in J]
        storek=[];storev=[];count=0;pruned=0;true_count=0;ma=0
        if use_small:flat=np.zeros(1<<w,dtype=typ)
        for I in candidate_chunks(m,source,chunk,probe[1]):
            gen+=len(I)
            Z=np.ones(len(I),dtype=typ);W=Z.copy()
            for i,(s,a) in zip(J,map0):
                A0=bitroute(I,s)
                v0=B[i].gather(A0);v1=B[i].gather(A0^a)
                if typ is np.int64 and v0.dtype==object:v0=v0.astype(np.int64);v1=v1.astype(np.int64)
                np.multiply(Z,v0,out=Z);np.multiply(W,v1,out=W)
            Z+=W
            mask=Z!=0
            true_count+=int(np.count_nonzero(mask))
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
        if use_small:msg=Msg(flat)
        elif count and w+ma.bit_length()+1<=64:
            b0=ma.bit_length()+1
            A2=np.empty(count,dtype=np.uint64);at=0
            for K,V0 in zip(storek,storev):
                A2[at:at+len(K)]=(K.astype(np.uint64)<<b0)|((V0.astype(np.int64)+(1<<(b0-1))).astype(np.uint64))
                at+=len(K)
            del storek,storev
            if source is not None:A2.sort(kind="quicksort")
            assert all(v>=0 for v in A2[:min(2,len(A2))])
            msg=Msg(A2,None,ma,b0)
            pack_messages+=1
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
        row=(j-n0,w,m,true_count,pruned,count,storage,str(t0),round(monotonic()-TT,4),ct,b.numerator.bit_length()-b.denominator.bit_length(),msg.pack,ma)
        if verbose and (w>=16 or pruned):print("online bucket",row,flush=True)
        details.append(row)
    ans=f
    for i in live:
        a=B[i]
        if a.k is not None:ans*=int(a.v[0]) if len(a.k) else 0
        else:ans*=int(a.v[0])
    return ans,paid,("complete",gen,nz,drop,slots,peak,maxstore,details,monotonic()-st,probe,pack_messages)


def little():
    rng=Random(433);pack0=0;drop=0;changed=0
    for j in range(100):
        n=2+j%8;V=list(range(n));order=V.copy();rng.shuffle(order)
        P={x for x in range(1<<n) if x.bit_count()<=3 and rng.randrange(11)==0}
        C=[{x for x in range(1<<n) if x.bit_count()<=2 and rng.randrange(15)==0} for _ in range(j%5)]
        e=j%7-6
        exact=F(2)**(e-n)*sum((1-2*out(P,x)) for x in range(1<<n) if not any(out(y,x) for y in C))
        a,b,U=streamed(V,C,P,order,e,F(0),100000,chunk=9,dense=4)
        assert a==exact and b==0
        a,b,U=streamed(V,C,P,order,e,F(1,20),100000,chunk=11,dense=4)
        assert a is not None and abs(a-exact)<=b<=F(1,20)
        pack0+=U[-1];drop+=U[3];changed+=a!=exact
    assert pack0>0 and drop>0 and changed>0, (pack0,drop,changed)
    return pack0,drop,changed

def bench(n,d,verbose=False):
    t,U=deep_family(n,d)
    T=monotonic();X,V,C,P,order,e=choose_factors(n,U,t);t0=monotonic()-T
    T=monotonic();a,b,R=streamed(V,C,P,order,e,F(1,20),
            limit=20000000 if n>=18 else 3000000,
            chunk=65536 if n>=18 else 16384,verbose=verbose);t1=monotonic()-T
    assert a is not None and b<=F(1,20)
    res,err=reference_float(n,pauli_cone(U,t)[0],t)
    assert abs(res-a)<=b+err
    if (n,d)==(18,10):
        assert a==F(42656945802083,281474976710656)
        assert R[1:6]==(89960513,81686839,1349937,195518271,25)
    print("streamed anchor",n,d,"value",a,"cert",float(b),"observed",float(abs(res-a)+err),
          "plan solve secs",tuple(round(x,5) for x in (t0,t1)), "max RSS KiB",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
          "record",R[:7],"anchor pass data",R[-2],"packed messages",R[-1],flush=True)

if __name__=="__main__":
    from sys import argv
    if len(argv)==1:
        print("100 exact/approximate micro-tests: PASS",little(),flush=True)
    else:
        n,d=map(int,argv[1:3])
        assert (n,d) in ((15,16),(18,10)) and all(x=="--verbose" for x in argv[3:])
        bench(n,d,"--verbose" in argv[3:])
