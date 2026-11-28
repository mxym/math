#!/usr/bin/env python3
"""Exact coherent-state, physical-gadget, and layout tests for the triple boundary."""
from collections import Counter
from fractions import Fraction as F
from math import isqrt
from random import Random

from verify_factor_pauli_degree_four import bits, h, cz, diag, rot, evolve, invert, I

if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

def cp(S,T):
    S,T=set(S),set(T)
    if not S or not T: return []
    return [diag([],1),diag(sorted(S),-1),diag(sorted(T),-1),diag(sorted(S^T),1)]

def clean(C,k,omit_phase=False):
    x=[set() for _ in range(k)]
    z=[set() for _ in range(k)]
    live=list(range(k))
    retired=[]
    L=[]
    n=k
    for g,*p in C:
        if g=="h":
            q=p[0]; a=live[q]; b=n; n+=1
            L.extend([h(b),cz(a,b),h(a)])
            if not omit_phase: L.extend(cp(x[q],z[q]))
            x[q],z[q]=z[q]^{a},x[q]
            live[q]=b
            retired.append(a)
        elif g=="d":
            S,t=p
            sign=set()
            for u in S: sign ^= x[u]
            L.append(diag(sorted({live[u] for u in S}^sign),t))
        else:
            raise ValueError(g)
    for q,a in enumerate(live):
        if x[q]:
            T=sorted(x[q]); D=T+[a]
            L.extend([diag([], -1),diag(T,1),diag(D,-1),rot([a],[a],-1),
                      diag(D,1),rot([a],[],1)])
        L.extend(cp(z[q],[a]))
    L.extend(h(a) for a in retired)
    c=Counter(r[0] if g=="h" else r[0].bit_length()-1
              for g,*r in L if g in ("h","r"))
    assert max(c.values(),default=0)<=3
    return n,live,L

class PairCompiler:
    def __init__(self,n):
        self.n=n
        self.P=[]
        self.gates=[]

    def fresh(self):
        a=self.n; self.n+=1; return a

    def px(self,a,y,t,ctl=None):
        Z=([2*a] if y else [])+([] if ctl is None else [2*ctl])
        self.gates.append(rot([2*a,2*a+1],Z,t))

    def ds(self,S,t):
        if len(S)<=1:
            w=self.fresh()
            X=[2*w,2*w+1]
            self.gates.extend([rot(X,[], -1),rot(X,[2*w]+[2*q for q in S],-t),
                               rot(X,[],1)])
        else:
            assert len(S)==2
            a,b=S; w=self.fresh()
            self.px(w,False,-1,a)
            self.px(w,True,-t,b)
            self.px(w,False,1,a)

    def cliff(self,S,t):
        assert t in (1,-1)
        if len(S)<=2:
            self.ds(S,t)
            return
        self.ds([],t)
        for a in S:
            self.ds([], -t)
            self.ds([a], t)
        for j,a in enumerate(S):
            for b in S[:j]:
                # CZ^dagger=CZ; reversing angles retains the exact inverse scalar.
                self.ds([],t)
                self.ds([a],-t)
                self.ds([b],-t)
                self.ds([a,b],t)

    def d(self,S,t):
        if len(S)<=2:
            self.ds(S,t)
        elif t in (1,-1):
            self.cliff(S,t)
        else:
            assert t in (F(1,2),F(-1,2))
            a,c,*T=S; w=self.fresh()
            self.px(w,False,-1,a)
            self.cliff(T+[w],-1)
            self.px(w,False,t,c)
            self.cliff(T+[w],1)
            self.px(w,False,1,a)

    def lower(self,L):
        for g,*p in L:
            if g=="h":
                a=p[0]
                self.px(a,True,1)
                self.ds([a],1)
                self.ds([a],1)
                self.ds([], -1)
                self.ds([], -1)
            elif g=="cz":
                for _,S,t in cp([p[0]],[p[1]]):
                    self.ds(S,t)
            elif g=="d":
                S,t=p
                self.d(S,t)
            else:
                X,Z,t,sgn=p
                assert X.bit_count()==1 and (Z==X or not Z) and sgn==1
                self.px(X.bit_length()-1,bool(Z),t)

    def audit(self):
        D=Counter()
        for kind,X,Z,t,sgn in self.gates:
            assert kind=="r" and X.bit_count()==2 and (X|Z).bit_count()<=3
            a=(X&-X).bit_length()-1
            assert a%2==0 and X==3<<a
            assert t in (1,-1,F(1,2),F(-1,2)) and sgn==1
            D[a//2]+=1
        assert max(D.values(),default=0)<=3
        return sum(D.values()),len(D),max(D.values(),default=0)

def encoded(x,n):
    return sum(3<<(2*j) for j in range(n) if x>>j&1)

def compare(P,D,S,E):
    if P.keys()!=S.keys(): return False
    q=F(D,E)
    root=F(isqrt(q.numerator),isqrt(q.denominator))
    return root*root==q and all(P[j]==tuple(root*v for v in S[j]) for j in P)

def lifted_outputs(S,live,physical=False):
    out={}
    for a,amp in S.items():
        z=bits(q for j,q in enumerate(live) if a>>j&1)
        out[encoded(z,max(live,default=0)+1) if physical else z]=amp
    return out

def diagonal_checks():
    cnt=0
    for n in (0,1,2,3,4,7,12):
        for t in (F(1),F(-1),F(1,2),F(-1,2)):
            P=PairCompiler(n)
            P.lower([diag(range(n),t)])
            P.audit()
            basis=range(1<<n) if n<=3 else [0,1,3,5,(1<<n)-1]
            for j in basis:
                a,b=evolve(P.gates,{encoded(j,n):I})
                c,d=evolve([diag(range(n),t)],{j:I})
                assert compare(a,b,{encoded(k,n):v for k,v in c.items()},d)
                cnt+=1
    return cnt

def main():
    dcnt=diagonal_checks()
    rng=Random(572291)
    physical=0
    full_gate_count=0
    bad_phase_seen=False
    lcases=0
    maximum=0
    for j in range(46):
        k=1+j%2
        C=[h(0)]
        for s in range(3+j%5):
            a=rng.randrange(k)
            b=(a+1)%k
            t=rng.choice((F(1),F(-1),F(1,2),F(-1,2)))
            C.append(rng.choice([h(a),diag([a],t),
                                 diag([a,b] if a!=b else [a],1 if t>0 else -1)]))
        C.extend([h(0),h(0)])
        o=rng.randrange(k)
        source=C+[diag([o],1),diag([o],1)]+invert(C) if j%2 else C
        n,live,L=clean(source,k)
        P=PairCompiler(n);P.lower(L)
        a,_,m=P.audit()
        full_gate_count+=a
        maximum=max(maximum,m)
        Hcount=sum(g=="h" for g,*_ in source)
        # Full exact state vectors need only small fixtures; all 46 layouts are checked.
        if Hcount>10: continue
        jset=range(1<<k) if j<20 else [0]
        for q in jset:
            S,D=evolve(source,{q:I})
            T,E=evolve(L,{q:I})
            assert compare(T,E,lifted_outputs(S,live),D)
            lcases+=1
            if j<8 and Hcount<=6:
                V,H=evolve(P.gates,{encoded(q,k):I})
                assert compare(V,H,lifted_outputs(S,live,True),D)
                physical+=1
        if j in (0,2,4):
            _,lv,wrong=clean(source,k,True)
            V,H=evolve(wrong,{0:I})
            S,D=evolve(source)
            bad_phase_seen |= not compare(V,H,lifted_outputs(S,lv),D)
    target=[h(0)]*3
    _,lv,wrong=clean(target,1,True)
    V,H=evolve(wrong); T,D=evolve(target)
    bad_phase_seen |= not compare(V,H,lifted_outputs(T,lv),D)
    assert maximum==3 and bad_phase_seen and physical
    print("PASS",{"diagonal_basis_cases":dcnt,
                  "compiler_graphs":46,"coherent_basis_cases":lcases,
                  "full_physical_basis_cases":physical,
                  "checked_physical_gates":full_gate_count,"max_multiplicity":maximum,
                  "omitted_phase_detected":bad_phase_seen})

if __name__=="__main__":
    main()
