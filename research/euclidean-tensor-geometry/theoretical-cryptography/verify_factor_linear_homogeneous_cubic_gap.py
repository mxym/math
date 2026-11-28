"""Exact checks for the affine-plane pin on linear cubic hypergraphs."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random

from verify_factor_connected_cubic_gap import build as source_build
from verify_factor_connected_cubic_gap import recognize as source_test
from verify_factor_connected_cubic_gap import raw_amplitude

if not __debug__:
    raise RuntimeError("Use ordinary Python, not -O.")

R=Random(7458887)
T=set(t for t in combinations(range(9),3) if sum(t)%3==0 and sum(x//3 for x in t)%3==0)
P=T | {(0,9,10),(9,11,12),(1,9,13),(11,13,14),(12,13,15)}


def term(seq):
    return tuple(sorted(seq))


def local():
    sums=[[0,0],[0,0]]
    pp=[0,0]
    assert len(T)==12 and Counter(i for e in T for i in e)=={i:4 for i in range(9)}
    assert len({ab for e in P for ab in combinations(e,2)})==3*len(P)
    for x in range(512):
        val=sum(all(x>>v&1 for v in e) for e in T)
        sums[x&1][x>>1&1]+=(-1)**val
    assert sums==[[40,-8],[-8,-40]]
    for x in range(1<<16):
        val=sum(all(x>>v&1 for v in e) for e in P)
        pp[x>>13&1]+=(-1)**val
    assert pp==[0,256]
    return pp


def hybrid(n,F):
    f=[]
    ctr=0
    for e in F:
        new=list(e)
        while len(new)<3:
            f.extend(term(v+n for v in z) for z in P)
            new.append(n+13)
            n+=16
            ctr+=1
        f.append(term(new))
    return n,f,ctr


def conn(U,edges):
    A={u:set() for u in U}
    for e in edges:
        for v in e:
            A[v].update(set(e)-{v})
    left=set(U)
    out=[]
    while left:
        x=left.pop()
        S={x}
        ext=[x]
        while ext:
            x=ext.pop()
            for v in A[x]&left:
                left.remove(v); S.add(v); ext.append(v)
        out.append(S)
    return out


def plane_matches(C,T0,r,i):
    pair={}
    for e in T0:
        for v in e:
            pq=frozenset(set(e)-{v})
            if pq in pair:
                return False
            pair[pq]=v
    if len(pair)!=36:
        return False
    def third(p,q):
        return pair[frozenset((p,q))]
    q=third(r,i)
    for j in C-{r,i,q}:
        l=third(r,j)
        V=[r,i,q,j,third(q,l),third(i,l),l,third(q,j),third(i,j)]
        if len(set(V))==9 and {term(V[j] for j in e) for e in T}==T0:
            return True
    return False


def parse(n,edges):
    F=set(edges)
    if len(F)!=len(edges) or any(len(t)!=3 or len(set(t))!=3 for t in F):
        raise ValueError("simple and 3-uniform")
    pair={ab for e in F for ab in combinations(e,2)}
    if len(pair)!=3*len(F):
        raise ValueError("nonlinear")
    N=set(range(n))
    inc=defaultdict(set)
    for e in F:
        for x in e:
            inc[x].add(e)
    if set(inc)!=N or max(len(e) for e in inc.values())>5:
        raise ValueError("vertex degrees")
    if len(conn(N,F))!=1:
        raise ValueError("disconnected")
    H={i for i,e in inc.items() if len(e)>=4}
    allhigh={e for e in F if set(e)<=H}
    C=conn(H,allhigh)
    singles={next(iter(u)) for u in C if len(u)==1}
    if any(len(v) not in (1,9) for v in C):
        raise ValueError("high-components")
    private=set()
    ports=set()
    internal=set()
    seq=[]
    for U in (u for u in C if len(u)==9):
        I={e for e in allhigh if set(e)<=U}
        B={e for u in U for e in inc[u] if e not in I}
        if len(I)!=12 or len(B)!=2 or any(len(set(e)&U)!=1 for e in B):
            raise ValueError("plane boundary")
        z=sorted((len(set(e)&(H-U)),e) for e in B)
        if [k for k,e in z]!=[0,1]:
            raise ValueError("boundary roles")
        X,Y=z[0][1],z[1][1]
        r=next(iter(set(X)&U)); i=next(iter(set(Y)&U))
        t=next(iter(set(Y)&(H-U)))
        a=next(iter(set(Y)-H))
        if a not in X or r==i or t not in singles or not plane_matches(U,I,r,i):
            raise ValueError("bad marked plane")
        b=next(iter(set(X)-{r,a}))
        if len(inc[a])!=3 or len(inc[b])!=1:
            raise ValueError("a,b roles")
        A=next(iter(inc[a]-{X,Y}))
        c,d=(x for x in A if x!=a)
        if any(x in H or len(inc[x])!=2 for x in (c,d)):
            raise ValueError("c,d roles")
        C0=next(iter(inc[c]-{A})); D0=next(iter(inc[d]-{A}))
        if t not in C0 or t not in D0 or len(inc[t])!=4:
            raise ValueError("two leaf edges")
        h=next(iter(set(C0)-{c,t})); k=next(iter(set(D0)-{d,t}))
        if len(inc[h])!=1 or len(inc[k])!=1:
            raise ValueError("leaf degree")
        ext=[a,b,c,d,t,h,k]
        if len(set(ext))!=7 or (set(ext)-{t})&H or set(ext)&private:
            raise ValueError("private roles")
        private.update(U|set(ext))
        ports.add(t)
        internal |= I|{X,Y,A,C0,D0}
        seq += [h,k,b,c,d,a]+sorted(U)+[t]
    if singles!=ports:
        raise ValueError("unassigned high vertex")
    outer=F-internal
    O=N-private
    if any(not set(e)<=O|ports for e in outer):
        raise ValueError("private incidence")
    X=[term(set(e)-ports) for e in outer]
    if len(set(X))!=len(X) or any(not e for e in X):
        raise ValueError("empty or duplicate")
    inv={x:j for j,x in enumerate(sorted(O))}
    R0=source_test(len(O),[term(inv[x] for x in e) for e in X])
    return O,set(X),seq,R0


def generic_gap(n,E,order):
    """Independent integer factor contractions, treating every bit uniformly."""
    factors=[(e,(1,1,1,1,1,1,1,-1)) for e in E]
    rem=set(range(n))
    def elim(x):
        D=[(e,v) for e,v in factors if x in e]
        S=sorted({u for e,v in D for u in e if u!=x})
        indices={u:j for j,u in enumerate(S+[x])}
        Di=[([indices[y] for y in e],v) for e,v in D]
        ans=[]
        for y in range(1<<len(S)):
            acc=0
            for z in (y,y|(1<<len(S))):
                m=1
                for ind,v in Di:
                    m*=v[sum((z>>i&1)<<j for j,i in enumerate(ind))]
                acc+=m
            ans.append(acc)
        factors[:]=[(e,v) for e,v in factors if x not in e]
        factors.append((S,ans))
        rem.remove(x)
    for x in order:
        elim(x)
    while rem:
        elim(min(rem,key=lambda x:len({u for e,v in factors if x in e for u in e})))
    out=1
    for e,v in factors:
        assert not e
        out*=v[0]
    return out


def instances():
    src=[(1,[]),(1,[("H",(0,))]),(1,[("H",(0,)),("Z",(0,)),("H",(0,))]),
         (1,[(x,(0,)) for x in ("H","Z","H","Z","H","Z","H")]),
         (2,[("H",(0,)),("H",(1,)),("Z",(0,))]),
         (3,[("CCZ",(0,1,2)),("H",(0,)),("Z",(1,))])]
    cases=ngap=nf=reject=0
    for w,C in src:
        n,F=source_build(w,C)
        N,E,k=hybrid(n,F)
        nf+=k
        for j in range(3):
            perm=R.sample(range(N),N)
            E1=[term(perm[x] for x in e) for e in E]
            O,F1,order,rr=parse(N,E1)
            assert O==set(perm[:n]) and F1=={term(perm[x] for x in e) for e in F}
            assert len(order)==16*k
            cases+=1
            if not j:
                w0,NC,bridges,circuit,_,_=rr
                v,b=raw_amplitude(w0,circuit)
                assert b==NC+w0 and n==NC+3*w0+2*bridges
                assert generic_gap(N,E1,order)==v*(2**(w0+bridges+8*k))
                ngap+=1
                # Damage one plane–port boundary state, while leaving names arbitrary.
                first=n
                e=term(perm[x] for x in (first+1,first+9,first+13))
                forged=[x for x in E1 if x!=e]+[term(perm[x] for x in (first,first+9,first+13))]
                try:
                    parse(N,forged)
                    raise AssertionError("accepted forged boundary")
                except ValueError:
                    reject+=1
    return cases,ngap,nf,reject


if __name__=="__main__":
    print(local(),instances(),"linear neutral affine-plane pin exact PASS")
