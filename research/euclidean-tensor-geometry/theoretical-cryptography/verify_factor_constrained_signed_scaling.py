"""Signed constraint/phase telescoping on six CCZ layers at fixed physical error."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

from verify_factor_signed_role_contraction import residual, make_system, subst as eliminate_variable
from verify_factor_regular_echo_stress import exact_circuit, matching
from verify_factor_fixed_affine_guard_search import ix, out, rank, gauss
from verify_factor_physical_signed_cubic_telescope import average, xorf_int
from itertools import combinations
from collections import Counter
from random import Random
from time import monotonic

def family(n):
    rng=Random(2026113000+n)
    if n>=9:
        M=matching(n,rng)
    else:
        M=[]
        while len(M)<3:
            Q=list(range(n));rng.shuffle(Q)
            Q=tuple(sorted(tuple(sorted(Q[i:i+3])) for i in range(0,n,3)))
            if Q not in M:M.append(Q)
    t=n//2
    U=[('H',i) for i in range(n)]
    for j in range(6):
        U.extend(('T',*v) for v in M[j%3])
        if j<5:U.extend(('H',i) for i in range(n))
    U.append(('H',t))
    return M,t,U

def iso_coordinate(P,N,rng):
    G=[0]*N;Q=(1<<N)-1
    for a in P:
        for i in ix(a):G[i]|=a^(1<<i)
    chosen=[]
    while Q:
        v=min(ix(Q),key=lambda i:((G[i]&Q).bit_count(),rng[i]))
        chosen.append(v)
        Q&=~((1<<v)|G[v])
    return sorted(chosen)

def triangles(X,rows,phase,cap=6000):
    U=set(X);R=[set(p) for p in rows if p];P=set(phase);w=0
    while R:
        if {0} in R:return (None,None,None,w)
        incid=Counter(i for p in R+[P] for t in p for i in ix(t))
        B=[]
        for j,ph in enumerate(R):
            bad=0
            for t in ph:
                if t.bit_count()>1:bad|=t
            for t in ph:
                if t.bit_count()!=1 or t&bad:continue
                i=t.bit_length()-1
                B.append(((len(ph)-2)*(incid[i]-1),len(ph),j,i))
        if not B:break
        _,_,j,i=min(B)
        rr=R[j]^{1<<i}
        pp=eliminate_variable(P,i,rr)
        R2=[eliminate_variable(a,i,rr) for j0,a in enumerate(R) if j0!=j]
        if len(pp)+sum(map(len,R2))>cap:break
        R=[a for a in R2 if a];P=pp
        U.remove(i);w+=1
    return (sorted(U),R,P,w)

def prepare(n,M,t):
    N,P,e=residual(n,M,0,t)
    rng=Random(15300+n)
    A=[]
    for trial in range(24):
        order=list(range(N))
        rng.shuffle(order)
        S=iso_coordinate(P,N,order)
        V,Q,R=make_system(N,P,S)
        X,Z,H,w=triangles(V,Q,R)
        if X is None:return (N,e,S,[],[],set(),w,0)
        key=(len(X),e-w,max(max((a.bit_count() for a in H),default=0),
                  max((a.bit_count() for q in Z for a in q),default=0)),
                  len(H)+sum(map(len,Z)),tuple(S))
        A.append((key,S,X,Z,H,w))
    key,S,X,Q,R,w=min(A,key=lambda z:z[0])
    return (N,e,S,X,Q,R,w,e-w)
    
from verify_factor_physical_signed_cubic_telescope import compress_groups, add_into
from verify_factor_fixed_affine_guard_search import affine, affine_forms, subst
from verify_factor_signed_role_contraction import table_sum
from fractions import Fraction as F
from collections import defaultdict

def compact(X,Q,P):
    pos={u:i for i,u in enumerate(X)}
    def mp(a):return sum(1<<pos[i] for i in ix(a))
    return {mp(a) for a in P},tuple(frozenset(mp(a) for a in q) for q in Q)

def canonical(P,C,n,W):
    if any(c=={0} for c in C):return None,F(0)
    C=tuple(sorted(set(frozenset(c) for c in C if c),key=lambda v:tuple(sorted(v))))
    if 0 in P:P=P^{0};W=-W
    allterms=set(P).union(*C)
    U=0
    for a in allterms:U|=a
    V=list(ix(U))
    G,R=compact(V,C,P)
    return len(V),frozenset(G),R,W

def add_chart(D,P,C,n,W):
    if not W:return
    if any(q=={0} for q in C):return
    d,p,q,w=canonical(P,C,n,W)
    add_into(D,(d,p,q),w)

def activation(P,C,n,M,L):
    rows=[(1<<i,1) for i in ix(M)]+[(L,1)]
    o,B=affine(tuple(rows),n)
    assert len(B)==n-len(rows)
    A=affine_forms(o,B,0,n)
    return subst(P,A),[subst(S,A) for S in C],len(B)

def chart_simp(P,C,n,W):
    if not C:return P,C,n,W
    X,R,Q,r=triangles(range(n),C,P)
    if X is None:return None,None,0,F(0)
    Q,R=compact(X,R,Q)
    return Q,R,len(X),W*F(2)**(-r)

def signed_compile(P,C,n,W,D,extra=True):
    R=set(P);A=[set(q) for q in C]
    result={};count=Counter();degree=Counter()
    def branch(f,eqs,M,L,w,n0):
        U,V,k=activation(f,eqs,n0,M,L)
        count["branches"]+=1
        if extra:U,V,k,w=chart_simp(U,V,k,w)
        if not w:count["zeros"]+=1;return
        add_chart(result,U,V,k,w)
    for h in range(max((t.bit_count() for t in R),default=0),D,-1):
        for M,L,H in compress_groups(R,h):
            R^=H
            count["phase"]+=1;degree[h]+=1
            branch(R,A,M,L,-2*W*F(2)**(-h),n)
    for j,Q in enumerate(A):
        for h in range(max((t.bit_count() for t in Q),default=0),D,-1):
            for M,L,H in compress_groups(Q,h):
                Q^=H
                count["guard"]+=1;degree[h]+=1
                branch(R^Q,A[:j]+A[j+1:],M,L,-W*F(2)**(-h),n)
    if extra:R,A,n,W=chart_simp(R,A,n,W)
    add_chart(result,R,A,n,W)
    return result,count,degree

def prune(D,eps):
    stats={};use={};drop=[]
    candidates=sorted(D.items(),key=lambda x:(abs(x[1])/F(2)**x[0][0],abs(x[1]),
        x[0][0],tuple(sorted(x[0][1])),tuple(tuple(sorted(c)) for c in x[0][2])))
    used=F(0)
    for k,w in candidates:
        if used+abs(w)<=eps:
            used+=abs(w);drop.append(k)
        else:use[k]=w
    return use,used,drop

def phaseval(J):
    n,P,C=J
    if n<=2:
        return F(sum(1-2*out(P,v) for v in range(1<<n) if not any(out(c,v) for c in C)),1<<n)
    if not C and all(a.bit_count()<=2 for a in P):return gauss(P)
    return F(table_sum(list(range(n)),list(C),P)[0],1<<n)


def small_checks():
    rng=Random(4110);anydrop=0
    for j in range(96):
        n=2+j%6
        P={a for a in range(1<<n) if a.bit_count()<=4 and rng.randrange(9)==0}
        C=[{a for a in range(1<<n) if a.bit_count()<=4 and rng.randrange(11)==0}
           for _ in range(j%4)]
        w=F((-1)**j*(j%7+1),2**(1+j%4))
        ans=w*F(sum(1-2*out(P,x) for x in range(1<<n)
           if not any(out(c,x) for c in C)),1<<n)
        R,G,H=signed_compile(P,C,n,w,1+j%3)
        got=sum(v*phaseval(k) for k,v in R.items())
        assert got==ans,(j,ans,got)
        U,E,F0=prune(R,F(1,20))
        q=sum(v*phaseval(k) for k,v in U.items())
        assert abs(ans-q)<=E<=F(1,20)
        anydrop+=bool(F0)
    return anydrop

def bench(n):
    eps=F(1,20);start=monotonic()
    M,t,U=family(n)
    N,g,S,V,Q,R,w,e=prepare(n,M,t)
    P,C=compact(V,Q,R)
    prep=monotonic()
    A,G,J=signed_compile(P,C,len(V),F(2)**e,3)
    T,err,dropped=prune(A,eps)
    compile_end=monotonic()
    est=sum(v*phaseval(k) for k,v in T.items())
    finish=monotonic()
    exact=exact_circuit(n,U,t)
    ref=monotonic()
    assert abs(exact-est)<=err<=eps
    K=(n,N,g,len(S),w,e,len(V),len(A),len(T),len(dropped),max((k[0] for k in T),default=0),
       sum(1<<k[0] for k in T),err,est,exact,abs(exact-est),dict(G))
    print("benchmark",K,"timings preparation/compile/evaluate/reference",
          [round(b-a,5) for a,b in zip((start,prep,compile_end,finish),
           (prep,compile_end,finish,ref))],flush=True)
    return K,A

def graph_factors(J):
    n,P,C=J
    f=list(range(n))
    def root(x):
        while x!=f[x]:
            f[x]=f[f[x]];x=f[x]
        return x
    def join(mask):
        a=list(ix(mask))
        if a:
            r=root(a[0])
            for i in a[1:]:f[root(i)]=r
    for q in P:join(q)
    for S in C:
        u=0
        for q in S:u|=q
        join(u)
    scopes=defaultdict(list);phase=defaultdict(set);eqs=defaultdict(list)
    for i in range(n):scopes[root(i)].append(i)
    for q in P:
        assert q
        phase[root(next(ix(q)))].add(q)
    for S in C:
        i=next(i for q in S if q for i in ix(q))
        eqs[root(i)].append(S)
    cert=[]
    for r,X in scopes.items():
        P0,C0=compact(X,eqs[r],phase[r])
        cert.append((len(X),frozenset(P0),C0))
    return cert

def cmp_factor(J):
    k,P,C=J
    return k,tuple(sorted(P)),tuple(tuple(sorted(c)) for c in C)

def is_small(J,cap):
    return J[0]<=cap or (not J[2] and all(t.bit_count()<=2 for t in J[1]))

def graph_collect(A,cap=6):
    cache={};const=F(0);B={};calls=cost=0;bound=F(0);zero=0
    for x,w in A.items():
        keep=[]
        for j in graph_factors(x):
            if is_small(j,cap):
                if j not in cache:
                    cache[j]=phaseval(j);calls+=1
                    if j[2] or any(t.bit_count()>2 for t in j[1]):cost+=1<<j[0]
                w*=cache[j]
                if not w:break
            else:
                keep.append(j)
        if not w:zero+=1;continue
        if not keep:
            const+=w;continue
        b=tuple(sorted(keep,key=cmp_factor))
        add_into(B,b,w)
    return const,B,calls,cost,zero

def graph_finish(A,eps,cap=6):
    c,G,early,work,zero=graph_collect(A,cap)
    nodelist=sorted(G.items(),key=lambda j:(abs(j[1])/sum(1<<a[0] for a in j[0]),
                                            abs(j[1]),tuple(cmp_factor(k) for k in j[0])))
    R=[];err=F(0)
    for J,w in nodelist:
        if err+abs(w)<=eps:err+=abs(w)
        else:R.append((J,w))
    val=c;calls=0;cache={}
    for L,w in R:
        for J in L:
            if J not in cache:cache[J]=phaseval(J);calls+=1;work+=1<<J[0]
            w*=cache[J]
            if not w:break
        val+=w
    return val,err,(len(G),len(R),early,calls,work,zero,
                  max((v[0] for L,w in R for v in L),default=0))

def check_factor():
    rng=Random(4593)
    for t in range(80):
        n=3+t%6
        P={a for a in range(1,1<<n) if a.bit_count()<=3 and rng.randrange(17)==0}
        C=[{a for a in range(1,1<<n) if a.bit_count()<=2 and rng.randrange(20)==0}
           for _ in range(t%3)]
        D={}
        add_chart(D,P,C,n,F(1))
        a=sum(w*phaseval(J) for J,w in D.items())
        b,e,st=graph_finish(D,F(1,20),t%4)
        assert abs(a-b)<=e<=F(1,20)
    return 80

def named_core():
    from verify_factor_physical_signed_cubic_telescope import (chart,reduce_symbolic,
        canonical,compile_steps,find_guards,census,EXPECTED)
    result=[]
    O=defaultdict(dict)
    for w,b,p,d,g,P in chart():
        Z,r,_,_=reduce_symbolic(P,p,d)
        if Z is not None:
            Q,Y,X=Z
            K,W=canonical(Q,Y,X,F(2)**(g-r))
            add_into(O[w],K,W)
    for w,T in sorted(O.items()):
        L,H,c,S=compile_steps(T,3,3)
        safe=next(t for t in S if t[3]<=F(1,20))
        assert safe is S[-1]
        value=c;terms=0
        for (p,d,P),W in L.items():
            G=find_guards(P,p,d);C=list(ix(G))
            todo=[i for i in range(p+d) if not G>>i&1]
            perm={i:j for j,i in enumerate(C+todo)}
            Q={sum(1<<perm[i] for i in ix(t)) for t in P}
            _,u,_=census(Q,len(C),len(todo),0)
            value+=W*u;terms+=1<<len(C)
        exact=EXPECTED[w][6]
        assert abs(exact-value)<=safe[3]
        one=(w,tuple(safe[:4]),terms,value,abs(exact-value))
        print("named echo reference",one,flush=True)
        result.append(one)
    assert result==[(9,(2,1705,0,0),4846,F(3309,8192),0),
       (12,(3,26778,14,F(21,16384)),146184,F(68879,262144),F(29,262144))]

EXPECTED={
   6:(6,48,21,17,15,6,16,50,50,0,16,146176,F(0),F(25,512),F(25,512),F(0),
      {"phase":15,"branches":49,"guard":34}),
   9:(9,69,30,24,23,7,22,350,326,24,21,11229364,F(51,1024),F(3331,8192),F(3309,8192),F(11,4096),
      {"phase":140,"branches":354,"guard":214}),
  12:(12,80,34,28,27,7,25,1290,1177,113,25,197334592,F(6543,131072),F(32553,131072),F(16259,65536),F(35,131072),
      {"phase":218,"branches":1293,"zeros":3,"guard":1075}),
  15:(15,91,38,33,31,7,27,2860,2515,345,26,467062873,F(26213,524288),F(104135,524288),F(6509,32768),F(9,524288),
      {"phase":1566,"branches":2861,"guard":1295}),
}
BLOCKS={
   6:(F(25,512),F(0),(48,48,2,48,146176,0,16)),
   9:(F(6643,16384),F(11,256),(316,306,33,306,11229256,5,21)),
  12:(F(32559,131072),F(51,1024),(1231,1163,56,1163,197334352,12,25)),
  15:(F(52083,262144),F(409,8192),(2708,2483,147,2483,466275972,32,26)),
}

if __name__=="__main__":
    import sys
    assert all(a in ("--quick","--named") for a in sys.argv[1:])
    assert small_checks()==29
    assert check_factor()==80
    print("96 constrained signed and 80 component truth tests: PASS",flush=True)
    for n in ((6,9) if "--quick" in sys.argv else (6,9,12,15)):
        K,A=bench(n)
        assert K==EXPECTED[n]
        t0=monotonic()
        x,e,st=graph_finish(A,F(1,20),6)
        assert abs(K[14]-x)<=e<=F(1,20)
        assert (x,e,st)==BLOCKS[n]
        print("components",n,x,e,abs(K[14]-x),st,"solve",round(monotonic()-t0,5),flush=True)
    if "--named" in sys.argv:named_core()
    print("fixed physical error constrained signed benchmark: exact PASS")
