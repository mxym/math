#!/usr/bin/env python3
"""Exact range-typed and streamed signed-bucket benchmarks."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from fractions import Fraction as F
from math import prod
from time import monotonic
import resource
import numpy as np
from verify_factor_online_pruned_buckets import metadata,dense_signed
from verify_factor_vectorized_six_layer_scaling import plan_scopes

TYPES=(np.int8,np.int16,np.int32,np.int64,object)
BOUND=(127,32767,2147483647,9223372036854775807)
def dtype_for(bound):
    return TYPES[sum(bound>b for b in BOUND)]

def pieces(R,child,v,pin):
    K=tuple(i for i in R if i not in pin)
    ids={a:i for i,a in enumerate(pin)}
    ds=[(C,tuple(2 if i in C else 1 for i in K)) for C in child]
    for u in range(1<<len(pin)):
        p=tuple(u>>(len(pin)-1-i)&1 for i in range(len(pin)))
        targets=tuple(p[ids[a]] if a in ids else slice(None) for a in R)
        keys=[tuple(-1 if a==v else p[ids[a]] if a in ids else slice(None) for a in C)
              for C,D in ds]
        yield K,targets,keys,tuple(D for C,D in ds)

def outer_exact(F,X,maxwidth=12):
    F=list(F);peak=sum(a.size for _,a in F);cost=0
    for v in X:
        B=[(I,a) for I,a in F if v in I];F=[(I,a) for I,a in F if v not in I]
        if not B:F.append(((),np.array(2,dtype=np.int8)));continue
        D=tuple(sorted(set().union(*(set(I) for I,a in B))-{v}));K=D+(v,)
        if len(K)>maxwidth:
            raise ArithmeticError("exterior width exceeds small-exact cap")
        ub=2*prod(max(abs(int(a.min())),abs(int(a.max()))) for _,a in B)
        ty=dtype_for(ub)
        T=np.ones((2,)*len(K),dtype=ty)
        for I,a in B:
            T*=a.transpose(tuple(I.index(i) for i in K if i in I)).reshape(tuple(2 if i in I else 1 for i in K))
        val=T.sum(axis=-1,dtype=ty)
        if not (val.min()==val.max()==1):F.append((D,val))
        peak=max(peak,T.size+sum(a.size for _,a in F));cost+=T.size*len(B)
    return F,(peak,cost)

def narrow(V,C,P,seq,e,tbits=18,compress=True,verbose=False,fused=False):
    S,A,n0,roots=plan_scopes(V,P,C,seq)
    W=[a.astype(np.int8) for a,_ in A];maxs=[1]*n0
    total=0;livepk=0;allocated=0;tiles=0;ops=0;dtypes=[0]*len(TYPES);profile=[]
    T=monotonic();cut=None;need=None;outer=None
    if fused:
        E=metadata(S,n0,V,C,e)
        cand=[(len(S[n0+j][0]),-j) for j,(X,L) in enumerate(E) if len(X)<=2]
        if cand:
            cut=n0-max(cand)[1];X,L=E[cut-n0]
            outer,outer_stats=outer_exact([(S[i][0],A[i][0].astype(np.int8)) for i in L],X)
            outer_bound=prod(max(abs(int(a.min())),abs(int(a.max()))) for _,a in outer)
            need={cut};todo=[cut]
            while todo:
                q=todo.pop()
                for i in S[q][1]:
                    if i>=n0 and i not in need:need.add(i);todo.append(i)
    folded=None;exterior_joins=0
    for j,(R,J,v) in enumerate(S[n0:],n0):
        if need is not None and j not in need:
            W.append(None);maxs.append(0);continue
        out_bound=2*prod(maxs[i] for i in J)
        ty=dtype_for(out_bound)
        if ty is object and len(R)>18:raise ArithmeticError("wide Python-integer bucket exceeds benchmark cap")
        dtypes[TYPES.index(ty)]+=1
        final=j==cut
        B=None if final else np.empty((2,)*len(R),dtype=ty)
        out_bytes=0 if final else B.nbytes
        total+=0 if final else B.size
        live0=sum(Q.nbytes for Q in W if Q is not None)
        livepk=max(livepk,live0+out_bytes)
        here=0
        p=R[:max(0,len(R)-tbits)]
        cs=[S[i][0] for i in J]
        mn=mx=0
        if final:folded=0
        for K,to,keys,sizes in pieces(R,cs,v,p):
            Z=[]
            for b in (0,1):
                ar=np.ones((2,)*len(K),dtype=ty)
                if out_bound:
                    for m,i in enumerate(J):
                        q=tuple(b if u==-1 else u for u in keys[m])
                        view=np.asarray(W[i][q],dtype=W[i].dtype).reshape(sizes[m])
                        np.multiply(ar,view,out=ar)
                else:ar.fill(0)
                Z.append(ar)
            np.add(Z[0],Z.pop(),out=Z[0])
            local=live0+out_bytes+2*Z[0].nbytes
            tiles+=1;ops+=2*Z[0].size*len(J)
            if final:
                fixed={u:z for u,z in zip(R,to) if not isinstance(z,slice)}
                bnd=out_bound*outer_bound
                typ=dtype_for(bnd)
                B0=Z[0].astype(typ,copy=True)
                for C0,q in outer:
                    a0=np.asarray(q[tuple(fixed.get(i,slice(None)) for i in C0)],dtype=q.dtype)
                    B0*=a0.reshape(tuple(2 if i in C0 else 1 for i in K))
                st=np.int64 if bnd*Z[0].size<1<<63 else object
                folded+=int(B0.sum(dtype=st))
                exterior_joins+=Z[0].size
                local=max(local,live0+Z[0].nbytes+B0.nbytes)
            elif p:B[to]=Z[0]
            else:B=Z[0]
            here=max(here,local);allocated=max(allocated,local)
            mn=min(mn,int(Z[0].min()));mx=max(mx,int(Z[0].max()))
        ma=max(-mn,mx);assert ma<=out_bound
        for i in J:W[i]=None
        if not final and compress and dtype_for(ma)!=ty:
            here=max(here,live0+B.nbytes+B.size*np.dtype(dtype_for(ma)).itemsize)
            allocated=max(allocated,here);B=B.astype(dtype_for(ma))
        W.append(B);maxs.append(ma)
        if len(R)>=18:profile.append((j-n0,len(R),TYPES.index(ty),TYPES.index(dtype_for(ma)),ma,here))
    z=F(2)**(e-len(V))*(folded if cut is not None else prod(int(W[i].item()) for i in roots))
    return z,(len(seq),max((len(q[0]) for q in S[n0:]),default=0),total,tiles,ops,livepk,allocated,dtypes,cut-n0 if cut is not None else None,exterior_joins,outer_stats if cut is not None else None,
              round(monotonic()-T,5),profile if verbose else [max((m[-1],m) for m in profile)[-1]] if profile else [])

def pick_pins(V,C,P,seq,k):
    S,A,n0,L=plan_scopes(V,P,C,seq)
    masks=[sum(1<<i for i in R) for R,_,_ in S[n0:]]
    pins=0;left=set(V)
    for j in range(k):
        def score(u):
            b=pins|1<<u
            sizes=[(m&~b).bit_count() for m in masks]
            return max(sizes),sum(1<<n for n in sizes),u
        u=min(left,key=score);left.remove(u);pins|=1<<u
    return tuple(i for i in V if (pins>>i)&1)

def restrict(Q,m,b):
    R=set();zero=m^b
    for a in Q:
        if a&zero:continue
        t=a&~m
        if t in R:R.remove(t)
        else:R.add(t)
    return R

def sliced(V,C,P,seq,e,k=3,tbits=18):
    S=pick_pins(V,C,P,seq,k);m=sum(1<<i for i in S)
    V0=[i for i in V if not m>>i&1];q0=[i for i in seq if not m>>i&1]
    ans=F(0);rows=[];zero=0
    for y in range(1<<k):
        b=sum(1<<u for j,u in enumerate(S) if y>>j&1)
        R=[restrict(Q,m,b) for Q in C]
        if {0} in R:zero+=1;continue
        C0=[q for q in R if q]
        u,z=narrow(V0,C0,restrict(P,m,b),q0,e,tbits,True,False,True)
        ans+=u
        rows.append(z)
    if not rows:return F(0),(S,zero,0,0,0,0,0,0,0,0)
    return ans/(1<<k),(S,zero,max(z[1] for z in rows),sum(z[2] for z in rows),sum(z[3] for z in rows),
                        sum(z[4] for z in rows),max(z[5] for z in rows),max(z[6] for z in rows),
                        sum(z[9] for z in rows),round(sum(z[11] for z in rows),5))


def benchmark(n,d,mode,tbits=18,verbose=False):
    from verify_factor_observable_residual_stream import deep_family
    from verify_factor_vectorized_six_layer_scaling import choose_factors,reference_float,pauli_cone
    t,U=deep_family(n,d)
    T=monotonic();row,V,C,P,seq,e=choose_factors(n,U,t);plan=monotonic()-T
    T=monotonic()
    if mode=="old":ans,S=dense_signed(V,C,P,seq,e)
    elif mode.startswith("slice"):ans,S=sliced(V,C,P,seq,e,int(mode[5:]),tbits)
    else:ans,S=narrow(V,C,P,seq,e,tbits,compress=(mode!="uncast"),verbose=verbose,fused=(mode=="fused"))
    wall=monotonic()-T
    if ans is None:raise RuntimeError("allocation guard")
    assert abs(ans)<=1
    if (n,d)==(18,10):assert ans==F(42647995605099,281474976710656)
    T=monotonic();G,_=pauli_cone(U,t);b,be=reference_float(n,G,t);vector=monotonic()-T
    assert abs(ans-b)<=be
    print("equal physical",n,d,mode,tbits,ans,
         "plan,solve,vector s",(round(plan,5),round(wall,5),round(vector,5)),
         "Peak RSS KiB",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
         "stats",S,flush=True)


def fixture():
    from random import Random
    from verify_factor_fixed_affine_guard_search import out
    r=Random(43933);counts=[0,0,0];max_width=0
    for h in range(150):
        n=1+h%9;V=list(range(n));seq=V.copy();r.shuffle(seq)
        C=[{a for a in range(1<<n) if a.bit_count()<=2 and r.randrange(22)==0}
           for _ in range(h%5)]
        P={a for a in range(1<<n) if a.bit_count()<=3 and r.randrange(13)==0}
        e=h%7-3
        ans=F(2)**(e-n)*sum((1-2*out(P,x)) for x in range(1<<n) if not any(out(q,x) for q in C))
        for i,found in enumerate((narrow(V,C,P,seq,e,4),narrow(V,C,P,seq,e,4,fused=True),sliced(V,C,P,seq,e,min(3,n),4))):
            a,S=found;assert a==ans
            counts[i]+=1
        max_width=max(max_width,len(V))
    V=list(range(151));P={(3<<i) for i in range(150)}
    for fused in (False,True):
        ans,z=narrow(V,[],P,V,0,4,fused=fused)
        assert ans==F(1,1<<75) and z[7][-1]>0
    print("independent signed fixtures, max direct width and object-chain proof",counts,max_width,"PASS",flush=True)


def suite(n,d,reps):
    from multiprocessing import get_context
    from statistics import median
    from verify_factor_observable_residual_stream import deep_family
    from verify_factor_vectorized_six_layer_scaling import choose_factors,reference_float,pauli_cone
    t,U=deep_family(n,d);T=monotonic()
    row,V,C,P,seq,e=choose_factors(n,U,t);plan=monotonic()-T
    print("frozen input",n,d,row,"shared plan s",round(plan,6),flush=True)
    c=get_context("fork");ans0=None
    modes=([("raw",18),("narrow",18),("fused",20),("slice2",18),("slice3",18),("slice4",18)]
           if n==18 else [("raw",18),("fused",18),("slice2",16)])
    for mode,b in modes:
        times=[];rss=[];stats=None
        for k in range(reps):
            r,s=c.Pipe(duplex=False)
            def work():
                try:
                    t0=monotonic()
                    if mode=="raw":a,st=dense_signed(V,C,P,seq,e)
                    elif mode.startswith("slice"):a,st=sliced(V,C,P,seq,e,int(mode[-1]),b)
                    else:a,st=narrow(V,C,P,seq,e,b,fused=mode=="fused")
                    s.send((a,st,monotonic()-t0,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss))
                finally:s.close()
            q=c.Process(target=work);q.start();s.close()
            a,stats,wall,peak=r.recv();r.close();q.join()
            assert q.exitcode==0 and a is not None
            if ans0 is None:ans0=a
            assert a==ans0
            times.append(wall);rss.append(peak)
        print("cold solve",mode,"equal",str(ans0),"s",
              [round(x,6) for x in times],"median",round(median(times),6),
              "RSS KiB",rss,"stats",stats,flush=True)
    T=monotonic();G,_=pauli_cone(U,t);y,err=reference_float(n,G,t);dt=monotonic()-T
    assert abs(ans0-y)<=err
    print("state-vector comparator",round(dt,6),"enclosure diff upper",float(abs(ans0-y)+err),flush=True)

def elim_support(F,X,cap):
    # A Boolean mini-bucket relaxation: introducing independent witnesses
    # for split groups only enlarges the exterior projection.
    F=list(F);X=set(X);peak=sum(a.size for _,a in F);op=0;split=0
    while X:
        U={i:set() for i in X}
        for J,_ in F:
            for i in J:
                if i in X:U[i].update(J)
        v=min(X,key=lambda i:(len(U[i]),i));X.remove(v)
        B=[(J,a) for J,a in F if v in J]
        if not B:continue
        F=[(J,a) for J,a in F if v not in J]
        L=[]
        for I,a in sorted(B,key=lambda x:-len(x[0])):
            J=set(I)-{v}
            P=[(len(J|Q),k) for k,(Q,_) in enumerate(L) if len(J|Q)<=cap]
            if P:
                _,k=min(P);L[k][0].update(J);L[k][1].append((I,a))
            else:L.append((J,[(I,a)]))
        split+=len(L)-1
        for J,M in L:
            S=tuple(sorted(J))+(v,)
            Q=np.ones((2,)*len(S),dtype=bool);op+=Q.size*len(M)
            for I,a in M:
                Q&=a.transpose(tuple(I.index(i) for i in S if i in I)).reshape(tuple(2 if i in I else 1 for i in S))
            Q=np.any(Q,axis=-1)
            if not np.any(Q):return [((),np.array(False))],(peak,op,split)
            if not Q.all():F.append((S[:-1],Q))
        peak=max(peak,sum(a.size for _,a in F))
    return F,(peak,op,split)

def direct_profile():
    from verify_factor_observable_residual_stream import deep_family
    from verify_factor_vectorized_six_layer_scaling import choose_factors,plan_scopes
    from time import monotonic
    for n,d in ((15,16),(18,10)):
        t,U=deep_family(n,d);row,V,C,P,seq,e=choose_factors(n,U,t)
        S,A,n0,L=plan_scopes(V,P,C,seq)
        ext=metadata(S,n0,V,C,e)
        print("new test",n,d,flush=True)
        jset=(132,133,135,136,138,139,140,141) if n==18 else (120,155,233,246)
        for j in jset:
            R,J,v=S[n0+j];X,k=ext[j]
            F=[(S[l][0],A[l][0].astype(bool)) for l in k if not A[l][1]]
            assert all(set(y).issubset(set(R)|set(X)) for y,_ in F)
            before=monotonic()
            results=[]
            for cap in (9,12,15):
                Q,info=elim_support(F,X,cap)
                results.append((cap,len(Q),tuple(round(float(a.mean()),4) for _,a in Q if a.mean()<.9),info))
            print(j,len(R),len(X),results,"s",round(monotonic()-before,4),flush=True)

if __name__=="__main__":
    import sys
    if len(sys.argv)==1:fixture()
    elif sys.argv[1]=="guards":direct_profile()
    elif sys.argv[3]=="suite":suite(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[4]))
    else:benchmark(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),"--verbose" in sys.argv)
