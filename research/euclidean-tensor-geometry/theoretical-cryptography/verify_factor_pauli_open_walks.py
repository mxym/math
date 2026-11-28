#!/usr/bin/env python3
"""Exact series and open-walk tests; see sibling closed-walk checker."""
from fractions import Fraction as Q
from itertools import combinations
from random import Random
import verify_factor_pauli_return_walks as closed

if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

Z,O,ROOTS=closed.Z,closed.ONE,closed.ROOTS
add,scale,mul=closed.add,closed.scale,closed.mul
indices,countmask=closed.indices,closed.countmask

def state_prefix(E,B,k):
    # Independent time propagation on |state, selected degree>.
    f={(0,0):O}
    for a,b,z,sgn,t in reversed(E):
        x=(1<<a)|(1<<b)
        d=(x&z).bit_count()+2*sgn+1
        g=f.copy()
        for (s,j),v in f.items():
            if j==k:continue
            key=s^x,j+1
            c=scale(ROOTS[(d+2*(z&s).bit_count())%4],t)
            g[key]=add(g.get(key,Z),mul(c,v))
        f=g
    return [f.get((B,j),Z) for j in range(k+1)]

def quotient(p,q):
    assert q[0]==O
    a=[]
    for j in range(len(p)):
        v=p[j]
        for i in range(j):v=add(v,scale(mul(a[i],q[j-i]),-1))
        a.append(v)
    return a

def exp_log_diff(nom,den):
    a,b=closed.log(nom),closed.log(den)
    w=[add(x,scale(y,-1)) for x,y in zip(a,b)]
    ans=[O]
    for j in range(1,len(w)):
        val=closed.vec_sum(scale(mul(w[i],ans[j-i]),i)
                           for i in range(1,j+1))
        ans.append(scale(val,Q(1,j)))
    assert ans==quotient(nom,den)
    return ans

def marked(E,B,k):
    # Exhaust all small supports independently of the complexity claim.
    for j in range(1,min(len(E),k)+1):
        for S in combinations(range(len(E)),j):
            odd=all_v=0
            for i in S:
                u=countmask(E[i]);odd^=u;all_v|=u
            if odd!=B:continue
            if all(any(countmask(E[i])&B for i in C)
                   for C in closed.components(E,S)):
                yield S,all_v

def monomial_by_basis(E,S,B):
    s=0;c=O
    for i in reversed(S):
        a,b,z,sgn,t=E[i]
        x=(1<<a)|(1<<b)
        phase=(x&z).bit_count()+2*sgn+1+2*(z&s).bit_count()
        c=scale(mul(c,ROOTS[phase%4]),t)
        s^=x
    assert s==B
    return c

def replay(E,Eref,B,k):
    base=closed.poly(Eref,k)
    d=state_prefix(E,B,k)
    target=quotient(d,base)
    out=[Z]*(k+1)
    for S,W in marked(E,B,k):
        w=monomial_by_basis(E,S,B)
        R=[e for e in Eref if not countmask(e)&W]
        q=exp_log_diff(closed.poly(R,k),base)
        for j in range(k+1-len(S)):
            out[j+len(S)]=add(out[j+len(S)],mul(w,q[j]))
    assert out==target
    return target

def path_bound(E,B,R,alpha):
    ok,T,_=closed.certificate(E,R,alpha)
    assert ok
    inv=closed.exact_inverse([[Q(i==j)-t for j,t in enumerate(row)] for i,row in enumerate(T)])
    A=[(a,b,R*abs(t)/(1-alpha)) for a,b,_,_,t in E for a,b in [(a,b),(b,a)]]
    M=indices(B.bit_length(),B)
    K={(u,v):sum(w*inv[i][j] for i,(a,b,w) in enumerate(A) if a==u
                   for j,(_,h,_) in enumerate(A) if h==v) for u,v in combinations(M,2)}
    C=max(sum(K[min(u,v),max(u,v)] for v in M if u!=v) for u in M)
    p=len(M)//2
    actual=Q(0)
    for S,W in marked(E,B,len(E)):
        w=Q(1)
        for i in S:w*=R*abs(E[i][4])
        w/=(1-alpha)**W.bit_count()
        actual+=w
    assert actual<=(C/(1-alpha))**p
    return K,C

def main():
    rng=Random(74677); n_cases=0;n4=0;n6=0
    R=Q(21,20);alpha=Q(1,10)
    for sample in range(51):
        n=4+sample%4
        edges=[e for e in combinations(range(n),2) if rng.randrange(3)==0][:8]
        if sample%5==0 and edges: edges.append(edges[-1])
        E=closed.ordered_gates(edges,rng)
        assert closed.commutes_disjoint(E)
        for p in range(1,n//2+1):
            verts=rng.sample(range(n),2*p);B=sum(1<<v for v in verts)
            replay(E,E,B,min(7,len(E)+1))
            path_bound(E,B,R,alpha)
            n_cases+=1;n4+=(p==2);n6+=(p==3)
        assert all(x==Z for x in state_prefix(E,1,min(6,len(E))))
    # Early Pauli on the triangle anticommutes with the disjoint bridge.
    # The marked pair on the bridge therefore flips the sign of the early
    # gate in the reference triangle. Mixed marked components are also tested.
    t=Q(1,6)
    E=[(0,1,1<<3,0,t),(1,2,0,0,t),(2,0,0,0,t),(3,4,0,0,t)]
    F=[(*E[0][:4],-t),*E[1:]]
    assert not closed.commutes_disjoint(E) and closed.phase_local(5,E)
    B=(1<<3)|(1<<4)
    p=replay(E,F,B,7)
    assert p[1]==scale(ROOTS[1],t) and all(c==Z for c in p[2:])
    wrong=quotient(state_prefix(E,B,7),closed.poly(E,7))
    assert wrong[4]!=Z and wrong!=p
    path_bound(E,B,R,alpha)
    B|=3
    replay(E,F,B,7);path_bound(E,B,R,alpha)
    # Bridge-only open graph gives an order-1 term; deleting it would
    # be legitimate only for the return computation.
    e=[(0,1,0,0,t)]
    K,_=path_bound(e,3,R,alpha)
    assert K[0,1]==R*t/(1-alpha)
    assert replay(e,e,3,4)==[Z,scale(ROOTS[1],t),Z,Z,Z]
    # A connected cycle beyond the small coefficient cutoff cannot
    # introduce a lower trace term: no even suffix of size < ring length.
    E=closed.ordered_gates([(u,(u+1)%10) for u in range(10)],rng)
    replay(E,E,(1<<0)|(1<<5),7)
    path_bound(E,(1<<0)|(1<<5),R,alpha)
    print("PASS",{"masks":n_cases,"four_terminals":n4,"six_terminals":n6,
                  "changed_reference":True,"mixed_marked":True,"bridges":True})

if __name__=="__main__":
    main()
