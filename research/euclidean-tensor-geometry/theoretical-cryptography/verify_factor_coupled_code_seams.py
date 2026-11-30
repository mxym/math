from fractions import Fraction as F
from random import Random
from time import perf_counter
from verify_factor_stabilizer_code_seams import (
    affine,contract,deep_family,direct_cycle,plan,quotient_plan,random_physical,reduced,target,trellis)
from verify_factor_stabilizer_suffix_quotient import integer_moment,dyadic

def seeds():
    g=Random(8952);D={}
    for j in range(1055):
        n,U,t=random_physical(j,g)
        if j in (36,1054):D[j]=n,U,t
    return D

def native(m, interleave, bridge=True):
    S=seeds();d,U,t=S[1054];e,V,v=S[36];n=d*m+e
    def sh(g,k):return (g[0],*[q+k for q in g[1:]])
    if interleave:C=[sh(g,d*i) for g in U for i in range(m)]
    else:C=[sh(g,d*i) for i in range(m) for g in U]
    C.extend(sh(g,m*d) for g in V)
    if bridge:
        A=[("C",i*d+j,j) for i in range(1,m) for j in (1,2)]
        C+=A+[("H",t),("T",1,2,t),("H",t)]+A[::-1]
    C.extend(("C",d*i+t,d*m+v) for i in range(m))
    return n,C,d*m+v

def compile_native(m,interleave,do_old=False,do_new=False,bridge=True):
    n,C,t=native(m,interleave,bridge)
    ts=perf_counter();W,O,Ds,Tab=reduced(n,C,t);K,s=target(n,O,Ds);G=W[::-1]
    tc=perf_counter()-ts
    ts=perf_counter();D=trellis(W,n,K[0]);qt=quotient_plan(W,n,Tab[n:]);old=max(d-len(q) for d,q in zip(D[1],qt))
    # For both methods, the same residual physical word and tester.
    tp=perf_counter()-ts;ts=perf_counter();pl=plan(G,n,Tab[n:]);new=max(n-len(j) for j in pl[2]);tn=perf_counter()-ts
    v0=v1=None
    if do_old:
        ts=perf_counter();rr=integer_moment(W,n,K,s,D,Tab[n:]);a=dyadic(rr)
        v0=(str(a),rr[-1],round(perf_counter()-ts,4))
        assert a==(-F(1,4) if bridge else -F(1,2))
    if do_new:
        ts=perf_counter();a=contract(G,n,K,s,Tab[n:],pl);v1=str(a),round(perf_counter()-ts,4)
        assert a==(-F(1,4) if bridge else -F(1,2))
    if n<=13:assert direct_cycle(n,C,t)==(-F(1,4) if bridge else -F(1,2))
    print("native",m,interleave,bridge,n,len(W),old,new,[round(x,4) for x in (tc,tp,tn)],v0,v1,flush=True)


def local_parity(n,C,z):
    if not z:return F(1)
    k=(z&-z).bit_length()-1
    return direct_cycle(n,C+[("C",j,k) for j in range(n) if j!=k and z&(1<<j)],k)

def cut_bridge(m,cache=True):
    # Same interaction, evaluated at the unique cross-register gate.
    S=seeds();d,U,t=S[1054];e,V,v=S[36]
    ts=perf_counter();calls=0;out=F(0);tab={}
    for l,weight in ((0,1),(1,1),(2,1),(3,-1)):
        q=(1<<t)^(l<<1);prod=F(1)
        for i in range(m):
            if not cache or q not in tab:
                tab[q]=local_parity(d,U,q);calls+=1
            prod*=tab[q]
        out+=weight*prod
    out*=local_parity(e,V,1<<v)/2;calls+=1
    assert out==-F(1,4)
    print("cut physical bridge m/cache/local circuits/bias/seconds",m,cache,calls,out,round(perf_counter()-ts,6),flush=True)

def order_residual(G,n,reverse):
    from verify_factor_heisenberg_cube_fusion import rawmul
    # Guaranteed admissible ordering: an inverted pair was tested exactly.
    m=(n-3)//5
    def key(j):
        R=0
        for a,b,_ in G[j]:R|=a|b
        B=[i for i in range(m+1) if R&(31<<(5*i))]
        if reverse:B=[m-i for i in B]
        return max(B),len(B),min(B),j
    preds=[set() for _ in G]
    for i,P in enumerate(G):
        for j in range(i):
            Q=G[j]
            if rawmul(P,Q,n)!=rawmul(Q,P,n):preds[i].add(j)
    todo=set(range(len(G)));order=[]
    while todo:
        j=min((j for j in todo if not preds[j]&todo),key=key)
        order.append(j);todo.remove(j)
    return [G[j] for j in order],sum(i!=j for i,j in enumerate(order))

def reordered(m,bridge=True):
    n,C,t=native(m,True,bridge)
    W,O,Ds,Tab=reduced(n,C,t);K,s=target(n,O,Ds)
    for back in (False,True):
        ts=perf_counter();G,moved=order_residual(W[::-1],n,back);D=trellis(G[::-1],n,K[0]);r=integer_moment(G[::-1],n,K,s,D,Tab[n:])
        dt=perf_counter()-ts;ts=perf_counter();pl=plan(G,n,Tab[n:]);width=max(n-len(q) for q in pl[2])
        a=contract(G,n,K,s,Tab[n:],pl)
        assert dyadic(r)==a==(-F(1,4) if bridge else -F(1,2))
        print("legal reorder m/bridge/reverse/moved/old peak,visits,skips/seam width/old reorder+run,new plan+run",m,bridge,back,moved,r[-1],width,round(dt,5),round(perf_counter()-ts,5),flush=True)

def two_bridge(m,compute=False,spec=None,quiet=False):
    Z=seeds();d,U,t=Z[1054];e,V,v=Z[36];n=d*m+e;k=len(U)//2
    def sh(g,h):return (g[0],*[x+h for x in g[1:]])
    def local(part):return [sh(g,d*i) for g in part for i in range(m)]
    def cross(c1,c2,h):
        A=[("C",d*i+b,b) for i in range(1,m) for b in (c1,c2)]
        return A+[("H",h),("T",c1,c2,h),("H",h)]+A[::-1]
    if spec is None:spec=(23,2,0,3,3)
    k,c1,c2,h,axes=spec
    H=[('H',d*i+b) for i in range(m) for j,b in enumerate((c1,c2)) if axes>>j&1]
    C=local(U[:k])+H+cross(c1,c2,h)+H[::-1]+local(U[k:])+[sh(g,m*d) for g in V]
    C+=cross(1,2,t)+[("C",d*i+t,d*m+v) for i in range(m)]
    ts=perf_counter();W,O,Ds,Tab=reduced(n,C,d*m+v);K,s=target(n,O,Ds);p=plan(W[::-1],n,Tab[n:])
    if None in p[2]:w=None
    else:w=max(n-len(q) for q in p[2])
    D=trellis(W,n,K[0]);qt=quotient_plan(W,n,Tab[n:])
    old=None if D is None else max(v-len(q) for v,q in zip(D[1],qt))
    info=None
    if compute:
        ts0=perf_counter();a=contract(W[::-1],n,K,s,Tab[n:],p) if compute is True else None;tn=perf_counter()-ts0
        ts0=perf_counter();rr=integer_moment(W,n,K,s,D,Tab[n:]);to=perf_counter()-ts0
        if a is None:a=dyadic(rr);tn=None
        else:assert a==dyadic(rr)
        if n<=13:assert a==direct_cycle(n,C,d*m+v)
        info=(str(a),str((1-a)/2),rr[-1],None if tn is None else round(tn,4),round(to,4))
    if not quiet:print("two-cross m,spec,n,cubes,oldwidth,newwidth,rank,result",m,spec,n,len(W),old,w,max(p[3]),info,flush=True)
    return w,info

def evolve(v,C,n):
    h=0;v=v[:]
    for op,*qs in C:
        a=1<<qs[0]
        if op=="H":
            h+=1
            for x in range(1<<n):
                if not x&a:
                    y=x^a;v[x],v[y]=v[x]+v[y],v[x]-v[y]
        elif op=="C":
            b=1<<qs[1]
            for x in range(1<<n):
                if x&a and not x&b:v[x],v[x^b]=v[x^b],v[x]
        elif op=="X":v=[v[x^a] for x in range(1<<n)]
        else:
            assert op in ("P","CZ","T")
            a=sum(1<<q for q in qs);v=[-z if x&a==a else z for x,z in enumerate(v)]
    return v,h

def two_cut(m,spec=(23,2,0,3,3),show_spectrum=False):
    from verify_factor_stabilizer_code_seams import dense_act,par
    S=seeds();d,U,t=S[1054];e,V,v=S[36];k,c1,c2,target_bit,axes=spec
    ts=perf_counter();v0,h0=evolve([1]+[0]*31,U[:k],5)
    # Enumeration of the two mid-bridge Pauli branches and the final
    # derivative character. All local overlaps are signed, never squared.
    M=[]
    for first in (True,False):
        states=[]
        for u in range(8):
            a=(1<<target_bit) if first and u&4 else 0;b=0
            for i,q in enumerate((c1,c2)):
                if u>>i&1:
                    if axes>>i&1:a^=1<<q
                    else:b^=1<<q
            st,h1=evolve(dense_act((a,b,0),v0),U[k:],5);states.append(st)
        M.append([[[F(sum((-1)**par(x&((1<<t)^(l<<1)))*A[x]*B[x] for x in range(32)),1<<(h0+h1))
                    for B in states] for A in states] for l in range(4)])
    weights=[3]+[(-1 if u.bit_count()%2==0 else 1) for u in range(1,8)]
    a=F(0);coeff={};last=local_parity(e,V,1<<v)
    for l,w in enumerate((1,1,1,-1)):
        for i in range(8):
            for j in range(8):
                lam=M[1][l][i][j];b=F(w*weights[i]*weights[j],32)*M[0][l][i][j]*last
                a+=b*lam**(m-1);coeff[lam]=coeff.get(lam,0)+b
    if spec==(23,2,0,3,3):
        assert {x:y for x,y in coeff.items() if y}=={F(-1):F(1,64),F(-1,2):F(1,64),F(0):-F(1,16),F(1):-F(11,64),F(1,2):F(1,64)}
    if show_spectrum:print('nonzero lambda/coefficient',sorted((str(x),str(y)) for x,y in coeff.items() if y),flush=True)
    print("two-cut m / signed bias / exact probability / seconds",m,a,(1-a)/2,round(perf_counter()-ts,6),flush=True)
    return a

if __name__=="__main__":
    import sys
    m=int(sys.argv[1]) if len(sys.argv)>1 else 3
    for bridge in (False,True):
        for i in (False,True):compile_native(m,i,True,True,bridge)
        reordered(m,bridge)
    cut_bridge(m,False);cut_bridge(m,True)
    w,info=two_bridge(m,True if m<=2 else "old" if m<=6 else False)
    a=two_cut(m,show_spectrum=True)
    if info:assert F(info[0])==a
