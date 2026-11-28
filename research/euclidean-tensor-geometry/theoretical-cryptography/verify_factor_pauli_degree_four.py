#!/usr/bin/env python3
"""Exact frame, mediation and graph checks for the degree-four reduction."""
from collections import Counter, defaultdict, deque
from fractions import Fraction as F
from math import isqrt
from random import Random

if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

I=(1,0)
ROOTS=[I,(0,1),(-1,0),(0,-1)]

def bits(items):
    return sum(1<<i for i in items)

def h(a): return ("h",a)
def cz(a,b): return ("cz",a,b)
def diag(S,t): return ("d",tuple(S),F(t))

def rot(X,Z,t=1,sign=1):
    return ("r",bits(X),bits(Z),F(t),sign)

def add(T,j,a,b):
    c,d=T.get(j,(0,0))
    T[j]=(a+c,b+d)

def evolve(seq,S=None):
    S={0:I} if S is None else S.copy()
    D=1
    for g,*p in seq:
        if g=="h":
            q=1<<p[0]
            T={}
            for i,(u,v) in S.items():
                r=i & ~q
                add(T,r,u,v)
                s=-1 if i&q else 1
                add(T,r|q,s*u,s*v)
            D*=2
        elif g=="cz":
            q=bits(p)
            T={i:(-a,-b) if i&q==q else (a,b) for i,(a,b) in S.items()}
        else:
            if g=="d":
                Z,t=p
                X,Z,sgn=0,bits(Z),1
            else:
                X,Z,t,sgn=p
            n,d=t.numerator,t.denominator
            off=1+(X&Z).bit_count()+2*(sgn<0)
            T={i:(d*u,d*v) for i,(u,v) in S.items()}
            for i,(u,v) in S.items():
                a,b=ROOTS[(off+2*(i&Z).bit_count())%4]
                add(T,i^X,n*(u*a-v*b),n*(u*b+v*a))
            D*=d*d+n*n
        S={i:v for i,v in T.items() if v!=(0,0)}
    return S,D

def invert(L):
    out=[]
    for g,*p in reversed(L):
        if g in ("h","cz"): out.append((g,*p))
        elif g=="d": out.append((g,p[0],-p[1]))
        else: out.append((g,p[0],p[1],-p[2],p[3]))
    return out

def framed(C,k,o,bounded=False):
    if bounded:
        C=[g for x in C for g in ([x]+[h(a) for a in x[1] for _ in range(2)]
                                    if x[0]=="d" else [x])]
    live=list(range(k))
    x=[set() for _ in range(k)]; z=[set() for _ in range(k)]
    n=k
    F0=[]
    def new():
        nonlocal n
        n+=1
        return n-1
    for g,*a in C:
        if g=="h":
            i=a[0]; A=live[i]; B=new()
            F0.extend([h(B),cz(A,B),h(A),("ret",A)])
            x[i],z[i]=z[i]^{A},x[i]
            live[i]=B
        else:
            slots,t=a
            f=set()
            for i in slots: f^=x[i]
            j=[live[i] for i in slots]
            if f:
                w=new()
                F0.append(("P",w,tuple(sorted(f))))
                j.append(w)
            F0.append(diag(j,t))
    S=[live[o]]
    if x[o]:
        w=new()
        F0.append(("P",w,tuple(sorted(x[o]))))
        S.append(w)
    L=[]
    uses=Counter(a for g,*p in F0 if g=="P" for a in p[1])
    leaves=defaultdict(deque)
    def par(w,inputs):
        L.extend([h(w),*(cz(a,w) for a in inputs),h(w)])
    def fan(q,v):
        if v<=1:
            if v: leaves[q0].append(q)
            return
        c,d=new(),new()
        par(c,[q]); par(d,[q]); fan(c,v//2); fan(d,v-v//2)
    for g,*p in F0:
        if g=="ret":
            if bounded:
                q0=p[0]
                fan(q0,uses[q0])
        elif g=="P":
            w,records=p
            if not bounded:
                par(w,records)
            else:
                A=deque(leaves[r].popleft() for r in records)
                while len(A)>2:
                    v=new(); par(v,[A.popleft(),A.popleft()]); A.append(v)
                par(w,A)
        else:
            L.append((g,*p))
    B=Counter(p[0] for g,*p in L if g=="h")
    assert max(B.values(),default=0)<=2
    assert all(not t for t in leaves.values())
    return n,L,tuple(S)

def quad_paths(tags):
    return tags,[tags[i] for i in (1,3,0,2,4)[:len(tags)]]

def prep(path):
    return [rot([a,b],[b],1,-1) for a,b in zip(path,path[1:])]

def logical_rotations(F0):
    L=[]
    for g,*p in F0:
        if g=="h":
            a=p[0]
            L.extend([("y",a,F(1)),diag([a],1),diag([a],1)])
        elif g=="cz":
            a,b=p
            L.extend([diag([a],-1),diag([b],-1),diag([a,b],1)])
        elif g=="d": L.append((g,*p))
    return L

class Lift:
    def __init__(self,n):
        self.n=n
        self.tags={}
        self.uses=Counter()
        self.body=[]

    def fresh(self,k=1):
        a=list(range(self.n,self.n+k))
        self.n+=k
        return a

    def pulse(self,a,kind,t,control=None):
        if a not in self.tags: self.tags[a]=self.fresh(4)
        used=self.uses[a]
        assert used<4
        r=self.tags[a][used]
        self.uses[a]+=1
        Z=([a] if kind=="y" else [])+([] if control is None else [control])
        self.body.append(rot([a,r],Z,t))

    def d(self,S,t):
        if len(S)==1:
            a,=S
            A,B=quad_paths(self.fresh(5))
            self.body.extend(prep(A))
            self.body.append(rot([A[0],A[4]],[a],t))
            self.body.extend(invert(prep(B)))
        elif len(S)==2:
            a,b=S
            w,=self.fresh()
            self.pulse(w,"x",-1,a)
            self.pulse(w,"y",-t,b)
            self.pulse(w,"x",1,a)
        else:
            assert len(S)==3
            a,b,c=S
            w,=self.fresh()
            self.pulse(w,"x",-1,a)
            self.d([b,w],-1)
            self.pulse(w,"x",t,c)
            self.d([b,w],1)
            self.pulse(w,"x",1,a)

    def finish(self):
        T0=[];T1=[]
        for tags in self.tags.values():
            A,B=quad_paths(tags)
            T0.extend(prep(A))
            T1.extend(invert(prep(B)))
        return T0+self.body+T1

def graph(gates,n):
    E=set();D=Counter();full=Counter();adj=[set() for _ in range(n)]
    for g,X,Z,t,s in gates:
        assert g=="r" and t in [1,-1,F(1,2),F(-1,2)] and s in [1,-1]
        assert X.bit_count()==2 and (X|Z).bit_count()<=3 and X not in E
        E.add(X)
        a,b=(X&-X).bit_length()-1,X.bit_length()-1
        D[a]+=1;D[b]+=1
        adj[a].add(b);adj[b].add(a)
        q=X|Z
        while q:
            v=q&-q
            full[v.bit_length()-1]+=1
            q^=v
    seen=set()
    mx=0
    for a in range(n):
        if a in seen: continue
        T=[a];seen.add(a)
        for b in T:
            for c in adj[b]:
                if c not in seen:
                    seen.add(c);T.append(c)
        mx=max(mx,len(T))
    d=max(D.values(),default=0)
    assert mx<=5 and d<=4
    return mx,d,max(full.values(),default=0)

def exact_gadgets():
    count=0
    for k in (1,2,3):
        for t in (F(1),F(-1),F(1,2),F(-1,2)):
            P=Lift(k)
            P.d(list(range(k)),t)
            U=P.finish()
            graph(U,P.n)
            n,d=t.numerator,t.denominator
            for j in range(1<<k):
                v,D=evolve(U,{j:I})
                assert len(v)==1 and j in v
                r,s=v[j]
                assert F(r*r,D)==F(d*d,d*d+n*n) and r>0
                assert d*s==(-1)**j.bit_count()*n*r
                count+=1
    # Four distinct tag edges on one data bit, with exact decoded phase.
    P=Lift(1)
    for _ in range(4): P.pulse(0,"y",1)
    U=P.finish()
    assert graph(U,P.n)[:2]==(5,4)
    S,D=evolve(U)
    assert isqrt(D)**2==D and S=={0:(-isqrt(D),0)}
    return count

def im_value(U,o):
    T,D=evolve(U)
    assert sum(a*a+b*b for a,b in T.values())==D
    p=F(sum(a*a+b*b for j,(a,b) in T.items() if j>>o&1),D)
    return 1-2*p

def expectation_diag(L,S):
    T,D=evolve(L)
    assert sum(a*a+b*b for a,b in T.values())==D
    return F(sum((-1)**((j&bits(S)).bit_count())*(a*a+b*b)
                 for j,(a,b) in T.items()),D)

def return_value(L,S):
    T,D=evolve(L)
    v,d=evolve([diag(S,1),diag(S,1)]+invert(L),T)
    assert d==4*D
    a,b=v.get(0,(0,0))
    assert a==0
    return F(b,2*D)

def layout_and_compile(n,L,S,bounded):
    W=logical_rotations(L)
    cnt=Counter(a for g,a,t in W if g=="y")
    assert max(cnt.values(),default=0)<=2
    W=W+[diag(S,1),diag(S,1)]+[(g,a,-t) for g,a,t in reversed(W)]
    P=Lift(n)
    for g,a,t in W:
        if g=="y": P.pulse(a,g,t)
        else: P.d(a,t)
    U=P.finish()
    a,b,c=graph(U,P.n)
    if bounded: assert c<=120
    return max(cnt.values(),default=0),len(U),c

def main():
    gadget=exact_gadgets()
    rng=Random(20261128)
    counts=[0,0]
    bound=0
    correction=0
    for i in range(54):
        k=2+i%2; o=rng.randrange(k)
        N=3+i%6
        C=[h(0),h(1)]
        for j in range(N):
            a,b=rng.sample(range(k),2)
            t=rng.choice([F(-1),F(-1,2),F(1,2),F(1)])
            C.append(rng.choice([h(a),diag([a],t),diag([a,b],1 if t>0 else -1)]))
        C.extend([h(0),diag([0,1],1),h(1)])
        v=im_value(C,o)
        for mode in (False,True):
            n,L,S=framed(C,k,o,mode)
            # Do not exponentially simulate the thousands of optional redundant record copies.
            if not mode:
                assert expectation_diag(L,S)==v
            if not mode and i<24:
                assert return_value(L,S)==v
            correction+=len(S)==2
            _,z,m0=layout_and_compile(n,L,S,mode)
            counts[mode]+=z
            if mode: bound=max(bound,m0)
    assert correction>0
    for j,C in enumerate(([h(0),diag([0],F(1,2)),h(0)],
                          [h(0),h(1),diag([0,1],1),h(1)],
                          [h(0),h(1),diag([0],F(-1,2)),h(0),h(1)],
                          [h(0),h(0),diag([0],1),diag([0],F(1,2)),h(0)])):
        o=j%2
        n,L,S=framed(C,2,o,True)
        assert expectation_diag(L,S)==im_value(C,o)
    print("PASS",{"exact_physical_gadgets":gadget,"normal_frame_cases":54,
                  "bounded_frame_cases":4,"inverse_return_cases":24,
                  "graph_cases":108,"gates_checked":counts,
                  "max_bounded_supports_seen":bound,"corrected_readout_cases":correction})

if __name__=="__main__":
    main()
