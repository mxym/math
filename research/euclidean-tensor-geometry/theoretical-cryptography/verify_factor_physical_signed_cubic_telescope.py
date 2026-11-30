"""Exact recursive signed cubic contraction and weighted remainder of the actual echoes."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from collections import defaultdict
from fractions import Fraction as F
from random import Random
from verify_factor_symbolic_echo_repartition import (
    chart, reduce_symbolic, find_guards, census, ix, subst, xorf_int,
)
from verify_factor_terminal_cubic_blocks import average, gauss

def activate(P,p,d,term):
    cuts=[i for i in range(p+d) if not term>>i&1]
    new=0
    unpack={}
    for j,t in enumerate(cuts):
        unpack[t]=1<<j
    Q=set()
    for v in P:
        z=sum(unpack[i] for i in ix(v&~term))
        Q.symmetric_difference_update({z})
    return Q,p-(term&((1<<p)-1)).bit_count(),d-(term>>p).bit_count()


def compress_groups(P,h):
    remain={s for s in P if s.bit_count()==h}
    N=defaultdict(set)
    for s in remain:
        for i in ix(s):N[s^(1<<i)].add(s)
    for q,cl in sorted(N.items(),key=lambda a:(-len(a[1]),a[0])):
        Z=cl&remain
        if not Z:continue
        H=xorf_int(t^q for t in Z)
        assert H and H&q==0
        remain.difference_update(Z)
        yield q,H,Z
    assert not remain

def activate2(P,p,d,M,L):
    R,Y,X=activate(P,p,d,M)
    def label(i):return i-(M&((1<<i)-1)).bit_count()
    T=sum(1<<label(i) for i in ix(L))
    assert T
    # Preserve conditional data degree by solving a data bit if one occurs.
    j=T.bit_length()-1
    Q=[]
    for i in range(Y+X):
        q=lambda i:1<<(i-int(i>j))
        if i==j:Q.append({0}|{q(k) for k in ix(T^(1<<j))})
        else:Q.append({q(i)})
    return subst(R,Q),Y-int(j<Y),X-int(j>=Y)


def canonical(P,p,d,W):
    if 0 in P:P=P^{0};W=-W
    a=0
    for j in P:a|=j
    live=list(ix(a));m={i:1<<j for j,i in enumerate(live)}
    N=(a&((1<<p)-1)).bit_count()
    return (N,len(live)-N,frozenset(sum(m[i] for i in ix(j)) for j in P)),W

def degree(P):return max((u.bit_count() for u in P),default=0)

def add_into(M,k,v):
    u=M.get(k,F(0))+v
    if u:M[k]=u
    elif k in M:del M[k]

def place(P,p,d,W,D,low,high,const):
    if degree(P)<=2:
        const[0]+=W*gauss(P);return
    K,w=canonical(P,p,d,W)
    if degree(P)<=D:add_into(low,K,w)
    else:add_into(high,K,w)

def compile_steps(R,D,levels):
    L={};high={};c=[F(0)];states=[]
    for (p,d,P),W in R.items():
        place(set(P),p,d,W,D,L,high,c)
    for j in range(levels):
        H={};G=0;zeros=0
        for (p,d,P),W in high.items():
            Q=set(P)
            for h in sorted({u.bit_count() for u in P if u.bit_count()>D},reverse=True):
                for M,A,C in compress_groups(P,h):
                    Q.difference_update(C)
                    Z,Y,X=activate2(Q,p,d,M,A)
                    U,r,f,v=reduce_symbolic(Z,Y,X)
                    G+=1
                    if U is None:zeros+=1;continue
                    SS,Y1,X1=U
                    place(SS,Y1,X1,-2*W*F(2)**(-h-r),D,L,H,c)
            place(Q,p,d,W,D,L,H,c)
        high=H
        states.append((j+1,len(L),len(high),sum(abs(w) for w in high.values()),
            sum(abs(w) for w in L.values()),c[0],G,zeros))
        if not high:break
    return L,high,c[0],states


def direct_tests():
    rng=Random(405)
    res=[0,0]
    for h in range(100):
        p=1+h%4;d=1+(h//4)%4
        P={y|(x<<p) for y in range(1<<p) for x in range(1<<d)
           if x.bit_count()<=2 and rng.randrange(6)==0}
        Q={u for u in P if rng.randrange(3)==0}
        init={}
        for S,W in ((P,F(3,8)),(Q,F(-1,2))):
            T,w=canonical(S,p,d,W)
            add_into(init,T,w)
        original=F(3,8)*average(P,p+d)-F(1,2)*average(Q,p+d)
        D=2+h%3
        L,H,c,S=compile_steps(init,D,1+(h%3))
        val=c+sum(w*average(P,p+d) for (p,d,P),w in L.items())
        unsolved=sum(w*average(P,p+d) for (p,d,P),w in H.items())
        assert original==val+unsolved
        assert abs(original-val)<=sum(abs(w) for w in H.values())
        res[bool(H)]+=1
    return res

EXPECTED={
    9:(1072,1705,4846,F(31323,2048),F(151,2048),F(2705,8192),F(3309,8192),
       [F(1919,4096),F(0)]),
    12:(5081,26784,146202,F(13159405,131072),F(-181,524288),F(137881,524288),F(34425,131072),
       [F(594035,32768),F(45349,65536),F(21,16384),F(0)]),
}

def replay(quick):
    R=defaultdict(dict)
    for w,b,p,d,g,P in chart():
        if quick and w==12:
            break
        Z,r,_,_=reduce_symbolic(P,p,d)
        if Z is not None:
            Q,Y,X=Z
            K,W=canonical(Q,Y,X,F(2)**(g-r))
            add_into(R[w],K,W)
    result={}
    for w,T in sorted(R.items()):
        L,H,c,S=compile_steps(T,3,4)
        assert not H
        total=num=0
        for (p,d,P),W in L.items():
            assert degree(P)==3
            G=find_guards(P,p,d);C=list(ix(G))
            todo=[i for i in range(p+d) if not G>>i&1]
            perm={i:j for j,i in enumerate(C+todo)}
            Q={sum(1<<perm[i] for i in ix(t)) for t in P}
            assert all((q>>len(C)).bit_count()<=2 for q in Q)
            _,u,ab=census(Q,len(C),len(todo),0)
            total+=W*u;num+=1<<len(C)
        got=(len(T),len(L),num,sum(abs(w) for w in L.values()),c,total,total+c,
             [t[3] for t in S])
        assert got==EXPECTED[w],(w,got)
        result[w]=got
    return result

if __name__=="__main__":
    import sys
    assert all(a=="--quick" for a in sys.argv[1:])
    print("signed weighted phase truth comparisons:",direct_tests(),flush=True)
    print("actual normalized cubic combinations and remainder ledgers:",replay("--quick" in sys.argv),flush=True)
    print("physical signed cubic telescope: exact PASS")
