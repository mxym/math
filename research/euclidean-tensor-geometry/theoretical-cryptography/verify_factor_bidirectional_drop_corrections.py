#!/usr/bin/env python3
"""Bidirectional signed drop corrections in actual quantum norms."""
from collections import defaultdict
from fractions import Fraction
from random import Random
from verify_factor_aligned_cubic_inventory import solve
from verify_factor_cubic_conditional_interfaces import upper_sqrt
from verify_factor_echo_quadratic_aggregation import exact_circuit
from verify_factor_physical_prefix_groups import Future
from verify_factor_signed_multi_orbit import echelon, ev, fold, indices, pow2

if not __debug__:
    raise RuntimeError("Run without -O.")

def step(g,x):
    op,*ls=g
    m=sum(1<<i for i in ls)
    if op=='H':
        yield x&~m,1
        yield x|m,1-2*bool(x&m)
    else:
        yield x,1-2*(x&m==m)

def back(V,cap):
    tab={0:1}
    H=0
    err=Fraction(0)
    ans=[(tab,H,err)]
    for gate in reversed(V):
        nxt=defaultdict(int)
        for x,v in tab.items():
            for u,sv in step(gate,x):
                nxt[u]+=v*sv
        tab={u:v for u,v in nxt.items() if v}
        H+=gate[0]=='H'
        if len(tab)>cap:
            keep=set(sorted(tab,key=lambda u:(-abs(tab[u]),u))[:cap])
            err+=upper_sqrt(pow2(-H)*sum(v*v for u,v in tab.items() if u not in keep),48)
            tab={u:v for u,v in tab.items() if u in keep}
        ans.append((tab,H,err))
    return list(reversed(ans))

def aff(F,u):
    K=F.K
    eq=tuple((sum((ev(p,u^d)^ev(p,u))<<j for j,d in enumerate(K)),0)
             for p in F.coef.values())
    Vs=[fold(K,h) for h in solve(len(K),eq)[1]]
    assert F.lower_size(u)==1<<len(Vs)
    piv={v.bit_length()-1:v for v in echelon(Vs)}
    def test(x):
        q=x^u
        while q:
            a=q.bit_length()-1
            if a not in piv:
                return False
            q^=piv[a]
        return True
    return (1<<len(Vs)),test

def forward(n,V,cap,B,Futs=None):
    if Futs is None:
        Futs=[Future(n,V[i:]) for i in range(len(V)+1)]
    F=Futs[0]
    l,ss=F.label(0)
    rows={l:(ss,0)}
    H=0
    correction=Fraction(0)
    err=Fraction(0)
    bare=Fraction(0)
    touched=0
    exact=0
    for i,gate in enumerate(V):
        F0=Futs[i+1]
        H+=gate[0]=='H'
        new={}
        for k,(am,b) in rows.items():
            oldk,s=F.label(b)
            assert oldk==k
            for x,ph in step(gate,b):
                G=F0.label(x)
                if G is not None:
                    r,s2=G
                    u,p=new.get(r,(0,x))
                    new[r]=u+am*s*ph*s2,p
        rows={k:v for k,v in new.items() if v[0]}
        if len(rows)>cap:
            sizes={k:F0.lower_size(w) for k,(_,w) in rows.items()}
            selected=set(sorted(rows,key=lambda k:(-Fraction(rows[k][0]**2,sizes[k]),rows[k][1]))[:cap])
            D={k:(a,w) for k,(a,w) in rows.items() if k not in selected}
            rows={k:x for k,x in rows.items() if k in selected}
            N=upper_sqrt(pow2(-H)*sum(Fraction(a*a,sizes[k]) for k,(a,w) in D.items()),48)
            bare+=N
            nxt,Hb,e=B[i+1]
            if e>=1:
                err+=N
            else:
                assert (H+Hb)%2==0
                D={k:(a,aff(F0,w)) for k,(a,w) in D.items()}
                v=Fraction(0)
                for x,c in nxt.items():
                    t=F0.label(x)
                    if t is not None and t[0] in D:
                        k,s=t
                        a,(d,test)=D[k]
                        if test(x):
                            v+=Fraction(s*a*c,d)
                correction+=v*pow2(-(H+Hb)//2)
                err+=e*N
                exact+=not e
                touched+=1
        F=F0
    ans=rows.get(frozenset(),(0,0))[0]*pow2(-H//2)
    return ans,correction,err,bare,exact,touched

def randoms():
    rng=Random(345)
    trials=changed=0
    for _ in range(50):
        n=rng.randrange(2,6)
        U=[]
        for i in range(rng.randrange(4,14)):
            ar=rng.randrange(1,min(3,n)+1)
            if ar==1:
                U.append((rng.choice(('H','P')),rng.randrange(n)))
            else:
                U.append(('C' if ar==2 else 'T',*rng.sample(range(n),ar)))
        t=rng.randrange(n)
        truth=exact_circuit(n,U,t)
        V=U+[('P',t)]+list(reversed(U))
        caps=(1,2,1<<(n-1),1<<n)
        fs=[Future(n,V[i:]) for i in range(len(V)+1)]
        for b in caps:
            a,c,e,k,exact,touched=forward(n,V,1,back(V,b),fs)
            assert abs(truth-a-c)<=e and e<=k
            changed+=bool(c)
            trials+=1
    return trials,changed

def deep():
    M=[[(8,0,5),(1,4,7),(6,2,3)],[(7,8,2),(4,6,5),(1,3,0)],
       [(0,2,4),(3,7,5),(8,1,6)]]
    n=9
    t=6
    U=[('H',j) for j in range(n)]
    for i in range(6):
        U += [('T',*x) for x in M[i%3]]
        if i!=5:
            U += [('H',j) for j in range(n)]
    U += [('H',t)]
    V=U+[('P',t)]+list(reversed(U))
    truth=exact_circuit(n,U,t)
    fs=[Future(n,V[i:]) for i in range(len(V)+1)]
    for bcap in (128,256,384,480,504,512):
        B=back(V,bcap)
        for fcap in (64,256,384,480):
            a,c,e,k,d,t=forward(n,V,fcap,B,fs)
            assert abs(truth-a-c)<=e
            if fcap==480 and bcap==504:
                assert a+c>e and e<Fraction(7,40) and k>Fraction(4,5)
            if fcap==64 and bcap==504:
                assert a+c>Fraction(1,3) and e>Fraction(1,3)
            print("CAPS",fcap,bcap,"estimate",float(a+c),"physical error",float(e),
                  "original",float(k),"exact/contextual cuts",d,t)

def main():
    a,b=randoms()
    print("PASS",a,"certified overlaps,",b,"nonzero signed corrections")
    deep()
if __name__=="__main__":
    main()
