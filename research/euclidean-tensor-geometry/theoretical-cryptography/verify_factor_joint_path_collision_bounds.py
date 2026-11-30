"""Exact Fourier collision certificates for signed physical path remainders."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import combinations
from random import Random
from verify_factor_fixed_affine_guard_search import (
    affine, affine_forms, contraction_matrix, echelon, gauss, ix, mul, odd, out, rank, subst,
)
from verify_factor_physical_signed_cubic_telescope import (
    average, chart, reduce_symbolic, compile_steps, canonical, add_into, degree, xorf_int,
)

def sym(L):
    Q=set()
    for P in L:Q^=P
    return Q

def fromloc(mask,L):
    a=0
    for i in ix(mask):a|=1<<L[i]
    return a

def toloc(mask,L):
    a=0
    for i,j in enumerate(L):
        if mask>>j&1:a|=1<<i
    return a

def shift(P,u,n):
    return subst(P,[{1<<i}^({0} if u>>i&1 else set()) for i in range(n)])

def derivative(P,u,n):
    # Boolean Δ_u; no arithmetic coefficients or signs yet.
    return shift(P,u,n)^P

def derivative_space(targets,n):
    # A constraint (P,k) means degree(Δ_uP) ≤ k, with -1 meaning zero.
    B=[1<<i for i in range(n)]
    tp=[(z[0],z[1],z[2] if len(z)>2 else None) for z in targets]
    for j in range(max((degree(P)-1 for P,k,M in tp),default=-1),-1,-1):
        if not B:break
        E=[]
        for P,k,M in tp:
            if k>=j or degree(P)<=j:continue
            S=defaultdict(int)
            for i,b in enumerate(B):
                for q in derivative(P,b,n):
                    if q.bit_count()==j and (M is None or q&M):S[q]^=1<<i
            E.extend(q for q in S.values() if q)
        if E:
            _,K=affine(tuple((q,0) for q in E),len(B))
            B=[xorf_int(B[i] for i in ix(k)) for k in K]
    return B

def complement(B,n):
    K=list(echelon(B));Q=[]
    assert len(K)==len(B)
    for i in range(n):
        q=1<<i
        K1=echelon(K+[q])
        if len(K1)>len(K):K=list(K1);Q.append(q)
    assert len(Q)==n-len(B)
    return Q


def label_data(P,p,d,T):
    # T is a coordinate set after any supplied joint public reparametrization.
    Y=[i for i in range(p) if i not in T]
    other=T+list(range(p,p+d))
    tab=defaultdict(set)
    for a in P:tab[toloc(a,other)].add(toloc(a,Y))
    targets=[(f,-1 if k>>len(T) else 0) for k,f in tab.items() if k]
    U=derivative_space(targets,len(Y))
    labels=[]
    for b in U:
        L={k for k,f in tab.items() if k and not k>>len(T) and (out(f,b)^out(f,0))}
        labels.append(L)
    return U,Y,labels

def label_rank(labels,k):
    if not labels:return 0
    terms=defaultdict(int)
    for i,L in enumerate(labels):
        for q in L:terms[q]^=1<<i
    A=[terms[1<<j] for j in range(k)]
    B=[v for q,v in terms.items() if q.bit_count()>=2]
    return rank(A+B)-rank(B)


def cert(P,p,d,T):
    U,Y,L=label_data(P,p,d,T)
    return label_rank(L,len(T)),len(U)

def normal_rewrite(P,p,d,U,Y,T):
    B=[1<<i for i in T]+[fromloc(b,Y) for b in U+complement(U,len(Y))]+[
        1<<(p+i) for i in range(d)]
    Q=subst(P,affine_forms(0,B,0,p+d))
    return Q,len(T),len(U)

def tests():
    rng=Random(407)
    checked=0
    sharp=0
    for j in range(196):
        k=1+j%3;s=1+(j//3)%4;d=(j//12)%3;p=k+s
        n=p+d;t=(1<<k)-1;y=((1<<s)-1)<<k
        P={a for a in range(1<<n)
           if a.bit_count()<=4 and (a>>p).bit_count()<=2 and rng.randrange(19)==0}
        if j%3==0:
            P={a for a in P if not a&y or a&~y==0}
            P^={fromloc(r,list(range(k)))|(1<<(k+i)) for r in range(1,1<<k)
                for i in range(s) if rng.randrange(5)==0}
        U,Y,L=label_data(P,p,d,list(range(k)))
        actual=set()
        for a in range(1<<s):
            shift_u=fromloc(a,Y)
            good=True
            for b in range(1<<s):
                seen={}
                for c in range(1<<k):
                    for x in range(1<<d):
                        z=c|fromloc(b,Y)|(x<<p)
                        val=out(P,z)^out(P,z^shift_u)
                        # Remove derivative of pure public phase (t=0,x=0).
                        h=fromloc(b,Y)
                        val^=out(P,h)^out(P,h^shift_u)
                        if c in seen and seen[c]!=val:
                            good=False;break
                        seen[c]=val
                    if not good:break
                if not good:break
                if b==0: expected=seen
                if expected!=seen:
                    good=False;break
            if good:actual.add(a)
        binary={xorf_int(U[i] for i in ix(m)) for m in range(1<<len(U))}
        assert actual==binary
        R=label_rank(L,k)
        ctr=Counter(sum(out(A,a)<<i for i,A in enumerate(L)) for a in range(1<<k))
        assert max(ctr.values())<=1<<(k-R)
        Q,t0,y0=normal_rewrite(P,p,d,U,Y,list(range(k)))
        span=1<<y0
        M=span-1
        for a in Q:
            if not (a>>t0&M):continue
            if a>>p:assert False
            if a&((1<<t0)-1):
                assert a.bit_count()==(a&((1<<t0)-1)).bit_count()+1
        assert average(P,p+d)**2<=F(2)**(-R)
        sharp+=bool(R)
        checked+=1
    return checked,sharp

def projected_section(D,n):
    piv={};K=[]
    mask=(1<<n)-1
    for a in D:
        b=a
        while b&mask and (b&mask).bit_length() in piv:
            b^=piv[(b&mask).bit_length()]
        if b&mask:piv[(b&mask).bit_length()]=b
        else:K.append(b)
    return list(piv.values()),K

def dual_labels(tab,B):
    return [{k for k,f in tab.items() if out(f,b)^out(f,0)} for b in B]

def joint_data(P,p,d,T):
    Y=[i for i in range(p) if i not in T]
    body=Y+list(range(p,p+d));v=len(Y)
    tab=defaultdict(set)
    for a in P:
        t,q=toloc(a,T),toloc(a,body)
        if t==0 and not q>>v:continue   # remove pure y phase H(y)
        tab[t].add(q)
    D=derivative_space([(f,0) for k,f in tab.items()],len(body))
    B,K=projected_section(D,v)
    assert len(B)+len(K)==len(D)
    assert rank([b&((1<<v)-1) for b in B])==len(B)
    assert not any(b&((1<<v)-1) for b in K)
    return Y,B,K,dual_labels(tab,B),dual_labels(tab,K)

def joint_rewrite(P,p,d,Y,B,T):
    ymask=(1<<len(Y))-1
    body=Y+list(range(p,p+d))
    W=([1<<i for i in T]+[fromloc(b,body) for b in B]
       +[fromloc(b,Y) for b in complement([b&ymask for b in B],len(Y))]
       +[1<<(p+i) for i in range(d)])
    return subst(P,affine_forms(0,W,0,p+d))

def joint_tests():
    rng=Random(410)
    good=0
    for j in range(144):
        k=1+j%3;s=1+(j//3)%3;d=(j//9)%4;p=k+s;n=p+d
        tmask=(1<<k)-1;ymask=(1<<s)-1
        P={a for a in range(1<<n)
           if a.bit_count()<=4 and (a>>p).bit_count()<=2 and rng.randrange(21)==0}
        if j%3==0:
            P={a for a in P if not a&tmask or a&~tmask==0}
            P^={r|(1<<(k+i)) for r in range(1,1<<k)
                 for i in range(s+d) if rng.randrange(5)==0}
        Y,B,K,L,V=joint_data(P,p,d,list(range(k)))
        H={a for a in P if not a&tmask and not a>>p}
        Q=P^H
        found=[]
        for a in range(1<<(s+d)):
            if all(len({out(Q,t|(x<<k))^out(Q,t|((x^a)<<k)) for x in range(1<<(s+d))})==1
                   for t in range(1<<k)):
                found.append(a)
        U=B+K
        assert set(found)=={xorf_int(U[i] for i in ix(q)) for q in range(1<<len(U))}
        R=label_rank(L+V,k);r=label_rank(V,k)
        l2=F(0)
        cot=[fromloc(x,Y)>>k for x in complement([a&ymask for a in B],len(Y))]
        for j0 in range(1<<len(cot)):
            z0=xorf_int(cot[i] for i in ix(j0))
            values=[F(sum(1-2*out(Q,t|(z0<<k)|(x<<p)) for x in range(1<<d)),1<<d)
                    for t in range(1<<k)]
            assert all(w==0 or not any(out(a,t) for a in V) for t,w in enumerate(values))
            C=defaultdict(F)
            for t,v in enumerate(values):
                h=sum(out(a,t)<<i for i,a in enumerate(L))
                C[h]+=v/(1<<k)
            l2+=sum(w*w for w in C.values())/len(range(1<<len(cot)))
            assert sum(w*w for w in C.values()) <= F(2)**(-R)*sum(v*v for v in values)/(1<<k)
        assert average(P,p+d)**2<=l2<=F(2)**(-R-r)
        good+=bool(R)
    return good

def moving_data(P,p,d,T):
    Y=[i for i in range(p) if i not in T]
    body=Y+list(range(p,p+d));v=len(Y)
    tab=defaultdict(set)
    for a in P:tab[toloc(a,T)].add(toloc(a,body))
    F0=tab.pop(0,set())
    bad=((1<<d)-1)<<v
    D=derivative_space([(f,0) for f in tab.values()]+[(F0,-1,bad)],len(body))
    B,K=projected_section(D,v)
    assert not any(b&((1<<v)-1) for b in K)
    return Y,B,K,dual_labels(tab,B),dual_labels(tab,K)

def moving_tests():
    rng=Random(53931);scores=0
    for j in range(168):
        k=1+j%3;s=1+(j//3)%3;d=(j//9)%4;p=k+s;n=p+d
        tmask=(1<<k)-1;ymask=(1<<s)-1
        P={a for a in range(1<<n)
           if a.bit_count()<=4 and (a>>p).bit_count()<=2 and rng.randrange(22)==0}
        if j%3==0:
            P={a for a in P if not a&tmask or a&~tmask==0}
            P^={r|(1<<(k+i)) for r in range(1,1<<k)
                 for i in range(s+d) if rng.randrange(5)==0}
        Y,B,K,L,V=moving_data(P,p,d,list(range(k)))
        found=[]
        for a in range(1<<(s+d)):
            dc=[out(P,z<<k)^out(P,(z^a)<<k) for z in range(1<<(s+d))]
            if any(dc[z]!=dc[z&ymask] for z in range(1<<(s+d))):continue
            if all(len({out(P,t|(x<<k))^out(P,t|((x^a)<<k))^dc[x]
                        for x in range(1<<(s+d))})==1 for t in range(1<<k)):
                found.append(a)
        U=B+K
        assert set(found)=={xorf_int(U[i] for i in ix(q)) for q in range(1<<len(U))}
        R=label_rank(L+V,k);r=label_rank(V,k)
        w2=F(0);l2=F(0)
        cot=[fromloc(x,Y)>>k for x in complement([a&ymask for a in B],len(Y))]
        for j0 in range(1<<len(cot)):
            z0=xorf_int(cot[i] for i in ix(j0))
            vals=[F(sum(1-2*out(P,t|(z0<<k)|(x<<p)) for x in range(1<<d)),1<<d)
                    for t in range(1<<k)]
            rhs=[out(P,z0<<k)^out(P,(z0^b)<<k) for b in K]
            assert all(w==0 or [out(a,t) for a in V]==rhs for t,w in enumerate(vals))
            C=defaultdict(F)
            for t,v in enumerate(vals):
                C[sum(out(a,t)<<i for i,a in enumerate(L))]+=v/(1<<k)
            mass=sum(w*w for w in C.values())
            avg=sum(v*v for v in vals)/(1<<k)
            assert mass <= F(2)**(-R)*avg
            l2+=mass/(1<<len(cot))
            w2+=avg/(1<<len(cot))
        assert average(P,p+d)**2<=l2<=F(2)**(-R)*w2<=F(2)**(-R-r)
        _,_,_,OldL,OldV=joint_data(P,p,d,list(range(k)))
        assert R>=label_rank(OldL+OldV,k) and r>=label_rank(OldV,k)
        scores+=bool(R)
    return scores

def sharp_fixture(k,gamma,verify,drift=False):
    # Public selector (u,v,s), observed block y=(y_u,y_v,y_q).
    nt=2*k+gamma;ny=2*k+1;p=nt+ny+gamma*drift;m=2*ny;d=2*m+gamma;n=p+d
    T=list(range(nt));U=list(range(k));V=list(range(k,2*k));E=list(range(2*k,nt))
    Y=list(range(nt,nt+ny));Y1=Y[:k];Y2=Y[k:2*k]
    G=list(range(nt+ny,p))
    XX=list(range(p,p+m));VV=list(range(p+m,p+2*m))
    X=[[1<<i] for i in XX]
    for j,z in enumerate(Y):X[j].append(1<<z)
    Q=set()
    for j,b in enumerate(VV):
        for a in X[j]:Q.symmetric_difference_update({a|(1<<b)})
    for j in range(ny):
        for a in X[j]:
            Q.symmetric_difference_update({a|(1<<VV[ny+j])|(1<<(j%(2*k)))})
    Q^={1<<XX[ny],1<<VV[0],1}   # a,b and the compensating t_0
    Q^={(1<<u)|(1<<v) for u,v in zip(U,V)}
    Q^={(1<<t)|(1<<y) for t,y in zip(U+V,Y1+Y2)}
    Q^={(1<<a)|(1<<b) for a,b in zip(Y1,Y2)}
    if k>=2:
        Q^={(1<<Y[-1])|(1<<V[0])|(1<<V[1]),
            (1<<Y[-1])|(1<<Y1[0])|(1<<Y1[1])}
    Q^={(1<<e)|(1<<(p+2*m+j)) for j,e in enumerate(E)}
    if drift:Q^={(1<<y)|(1<<(p+2*m+j)) for j,y in enumerate(G)}
    assert cert(Q,p,d,T)==(0,0)
    if drift:
        _,B0,K0,L0,D0=joint_data(Q,p,d,T)
        assert len(B0)==ny and not K0 and label_rank(L0,nt)==2*k
    y,B,K,L,D=moving_data(Q,p,d,T)
    assert len(B)==ny and len(K)==gamma
    assert label_rank(L+D,nt)==2*k+gamma
    assert label_rank(D,nt)==gamma
    C=joint_rewrite(Q,p,d,y,B,T)
    assert all((a>>p).bit_count()<=2 for a in C)
    aug=F(2)**m
    result=F(2)**(-k-gamma)
    if verify:
        tot=F(0);nonnull=0
        for t in range(1<<p):
            cut=set()
            for a in Q:
                if (a&((1<<p)-1))&~t==0:cut.symmetric_difference_update({a>>p})
            v=gauss(cut)
            on=all(((t>>e)&1)==(((t>>G[j])&1) if drift else 0)
                   for j,e in enumerate(E))
            assert abs(v)==(F(1,1<<m) if on else 0)
            nonnull+=bool(v)
            tot+=v
        assert nonnull==1<<(p-gamma)
        assert aug*tot/(1<<p)==result
    return (k,gamma,drift,m,2*k+gamma,gamma,result)

def echo_residuals(quick,levels):
    R=defaultdict(dict)
    for w,b,p,d,g,P in chart():
        if quick and w==12:break
        Z,r,_,_=reduce_symbolic(P,p,d)
        if Z is not None:
            Q,Y,X=Z
            K,W=canonical(Q,Y,X,F(2)**(g-r))
            add_into(R[w],K,W)
    for w,T in sorted(R.items()):
        _,H,c,S=compile_steps(T,3,levels)
        yield w,H

def gauss_moments(P,p):
    w1=w2=F(0);M=(1<<p)-1
    for a in range(1<<p):
        R=set()
        for q in P:
            if not ((q&M)&~a):R.symmetric_difference_update({q>>p})
        g=abs(gauss(R))
        w1+=g;w2+=g*g
    return w1/(1<<p),w2/(1<<p)

def rsqrt(q,nbits=36):
    from math import isqrt
    a,b=q.numerator,q.denominator
    z=isqrt((a<<(2*nbits))//b)
    if z*z*b<a<<(2*nbits):z+=1
    return F(z,1<<nbits)

def report_moving(H):
    W=defaultdict(F);C=Counter();net=F(0);before=F(0)
    best_moment=plain_moment=F(0)
    for (p,d,P),v in H.items():
        assert p<=8
        best=bestR=before_here=0
        for k in range(p+1):
            for T in combinations(range(p),k):
                Y,B,K,L,V=moving_data(P,p,d,list(T))
                r=label_rank(V,k)
                R=label_rank(L+V,k)
                best=max(best,R+r)
                bestR=max(bestR,R)
                before_here=max(before_here,r)
        C[best]+=1;W[best]+=abs(v)
        assert F(363,512)**2>=F(1,2)
        net+=abs(v)*F(2)**(-(best//2))*(F(363,512) if best&1 else 1)
        before+=abs(v)*F(2)**(-before_here)
        z,w=gauss_moments(P,p)
        x=rsqrt(w*F(2)**(-bestR))
        best_moment+=abs(v)*min(z,x)
        plain_moment+=abs(v)*z
    return dict(C),dict(W),sum(W.values()),before,net,plain_moment,best_moment

ACTUAL={
  9:({}, {},0,F(0),F(0),F(0),F(0)),
  12:({0:1278,1:702,2:146,3:13},
      {0:F(20405,65536),1:F(2257,8192),2:F(761,8192),3:F(25,2048)},
      F(45349,65536),F(45349,65536),F(2338177,4194304),
      F(153051,524288),F(291625559889179,1125899906842624)),
}

if __name__=="__main__":
    import sys
    assert all(a=="--quick" for a in sys.argv[1:])
    assert tests()==(196,36)
    assert joint_tests()==31
    assert moving_tests()==44
    print("196 exposed-only, 144 joint and 168 moving-context exact cases: PASS",flush=True)
    print("physical sharpness checks:",[sharp_fixture(k,j,v,b) for k,j,v,b in
        [(1,0,True,False),(2,1,True,True),(2,2,True,True),(4,3,False,True),
         (8,7,False,True),(16,10,False,True)]],flush=True)
    for w,H in echo_residuals("--quick" in sys.argv,2):
        got=report_moving(H)
        assert got==ACTUAL[w],(w,got)
        print("physical residue",w,got,flush=True)
    print("joint path collision certificate: exact PASS")
