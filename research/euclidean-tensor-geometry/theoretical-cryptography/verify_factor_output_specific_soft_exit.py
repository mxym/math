"""Exact operator norm obstructions and observation-specific activated soft exits."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

from fractions import Fraction as F
from collections import Counter
from time import monotonic
from verify_factor_constrained_signed_scaling import family
from verify_factor_fixed_affine_guard_search import ix

def cc_table():
    R={}
    for a in range(8):
        for b in range(8):
            T=[]
            for v in range(8):
                n=sum(1-2*((x==7)^(x^a==7)^((x&v).bit_count()&1)) for x in range(8))
                if not n:continue
                assert n%4==0
                assert (a&v).bit_count()%2==0
                y=b^v
                phase=((a&b).bit_count()-(a&y).bit_count())//2
                T.append((v,(n//4)*(1-2*(phase&1))))
            R[a,b]=T
    return R
TABLE=cc_table()

def check_local():
    def entry(a,b,x,y):
        if x!=(a^y):return 0
        return (1j**(a&b).bit_count())*(1-2*((b&y).bit_count()&1))
    for a,b in TABLE:
        for x in range(8):
            for y in range(8):
                z=2*entry(a,b,x,y)*(1-2*((x==7)^(y==7)))
                assert sum(c*entry(a,b^v,x,y) for v,c in TABLE[a,b])==z
    return 64

def expand(O,n,G,cap):
    M=(1<<n)-1
    mask=sum(1<<i for i in G)
    glob=[sum(1<<(n+G[j]) for j in ix(i)) for i in range(8)]
    found=False
    for x in O:
        if x&mask:found=True;break
    if not found:return None
    raw={}
    p,q,r=G
    def local(a,p,q,r):return ((a>>p)&1)|(((a>>q)&1)<<1)|(((a>>r)&1)<<2)
    for a,c in O.items():
        if not a&mask:
            d=raw.get(a,0)+2*c
            if d:raw[a]=d
            elif a in raw:del raw[a]
            continue
        u=local(a,p,q,r);v=local(a,n+p,n+q,n+r)
        for t,s in TABLE[u,v]:
            key=a^glob[t]
            d=raw.get(key,0)+s*c
            if d:raw[key]=d
            elif key in raw:del raw[key]
        if len(raw)>cap:return False
    return raw if len(raw)<=cap else False

def delta_cost(A,B,E):
    # New table B has one additional binary scale bit relative to A.
    diff={}
    for x in B.keys()|A.keys():
        c=B.get(x,0)-2*A.get(x,0)
        if c:diff[x]=c
    lo=F(sum(x*x for x in diff.values()),1<<(2*(E+1)))
    up=F(sum(abs(x) for x in diff.values()),1<<(E+1))
    return lo,up,len(diff)

def site_cost(O,n,e):
    M=(1<<n)-1
    u=[0]*n;v=[0]*n
    for a,c in O.items():
        bits=(a&M)|(a>>n);x=abs(c);y=c*c
        for p in ix(bits):u[p]+=x;v[p]+=y
    return [(i,F(w,1<<e),F(z,1<<(2*e))) for i,(w,z) in enumerate(zip(u,v)) if w]

def operator_echo(U,n,t,eps=F(1,20),cap=200000,sites=False):
    O={1<<(n+t):1};e=0;spent=F(0);M=(1<<n)-1
    N=Counter();cut=[];obstruct=None;by_site=None
    peak_count=1;peak_wires=1
    for j in range(len(U)-1,-1,-1):
        g=U[j];G=g[1:]
        if g[0]=='T':
            L=expand(O,n,G,cap)
            if L is None:
                N["hard"]+=1;continue
            if L is False:
                return (None,spent,N,cut,peak_count,peak_wires,obstruct,by_site,j)
            lo,up,ds=delta_cost(O,L,e)
            if up<=eps-spent:
                N["soft gate"]+=bool(up)
                N["hard"]+=not up
                if up:cut.append(j)
                spent+=up
            else:
                N["active CCZ"]+=1
                if lo>(eps-spent)**2:N["HS blocked CCZ"]+=1
                if lo and (obstruct is None or lo<obstruct):obstruct=lo
                O=L;e+=1
            if j==0 or U[j-1][0]!='T':
                C=site_cost(O,n,e)
                N["site checks"]+=len(C)
                for i,u,v in C:
                    if v>(eps-spent)**2:N["HS blocked sites"]+=1
                    if v and (by_site is None or v<by_site):by_site=v
                if sites:
                    while C:
                        i,u,v=min(C,key=lambda q:(q[1],q[0]))
                        if u>eps-spent:break
                        O={a:c for a,c in O.items() if not (a|a>>n)>>i&1}
                        spent+=u;N["soft sites"]+=1
                        C=site_cost(O,n,e)
        elif g[0]=='H':
            i=G[0];s=1<<i;w=s<<n
            L={}
            for a,c in O.items():
                u=bool(a&s);v=bool(a&w)
                b=a^(s|w) if u!=v else a
                L[b]=-c if u and v else c
            O=L
        else:
            assert g[0]=='P'
            s=1<<G[0]
            O={a:(-c if a&s else c) for a,c in O.items()}
        peak_count=max(peak_count,len(O))
        axes=0
        for a in O:axes|=(a&M)|(a>>n)
        peak_wires=max(peak_wires,axes.bit_count())
    ans=F(sum(c for a,c in O.items() if not a&M),1<<e)
    return (ans,spent,N,cut,peak_count,peak_wires,obstruct,by_site,None)

from fractions import Fraction as F
from random import Random
from time import monotonic
from verify_factor_regular_echo_stress import path_echo,exact_radical
from verify_factor_signed_role_contraction import make_system
from verify_factor_support_normalized_buckets import estimate
from verify_factor_constrained_signed_scaling import family,iso_coordinate
from verify_factor_fixed_affine_guard_search import ix,out
from verify_factor_vectorized_six_layer_scaling import vector_round,pauli_cone,reference_float

def best_raw(N,P,e,n,trials=24):
    k,Q,h,_=exact_radical(N,P)
    if Q is None:return None
    rng=Random(15300+n)
    E=[];seen=set()
    for j in range(trials):
        a=list(range(k));rng.shuffle(a);S=tuple(iso_coordinate(Q,k,a))
        if S in seen:continue
        seen.add(S)
        V,C,R=make_system(k,Q,S)
        w,work,order=estimate(V,C,R)
        E.append(((w,work,S),V,C,R,order,e+h,k))
    return min(E,key=lambda v:v[0])

def word_path(n,U,t):
    N,H,P=path_echo(n,U+[('P',t)]+list(reversed(U)))
    assert not H%2
    return N,N-H//2,P

def force_ones(N,P,M):
    pos={i:j for j,i in enumerate(i for i in range(N) if not M>>i&1)}
    A=set()
    for q in P:
        w=sum(1<<pos[j] for j in ix(q&~M))
        A.symmetric_difference_update({w})
    return len(pos),A

def synd_est(B,eps,limit=30000000,wlim=23):
    if B is None:return F(0),F(0),0,0
    (w,m,S),V,C,R,seq,e,k=B
    if w>wlim or m>limit:return None,None,w,m
    a,b,_=vector_round(V,C,R,seq,e,eps)
    return a,b,w,m

def deletion_certificate(n,U,t,j,eps=F(1,200),trials=24):
    assert U[j][0]=='T'
    V=U[:j]+U[j+1:]
    N,g,p=word_path(n,U,t)
    K,h,q=word_path(n,V,t)
    assert (N,g)==(K,h)
    changes=sorted(p^q)
    assert len(changes)<=2 and all(a.bit_count()<=3 for a in changes)
    terms=[(a,1,1) for a in changes]
    if len(changes)==2:terms.append((changes[0]|changes[1],-1,2))
    a=b=F(0);data=[]
    for C,sign,c in terms:
        d,r=force_ones(N,p,C)
        H=best_raw(d,r,g+c-C.bit_count(),n,trials)
        y,z,w,m=synd_est(H,eps/len(terms))
        data.append((C.bit_count(),w,m,y,z))
        if y is None:return None,None,changes,data
        a+=sign*y;b+=z
    return a,b,changes,data

def verify_pin():
    rnd=Random(543)
    for r in range(80):
        n=2+r%6
        P={i for i in range(1<<n) if i.bit_count()<=3 and rnd.randrange(7)==0}
        ch=set(rnd.sample(list(range(1<<n)),1+r%2))
        ch={a for a in ch if a.bit_count()<=3}
        base=sum((1-2*out(P,i))-(1-2*out(P^ch,i)) for i in range(1<<n))
        a=b=0
        for m in ch:
            k,S=force_ones(n,P,m)
            a+=2*sum(1-2*out(S,i) for i in range(1<<k))
        if len(ch)==2:
            k,S=force_ones(n,P,ch.pop()|ch.pop())
            b=4*sum(1-2*out(S,i) for i in range(1<<k))
        assert a-b==base
    return 80

def one_soft(n,limit=10):
    _,_,U=family(n)
    t=6
    START=monotonic()
    U,mask=pauli_cone(U[:-1]+[('H',t)],t)
    N,e,P=word_path(n,U,t)
    base=best_raw(N,P,e,n)
    bp=monotonic()
    a0,b0,_,_=synd_est(base,F(1,20))
    be=monotonic()
    assert a0 is not None
    start=monotonic()
    cc=[p for p,g in enumerate(U) if g[0]=='T'][:limit]
    cand=[]
    for j in cc:
        W=U[:j]+U[j+1:]
        J,h,Q=word_path(n,W,t)
        assert (J,h)==(N,e)
        alt=best_raw(J,Q,h,n)
        if alt is not None:cand.append((alt[0][:2],j,alt,W,U[j]))
    prep=monotonic()
    tested=[]
    for rank0,j,alt,W,g in sorted(cand,key=lambda x:(x[0],x[1]))[:3]:
        if rank0>=base[0][:2]:break
        x,y,h,K=deletion_certificate(n,U,t,j)
        tested.append((j,g,x,y,[z.bit_count() for z in h],[(z,w,m) for z,w,m,s,e in K]))
        if x is None or abs(x)+y>F(1,50):continue
        cert=monotonic()
        c,y0,w,m=synd_est(alt,F(3,100))
        if c is None:continue
        done=monotonic()
        p,q=reference_float(n,U,t)
        ref=monotonic()
        assert abs(c-p)<=abs(x)+y+y0+q
        assert abs(a0-p)<=b0+q
        assert abs(x)+y+y0<=F(1,20)
        for _,_,u,v,_,_ in tested[:-1]:
            assert u is None or abs(u)-v>F(1,50)
        K=(n,len(U),mask.bit_count(),base[0][:2],rank0,j,c,
           b0,abs(x)+y+y0,abs(c-p)+q,len(tested))
        print("output-specific deletion",
              n,K,"trials",tested,"base and ref seconds",
              round(be-START,5),round(ref-done,5),
              "soft total including same base plan",round(done-start+bp-START,5),
              "candidate scan, activation proof, clipped solve",
              tuple(round(v-u,5) for u,v in ((start,prep),(prep,cert),(cert,done))),flush=True)
        return K
    raise AssertionError(("no accepted candidate",n,tested))
OPERATOR=[
 (9,15,43,121667,9,None),
 (12,12,12,151173,12,29),
 (15,11,26,87537,15,39),
 (18,12,16,183265,16,47),
 (21,11,0,93985,18,77),
 (24,11,13,88825,16,91),
]
EXPECTED={
 12:((15,215103),(11,9951),13,F(132651,524288),2,F(33,1000)),
 15:((18,963223),(12,15999),15,F(868791,4194304),1,F(34,1000)),
 18:((18,1228991),(11,9617),19,F(1858209,8388608),1,F(37,1000)),
 24:((21,14338327),(14,99031),31,F(7154654063,34359738368),2,F(40,1000)),
}
if __name__=="__main__":
    import sys
    assert all(x=="--quick" for x in sys.argv[1:])
    assert check_local()==64
    assert verify_pin()==80
    for n,g,s,peak,w,cap in (OPERATOR[:1] if "--quick" in sys.argv else OPERATOR):
        _,_,U=family(n)
        ans,spent,N,cut,peak0,w0,h,site,cap0=operator_echo(U[:-1]+[('H',6)],n,6,sites=True)
        assert (peak0,w0,cap0)==(peak,w,cap)
        assert N["active CCZ"]==N["HS blocked CCZ"]==g
        assert N["site checks"]==N["HS blocked sites"]==s
        assert spent==0 and not cut and not N["soft sites"]
        if cap is None:assert ans==F(3309,8192)
        print("operator-only exit",n,(ans,N,peak0,w0,h,site,cap0),flush=True)
    for n in ((12,) if "--quick" in sys.argv else (12,15,18,24)):
        K=one_soft(n)
        p,q,i,z,t,b=EXPECTED[n]
        assert K[3:7]==(p,q,i,z) and K[-1]==t and K[-3]<=b
    print("soft exit physical certificates: exact PASS")
