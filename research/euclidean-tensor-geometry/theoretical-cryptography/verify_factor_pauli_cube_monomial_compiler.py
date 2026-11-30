#!/usr/bin/env python3
"""Exact regression checks for the common monomial cube compiler."""
if not __debug__:
    raise RuntimeError("Run in ordinary Python mode.")
from fractions import Fraction as Q
from itertools import product
from random import Random
from verify_factor_fixed_affine_guard_search import affine,ix
from verify_factor_conditional_pauli_path_rank import conjugate,add_rank
from verify_factor_pauli_cube_control_compiler import (
    axes,flatten,conflict,radical,gauge,initial_packet,triple_prod,svar,direct_cycle,
)

def par(x):
    return x.bit_count()&1

def sat(k,clauses):
    # Signed nonzero variable indices; graph indices are literal and complement.
    G=[[] for _ in range(2*k)];H=[[] for _ in range(2*k)]
    def idx(x):return 2*(abs(x)-1)+(x<0)
    for a,b in clauses:
        a,b=idx(a),idx(b)
        G[a^1].append(b);H[b].append(a^1)
        G[b^1].append(a);H[a].append(b^1)
    done=set();order=[]
    for s in range(2*k):
        W=[(s,False)]
        while W:
            i,end=W.pop()
            if end:order.append(i);continue
            if i in done:continue
            done.add(i);W.append((i,True))
            W.extend((j,False) for j in G[i] if j not in done)
    cc=[-1]*(2*k);t=0
    for s in reversed(order):
        if cc[s]>=0:continue
        W=[s];cc[s]=t
        while W:
            for i in H[W.pop()]:
                if cc[i]<0:cc[i]=t;W.append(i)
        t+=1
    if any(cc[i]==cc[i+1] for i in range(0,2*k,2)):return None
    S={1+i//2 for i in range(0,2*k,2) if cc[i]>cc[i+1]}
    assert all(any((v>0)==(abs(v) in S) for v in W) for W in clauses)
    return S

K=[tuple(x for x in range(1,8) if par(x&a)==0) for a in range(8)]
def mul3(R,v):return sum(par(r&v)<<i for i,r in enumerate(R))
def relation(R):
    return {(a,b) for a in range(1,8) for b in range(1,8)
            if all(par(x&mul3(R,y))==0 for x in K[a] for y in K[b])}
relations={tuple(r):relation(r) for r in product(range(8),repeat=3)}
def local_rank(R):
    return len({mul3(R,i) for i in range(8)}).bit_length()-1

def choose(A,n,O=None):
    m=len(A);M=[[] for _ in A];C=[]
    for i in range(m):
        for j in range(i+1,m):
            R=tuple(sum(svar(u,v,n)<<t for t,v in enumerate(A[j])) for u in A[i])
            r=local_rank(R)
            if r==3:return None
            if r==2:
                P=relations[R];a=dict(P);b={v:u for u,v in P}
                assert len(a)==len(b)==3
                M[i].append((j,a));M[j].append((i,b))
            elif r==1:
                u=next(mul3(R,z) for z in range(1,8) if mul3(R,z))
                v=next(x for x in R if x)
                C.append(((i,u),(j,v)))
    if O is not None:
        assert svar(O,O,n)==0 and par((O&((1<<n)-1))&(O>>n))==0
        for i,F in enumerate(A):
            u=sum(svar(v,O,n)<<j for j,v in enumerate(F))
            if u:C.append(((i,u),(i,u)))
    seen=set();number=0;G={};L=[];T=[]
    for i in range(m):
        if i in seen:continue
        loc=set();W=[i]
        while W:
            u=W.pop()
            if u in loc:continue
            loc.add(u);W.extend(v for v,_ in M[u] if v not in loc)
        seen|=loc;D=[]
        for x in range(1,8):
            B={i:x};W=[i];ok=True
            while W and ok:
                u=W.pop()
                for v,R in M[u]:
                    val=R.get(B[u],None)
                    if val is None or v in B and B[v]!=val:
                        ok=False;break
                    if v not in B:B[v]=val;W.append(v)
            if not ok:continue
            assert set(B)==loc
            number+=1;D.append((number,B))
            for u,v in B.items():
                assert (u,v) not in G
                G[u,v]=number
        if not D:return None
        L.append(D)
        for i0,(a,_) in enumerate(D):
            for b,_ in D[i0+1:]:T.append((-a,-b))
    for V in C:
        D=[G[v] for v in V if v in G]
        if not D:return None
        T.append(tuple((D*2)[:2]))
    S=sat(number,T)
    if S is None:return None
    R={}
    for L0 in L:
        B=[B for v,B in L0 if v in S]
        assert len(B)<=1
        R.update((B or [L0[0][1]])[0])
    return tuple(R[i] for i in range(m))

def label_product(A,u):
    x=0
    for j in ix(u):x^=A[j]
    return x

def actual_planes(A,n,L,O=None):
    B={};V=[]
    if O and add_rank(B,O):V.append(O)
    for P,x in zip(A,L):
        for w in K[x]:
            u=label_product(P,w)
            assert all(svar(u,v,n)==0 for v in V)
            if add_rank(B,u):V.append(u)
    for u in V:assert par((u&((1<<n)-1))&(u>>n))==0
    return V

def raw_good(P,v):
    S=[];basis={}
    for x in K[v]:
        if add_rank(basis,x):S.append(x)
    g=next(u for u in range(1,8) if u not in K[v]);S.append(g)
    X,Y,Z=[triple_prod(P,u) for u in S]
    assert X[0]==Y[0]==0
    a,b,s=Z;cx=1^X[2]^par(S[0]);cy=1^Y[2]^par(S[1])
    # a=0 or the two parity controls are invariant under a.
    assert (par(a&X[1])|par(a&Y[1]))==0
    return (1,a,b,1^s^par(g),X[1],cx,Y[1],cy)

def evaluate(W,x,back=False):
    s=0
    for g,a,b,z,u,e,v,f in (reversed(W) if back else W):
        w=(par(x&u)^e)&(par(x&v)^f) if g else 1
        if w:
            s^=z^par(b&x)^(par(a&b) if back else 0)
            x^=a
    return x,s

def grade(W):
    D=1;F=0;live=[]
    def major(v):return max([1]+[r for a,r in live if par(a&v)])
    for g,a,b,z,u,e,v,f in W:
        if not g:F=max(F,major(b));continue
        w=major(u)+major(v)
        F=max(F,w+major(b))
        if a:D=max(D,w);live.append((a,w))
    return D,F

def shift_step(a,b,s):
    return (0,a,b,s,0,0,0,0)

def compile_gauge(n,U,t,bad_at=(),prefer_diag=True):
    GG,O=flatten(U,n,t);HG=[axes(P,n) for P in GG];good=[j for j in range(len(GG)) if j not in bad_at]
    A=[HG[j] for j in good];target=O[0]|(O[1]<<n)
    L=choose(A,n,target) if prefer_diag else None
    if L is None:target=None;L=choose(A,n)
    if L is None:return None
    C=gauge(actual_planes(A,n,L,target),n)
    A0,p=initial_packet(n,C)
    OP=conjugate(*O,C[::-1])
    if target is not None:assert OP[0]==0
    good=dict(zip(good,L));Br=[(Q(1),[])]
    for j,PP in enumerate(GG):
        P=[conjugate(*q,C[::-1]) for q in PP]
        if j in good:
            g=raw_good(P,good[j])
            for _,v in Br:v.append(g)
        else:
            E=[(Q(3,4),shift_step(0,0,0))]
            E.extend((Q((-1)**(1+par(u)),4),shift_step(*triple_prod(P,u))) for u in range(1,8))
            Br=[(a*b,X+[g]) for a,X in Br for b,g in E]
    assert sum(abs(a) for a,_ in Br)==Q(5,2)**len(bad_at)
    return A0,p,shift_step(*OP),Br

def poly_eval(p,x):
    return sum(x&a==a for a in p)&1
def overlap(B,n,exact_character_checks=False):
    A,p,O,Br=B;z,H=affine(A,n)
    V=[z]
    for h in H:V += [x^h for x in V]
    weight=Q();tested=0
    for a,X in Br:
        for b,Y in Br:
            z=0
            for x in V:
                y,q0=evaluate(X,x)
                y,q1=evaluate([O],y)
                y,q2=evaluate(Y,y,True)
                k=sum((par(y&j)^e)<<i for i,(j,e) in enumerate(A))
                if exact_character_checks and tested<20:
                    assert sum((-1)**par(k&m) for m in range(1<<len(A)))==int(not k)*(1<<len(A))
                    tested+=1
                s=poly_eval(p,x)^q0^q1^q2^poly_eval(p,y)
                if k==0:z+=(-1)**s
            weight+=a*b*z/len(V)
    return weight,tested

def brute(A,n,O):
    def visit(Q,R):
        i=len(Q)
        if i==len(A):return Q
        for x in range(1,8):
            vs=[label_product(A[i],w) for w in K[x]]
            if all(svar(u,v,n)==0 for u in vs for v in R):
                q=visit(Q+[x],R+vs)
                if q is not None:return q
        return None
    return visit([],[] if O is None else [O])

def generated(m,blocks,R):
    V=3*m;M=[0]*V
    for i,j,r in blocks:
        for u,b in enumerate(r):
            for v in ix(b):
                x=3*i+u;y=3*j+v
                M[y]^=1<<x
    A=[((1<<i)|(m0<<V)) for i,m0 in enumerate(M)]
    return [tuple(A[3*i:3*i+3]) for i in range(m)]

def structural():
    R=Random(438)
    counts={}
    for r,S in relations.items():
        k=local_rank(r);counts[k]=counts.get(k,0)+1
        assert len(S)==(49,13,3,0)[k]
        if k==2:assert len(set(u for u,v in S))==len(set(v for u,v in S))==3
    assert counts=={0:1,1:49,2:294,3:168}
    C=[[r for r in relations if local_rank(r)==k] for k in range(4)]
    yes=no=with_o=without=0
    for repeat in range(360):
        m=1+repeat%5;n=3*m
        if repeat%4==0:weights=[0]+[0]*2+[1]*4+[2]*7+[3]
        elif repeat%4==1:weights=[0]*4+[1]*7+[2]
        elif repeat%4==2:weights=[0]*3+[1]+[2]*3
        else:weights=[0]*4+[1]*6
        A=generated(m,[(i,j,R.choice(C[R.choice(weights)]))
                      for i in range(m) for j in range(i+1,m)],R)
        for O in (None,R.randrange(1<<n)<<n):
            z=choose(A,n,O);e=brute(A,n,O)
            assert (z is None)==(e is None)
            if z is not None:
                V=actual_planes(A,n,z,O)
                assert len(V)<=n
                yes+=1
                with_o+=O is not None
                without+=O is None
            else:no+=1
    # Local pair relations are not the global test: all rank-two edges, with
    # zero globally coherent choices on at least one three-cube component.
    trial=0
    while True:
        n=9
        A=generated(3,[(0,1,R.choice(C[2])),(1,2,R.choice(C[2])),(0,2,R.choice(C[2]))],R)
        trial+=1
        if choose(A,n) is None and brute(A,n,None) is None:break
    print("independent 7-label recognition checks",counts,yes,no,with_o,without,trial,flush=True)
    return counts,yes,no

def get_U(R,n,swaps):
    U=[]
    for j in range(swaps):
        a,b=R.sample(range(n),2)
        U.append(R.choice((("H",a),("C",a,b),("CZ",a,b),("P",a),("X",a))))
    return U
def toff(a,b,c):
    return [("H",c),("T",a,b,c),("H",c)]

def physical():
    R=Random(4385);check=nonzero=non_diag=pairs=scalars=0
    for j in range(100):
        n=3+j%4
        U=get_U(R,n,4)
        for i in range(1+j%4):
            a,b,c=R.sample(range(n),3)
            if i==(j%4)//2 and j%3==0:U.append(("T",a,b,c));U+=get_U(R,n,9)
            else:U+=toff(a,b,c)
        U+=get_U(R,n,3)
        if j%3==1:U.append(("H",j%n))
        na=sum(q[0]=="T" for q in U)
        bad=(() if j%3!=0 else ((j%4)//2,))
        B=compile_gauge(n,U,j%n,bad,prefer_diag=j%2==0)
        if B is None:continue
        ans,test=overlap(B,n,j%2==0)
        assert ans==direct_cycle(n,U,j%n)
        for _,W in B[-1]:
            # Full permutation and signed inverse on all small words.
            D,F=grade(W);E,G=grade(W[::-1])
            tables=[[],[],[],[]]
            for x in range(1<<n):
                y,z=evaluate(W,x)
                u,t=evaluate(W,x,True)
                tables[0].append(y);tables[1].append(z)
                tables[2].append(u);tables[3].append(t)
                assert evaluate(W,y,True)==(x,z)
                assert evaluate(W,u)==(x,t)
            degrees=[D,F,E,G]
            for vals,g in zip(tables,degrees):
                for i in range(n):
                    for w in range(1<<n):
                        if w>>i&1:vals[w]^=vals[w^(1<<i)]
                assert all(u.bit_count()<=g for u in range(1<<n) if vals[u])
        check+=1;non_diag+=B[2][1]!=0;nonzero+=bool(ans)
        pairs+=len(B[-1])**2;scalars+=test
    print("physical circuit readouts",check,nonzero,non_diag,pairs,scalars,flush=True)
    return check,nonzero,non_diag,pairs,scalars

def dual_pairs(m):
    # Readout XOR of all the a_i, with even m. Every pair contributes when
    # the shared flag is one; all a_i initially one, every c_i initially zero.
    n=1+3*m;t=1;U=[("H",0)]
    for i in range(m):
        a,b,c=(3*i+j for j in (1,2,3))
        U += [("X",a),("H",b)]
    for i in range(m):
        a,b,c=(3*i+j for j in (1,2,3))
        U+=toff(a,b,c)+toff(c,0,a)
    U += [("C",3*i+1,t) for i in range(1,m)]
    return n,U,t

def pair_checks():
    R=Random(4383)
    for m in (2,4,128):
        n,U,t=dual_pairs(m)
        Q0,O=flatten(U,n,t);A=[axes(v,n) for v in Q0]
        for i in range(m):
            assert conflict(A,(2*i,2*i+1),n)
            assert all(svar(u,v,n)==0 for j in range(len(A)) if j//2!=i
                       for a in (2*i,2*i+1) for u in A[a] for v in A[j])
        # Exactly m needed by the old radical rule, independently of signs.
        assert not conflict(A,tuple(range(0,len(A),2)),n)
        B=compile_gauge(n,U,t)
        assert B is not None and B[2][1]==0 and len(B[-1])==1
        W=B[-1][0][1];D,F=grade(W);E,G=grade(W[::-1])
        assert max(D,E)<=4
        if m<=4:
            assert overlap(B,n)[0]==direct_cycle(n,U,t)==Q(1,2)
        else:
            # Independent native-basis path on actual affine input: H on b_i
            # and flag, basis X prepares 1 on a_i. On flag 0 all measured
            # a' =1; on flag 1 parity is parity of the independent b_i.
            for j in range(96):
                f=R.randrange(2);b=R.getrandbits(m)
                x=f|sum((1<<(3*i+1))|((b>>i&1)<<(3*i+2)) for i in range(m))
                for i in range(m):
                    a,b0,c=3*i+1,3*i+2,3*i+3
                    if x>>a&1 and x>>b0&1:x^=1<<c
                    if x>>c&1 and x&1:x^=1<<a
                z=sum(x>>(3*i+1)&1 for i in range(m))&1
                assert z==(f*par(b))
        print("paired physical separation",m,n,len(A),D,E,F,G,flush=True)
    return True

def orientation():
    W=[]
    for i in range(1,9):
        a=1<<i
        W.append((1,a,0,0,1<<(i-1),0,1<<(i+8),0))
    assert grade(W)[0]==9 and grade(W[::-1])[0]==2
    # Exact long product x0*s1*...*s8 in forward coordinate x8.
    I=[0]+list(range(9,17))
    t=0
    for z in range(1<<len(I)):
        x=sum(1<<I[i] for i in ix(z))
        t^=evaluate(W,x)[0]>>8&1
    assert t==1 and evaluate(W,0)[0]>>8&1==0
    return True

def base_reject():
    from verify_factor_observable_residual_stream import deep_family
    for n,l in ((6,6),(15,16),(18,10)):
        t,U=deep_family(n,l)
        G,O=flatten(U,n,t)
        assert choose([axes(P,n) for P in G],n) is None
    return True


def interleaved():
    R=Random(4386)
    for m in (1,2,64):
        n=2+3*m;y=1;U=[("H",i) for i in range(n)]
        for i in range(m):
            a,b,d=(3*i+j for j in (2,3,4))
            U+=toff(a,b,y)+[("T",y,0,d)]
        U+=[("H",y)]
        B=compile_gauge(n,U,y)
        assert B is not None and B[2][1]==0 and len(B[-1])==1
        W=B[-1][0][1];D,F=grade(W);E,G=grade(W[::-1])
        assert max(D,E)<=4
        if m<=2:
            assert overlap(B,n)[0]==direct_cycle(n,U,y)==Q(1,2)
        for __ in range(100):
            x=R.getrandbits(n)
            def ph(x):
                y=x>>1&1;s=0
                for i in range(m):
                    a,b,d=(3*i+j for j in (2,3,4))
                    y^=(x>>a&1)*(x>>b&1)
                    s^=y*(x&1)*(x>>d&1)
                return s
            q=(x&1)*par(x & sum(1<<(3*i+4) for i in range(m)))
            assert ph(x)^ph(x^2)==q
        print("shared-wire noncommuting sequence",m,n,D,E,F,G,flush=True)
    return True

if __name__=="__main__":
    st=structural();ph=physical()
    assert st[1]>100 and st[2]>100 and ph[0]>=60 and ph[2]>5
    assert pair_checks() and orientation() and base_reject() and interleaved()
    print("basis-free common monomial cube compiler: PASS",flush=True)
