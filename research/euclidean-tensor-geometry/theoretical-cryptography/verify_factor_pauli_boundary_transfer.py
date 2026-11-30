
"""Pauli-characteristic kernels of real quadratic packets and contraction."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from fractions import Fraction as F
from time import monotonic
from random import Random
import numpy as np
from verify_factor_fixed_affine_guard_search import ix, lin, mul, affine, affine_forms, subst, out
from verify_factor_observable_residual_stream import packet, packet_vector, deep_family

def bare_characteristic(K,L,n):
    # <K|X^a Z^b|L>; low blocks are a and b, high block is summed x.
    A,Q=K;B,P=L
    rows=[(u|(u<<(2*n)),v) for u,v in A]+[(u<<(2*n),v) for u,v in B]
    piv={};linear=[]
    cut=(1<<(2*n))-1
    for u,v in rows:
        while u>cut and u.bit_length()-1 in piv:
            z,w=piv[u.bit_length()-1];u^=z;v^=w
        if u>cut:piv[u.bit_length()-1]=u,v
        else:linear.append((u,v))
    Z=[{1<<i} for i in range(3*n)]
    for i,(u,v) in sorted(piv.items()):
        s={0} if v else set()
        for j in ix(u^(1<<i)):s^=Z[j]
        Z[i]=s
    left=[Z[i+2*n]^{1<<i} for i in range(n)]
    right=[Z[i+2*n] for i in range(n)]
    E=subst(Q,left)^subst(P,right)
    for i in range(n):E^=mul({1<<(i+n)},right[i])
    data=sum(1<<i for i in range(2*n,3*n) if i not in piv)
    scale=0
    while True:
        z=next((u for u in E if u&data==u and u.bit_count()==2),None)
        if z is None:break
        a=z&-z;b=z^a
        X={u^a for u in E if u&a and not u&b}
        Y={u^b for u in E if u&b and not u&a}
        E={u for u in E if not u&z}^mul(X,Y)
        data^=z;scale+=1
    for i in ix(data):
        b=1<<i
        Y={u^b for u in E if u&b}
        E={u for u in E if not u&b}
        assert all(u.bit_count()<=1 and u<=cut for u in Y)
        linear.append((sum(u for u in Y if u),int(0 in Y)))
        scale+=1
    assert all(u<=cut and u.bit_count()<=2 for u in E)
    return tuple(linear),frozenset(E),scale

def evaluate(J,z):
    A,Q,e=J
    if any((z&u).bit_count()%2!=v for u,v in A):return 0
    return (1-2*out(Q,z))*(1<<e)

def ccz_weight(a,t):
    if not a:return 2*int(t==0)
    if (a&t).bit_count()&1:return 0
    i=(a&-a).bit_length()-1
    m=7^(1<<i)
    return 1-2*((t>>i&1)^int(t&m==m))

def tables():
    for a in range(8):
        for t in range(8):
            wt=sum((-1)**(((v&t).bit_count()&1)^int(v==7)^int((v^a)==7)) for v in range(8))
            assert wt==4*ccz_weight(a,t)

def char_trials():
    rng=Random(429);count=checks=0
    for j in range(240):
        n=2+j%4;pair=[]
        for k in range(2):
            A=[(rng.randrange(1<<n),rng.randrange(2)) for _ in range(j%4)]
            P={u for u in range(1,1<<n) if u.bit_count()<=2 and rng.randrange(3)==0}
            K,s=packet(A,P,n)
            if K is None:break
            pair.append(K)
        if len(pair)<2:continue
        K,L=pair;D=bare_characteristic(K,L,n)
        A=packet_vector(K,n);B=packet_vector(L,n)
        for a in range(1<<n):
            for b in range(1<<n):
                y=sum(A[x^a]*v*(-1)**((x&b).bit_count()&1) for x,v in enumerate(B))
                assert evaluate(D,a|(b<<n))==y
                checks+=1
        count+=1
    return count,checks

def bool_factor(A,fn):
    V=tuple(sorted({v for v in A if v>=0}))
    m=len(V)
    assert m<=20
    addr={v:(1<<(m-1-i)) for i,v in enumerate(V)}
    ar=np.array([fn(tuple((-1-v) if v<0 else int(x&addr[v]!=0) for v in A))
                 for x in range(1<<m)],dtype=np.int64)
    return (V,ar.reshape((2,)*m))

def bool_network(U,n,t):
    X=[-1]*n;Z=[-2 if i==t else -1 for i in range(n)]
    m=e=0;F0=[]
    for op,*g in U[::-1]:
        if op=="H":
            i=g[0]
            if X[i]!=-1 and Z[i]!=-1:F0.append(bool_factor((X[i],Z[i]),lambda v:1-2*(v[0]&v[1])))
            X[i],Z[i]=Z[i],X[i]
        elif op=="P":
            i=g[0]
            if X[i]!=-1:F0.append(bool_factor((X[i],),lambda v:1-2*v[0]))
        else:
            assert op=="T"
            if all(X[i]==-1 for i in g):continue
            A=[X[i] for i in g];B=[Z[i] for i in g];Y=list(range(m,m+3));m+=3
            def f(v):
                a=sum(1<<i for i in range(3) if v[i])
                b=sum(1<<i for i in range(3) if v[i+3]!=v[i+6])
                return ccz_weight(a,b)
            F0.append(bool_factor(A+B+Y,f))
            for i,u in zip(g,Y):Z[i]=u
            e+=1
    return m,X+Z,F0,e

def with_character(net,J):
    m,V,A,e=net
    B,Q,r=J
    F0=A.copy()
    for u,v in B:
        F0.append(bool_factor([V[i] for i in ix(u)],lambda W:int(sum(W)%2==v)))
    for u in Q:
        F0.append(bool_factor([V[i] for i in ix(u)],lambda W:1-2*int(all(W))))
    return m,F0,e-r

def elimination(m,A,cap=22):
    lane=[set(q) for q,v in A];variables=set(range(m));plan=[];w=0;slots=0
    while variables:
        U={v:set() for v in variables}
        J={v:[] for v in variables}
        for k,scope in enumerate(lane):
            if not scope:continue
            for v in scope:
                U[v].update(scope);J[v].append(k)
        v=min(variables,key=lambda x:(len(U[x]),len(J[x]),x))
        inds=J[v]
        R=sorted(U[v]-{v})
        for i in inds:lane[i]=set()
        lane.append(set(R));plan.append((v,inds,R))
        w=max(w,len(R));slots+=(1<<len(R));variables.remove(v)
    if w>cap:return None,(w,slots)
    B=A.copy()
    for v,J,R in plan:
        S=R+[v]
        H=np.ones((2,)*len(S),dtype=object)
        if J:
            for j in J:
                r,a=B[j];ax=tuple(r.index(x) for x in S if x in r)
                shape=tuple(2 if x in r else 1 for x in S)
                H*=a.transpose(ax).reshape(shape)
                B[j]=None
        C=np.asarray(H.sum(axis=-1),dtype=object)
        B.append((R,C))
    E=1
    for x in B:
        if x is not None:
            r,v=x
            assert not r;E*=int(v.item())
    return E,(w,slots)

def reference(K,L,n,U,t):
    from verify_factor_observable_residual_stream import direct_turn
    V=packet_vector(L,n);h=0
    for g in U+[("P",t)]+U[::-1]:
        V=direct_turn(V,g);h+=g[0]=="H"
    return F(sum(x*y for x,y in zip(V,packet_vector(K,n))),1<<(h//2))

def path_trials():
    R=Random(42991)
    used=0
    for j in range(90):
        n=3+j%3;t=R.randrange(n)
        V=[R.choice((("H",R.randrange(n)),("T",*R.sample(range(n),3)),("P",R.randrange(n)))) for _ in range(1+j%17)]
        P={1<<i|1<<l for i in range(n) for l in range(i,n) if R.randrange(4)==0}
        Q={1<<i|1<<l for i in range(n) for l in range(i,n) if R.randrange(4)==0}
        K,s=packet(((1<<R.randrange(n),1),),P,n)
        L,w=packet((),Q,n)
        E,B,e=with_character(bool_network(V,n,t),bare_characteristic(K,L,n))
        z,S=elimination(E,B)
        assert z is not None and F(z)*F(2)**(-e)==reference(K,L,n,V,t)
        used+=1
    return used


from verify_factor_affine_readout_kernel import phase_kernel

class EndCache:
    def __init__(self, net,cap=20):
        self.m,self.V,self.A,self.e=net
        self.Z=sorted(set(self.V)-{-1,-2})
        self.L={v:1<<k for k,v in enumerate(self.Z)}
        self.F=[{0} if v==-2 else set() if v==-1 else {self.L[v]} for v in self.V]
        self.cache={};self.count=0;self.reject=0;self.peak=0;self.slots=0
        self.cap=cap

    def effect(self,J):
        self.count+=1
        B,Q,r=J;rows=[]
        for u,v in B:
            a=0
            for i in ix(u):
                f=self.V[i]
                if f==-2:v^=1
                elif f>=0:a^=self.L[f]
            rows.append((a,v))
        J,s=phase_kernel(rows,subst(Q,self.F),len(self.Z),2)
        if J is None:
            self.reject+=1
            return F(0)
        if J not in self.cache:
            R,P=J
            A=self.A.copy()
            for u,v in R:
                A.append(bool_factor([self.Z[i] for i in ix(u)],lambda B:int(sum(B)%2==v)))
            for q in P:
                A.append(bool_factor([self.Z[i] for i in ix(q)],lambda B:1-2*int(all(B))))
            z,(w,slots)=elimination(self.m,A,self.cap)
            if z is None:raise RuntimeError(f"boundary scope refused {w}")
            self.peak=max(self.peak,w);self.slots+=slots
            self.cache[J]=z
        return (s*self.cache[J])*F(2)**(r-self.e)


class KernelMerge:
    def __init__(self,net,cap=18):
        self.m,self.V,self.A,self.e=net
        self.Z=sorted(set(self.V)-{-1,-2})
        self.L={v:1<<k for k,v in enumerate(self.Z)}
        self.F=[{0} if v==-2 else set() if v==-1 else {self.L[v]} for v in self.V]
        self.cap=cap
        self.pair={};self.bound={}
        self.pool={};self.width=0;self.slots=0
    def coefficient(self,g,q,n,h):
        k=(g,q)
        if k in self.pair:
            J,w=self.pair[k]
            return J,w*F(2)**(-h)
        B,P,r=bare_characteristic(g,q,n)
        W=[]
        for u,v in B:
            a=0
            for i in ix(u):
                f=self.V[i]
                if f==-2:v^=1
                elif f>=0:a^=self.L[f]
            W.append((a,v))
        J,s=phase_kernel(W,subst(P,self.F),len(self.Z),2)
        if J is None:w=F(0)
        else:
            u=F(2)**((2*n-len(g[0])-len(q[0])+1)//2-r)
            self.bound[J]=min(self.bound.get(J,u),u)
            w=s*F(2)**r
        self.pair[k]=J,w
        self.pair[q,g]=J,w
        return J,w*F(2)**(-h)
    def add_moment(self,L,R,n,h):
        C={}
        for x,c in L.items():
            for y,d in R.items():
                k,w=self.coefficient(x,y,n,h)
                if k is not None and w:C[k]=C.get(k,F(0))+c*d*w
        return {k:v for k,v in C.items() if v}
    def value(self,J):
        if J in self.pool:return self.pool[J]
        B,P=J
        A=self.A.copy()
        for u,v in B:A.append(bool_factor([self.Z[i] for i in ix(u)],lambda V:int(sum(V)%2==v)))
        for u in P:A.append(bool_factor([self.Z[i] for i in ix(u)],lambda V:1-2*int(all(V))))
        w,(h,s)=elimination(self.m,A,self.cap)
        if w is None:raise RuntimeError("widened intermediate name")
        self.width=max(self.width,h);self.slots+=s
        r=F(w,1<<self.e)
        assert abs(r)<=self.bound[J]
        self.pool[J]=r
        return r
    def evaluate(self,C,tol):
        keys=set().union(*(set(D) for D in C));g={}
        for k in keys:g[k]=[abs(D.get(k,F(0)))*self.bound[k] for D in C]
        to_drop=set();failed=0;errs=[F(0)]*len(C)
        for k in sorted(keys,key=lambda u:(max(g[u]),u[0],tuple(sorted(u[1])))):
            trial=[a+b for a,b in zip(g[k],errs)]
            if not all(x<=tol for x in trial):continue
            to_drop.add(k);errs=trial
        V=[F(0)]*len(C)
        for k in sorted(keys-to_drop,key=lambda u:(u[0],tuple(sorted(u[1])))):
            w=self.value(k)
            for j,D in enumerate(C):
                if k in D:V[j]+=D[k]*w
        return V,errs,(len(keys),len(to_drop),len(keys)-len(to_drop))


from verify_factor_observable_residual_stream import prefix_at, pauli_effect, apply_pauli_fast, gram_fast

def fixed_pauli_controls():
    for n,d in ((9,4),(9,5),(9,6),(9,7),(12,5)):
        t,U=deep_family(n,d);j,R,h=prefix_at(U,n,24);V=U[j+1:]
        T=monotonic();base=bool_network(V,n,t);cp=monotonic()-T
        T=monotonic();P,e=pauli_effect(V,n,t,50000);pe=monotonic()-T
        assert P is not None
        results=[]
        L=list(R)
        for i,k in ((0,0),(1,2),(3,5),(4,10)):
            A,B=L[i],L[k]
            T=monotonic()
            m,F0,q=with_character(base,bare_characteristic(A,B,n))
            x,stat=elimination(m,F0,19)
            dt=monotonic()-T
            a=reference(A,B,n,V,t)
            T=monotonic()
            z=0
            for l,w in P.items():
                Y,s=apply_pauli_fast(B,l,n)
                z+=w*s*gram_fast(A,Y,n)
            dp=monotonic()-T
            assert a==F(z,1<<e)
            if x is not None:assert a==F(x)*F(2)**(-q)
            results.append((i,k,m,stat,str(a),round(dt,5),round(dp,5),x is not None))
        print("pair local transfer",n,d,"Paulis",len(P),"build TB/PT secs",
              round(cp,5),round(pe,5),"result",results,flush=True)

def compact_revive(m):
    n=1+2*m;U=[("T",0,i,i+m) for i in range(1,m+1)]+[("H",0)]
    K,q=packet(((1,0),),set(),n)
    L,s=packet(((1,1),),{1<<i|1<<(i+m) for i in range(1,m+1)},n)
    assert q==s==1
    T=monotonic();N=bool_network(U,n,0)
    V,A,e=with_character(N,bare_characteristic(K,L,n))
    y,stats=elimination(V,A,12)
    assert y is not None and F(y)*F(2)**(-e)==1<<(2*m)
    print("pair local transfer revival",m,n,"states",4**m,"m",V,
          "width,slots",stats,"normalized",F(y)*F(2)**(-e-n),"secs",round(monotonic()-T,5),flush=True)


if __name__=="__main__":
    from sys import argv
    assert all(x=="--controls" for x in argv[1:])
    tables()
    assert char_trials()==(212,65216) and path_trials()==90
    print("64 local transition entries, 65,216 characteristic entries, 90 exact circuits: PASS",flush=True)
    for m in (6,20,100):compact_revive(m)
    if "--controls" in argv:fixed_pauli_controls()
    print("Pauli boundary transfer: PASS",flush=True)
