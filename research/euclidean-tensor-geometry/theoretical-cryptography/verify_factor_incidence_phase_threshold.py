#!/usr/bin/env python3
"""Exact verification of incidence polynomial coefficients and physical copy forests."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from random import Random
from verify_factor_echo_quadratic_aggregation import exact_circuit,path_echo

if not __debug__:
    raise RuntimeError("Run without -O.")

def H(x):
    while x:
        y=x&-x;x^=y;yield y.bit_length()-1
def direct(n,M):
    return F(sum(1-2*(sum((z&w)==w for w in M)%2) for z in range(1<<n)),1<<n)

def copy_tree(M):
    M=set(M);variables=sorted(set().union(*(set(H(t)) for t in M)))
    inc={i:[v for v in sorted(M) if v>>i&1] for i in variables}
    n=0;f={0} if 0 in M else set();s=0
    pins={};mapbit={};owner={};edges=[];aux=[]
    def alloc():
        nonlocal n
        r=n;n+=1;return r
    for v,L in inc.items():
        r=len(L)
        leaf=[alloc() for _ in L]
        owner.update({j:v for j in leaf})
        if r==2:
            T=[(leaf[0],leaf[1])]
        elif r>2:
            i=alloc();owner[i]=v
            T=[(i,leaf[0]),(i,leaf[1]),(i,leaf[2])]
            for q in leaf[3:]:
                u,w=T.pop(0);a=alloc();owner[a]=v
                T.extend([(u,a),(a,w),(a,q)])
        else:T=[]
        for i,j in T:
            y=alloc();s+=1
            f.add((1<<i)|(1<<y));f.add((1<<j)|(1<<y))
            edges.extend([(i,y),(j,y)]);aux.append((y,i,j))
        for t,i in zip(L,leaf):
            mapbit.setdefault(t,[]).append(i)
    for t,I in mapbit.items():
        while len(I)<3:
            z=alloc();u=alloc();pins[z]=u
            f.add(1<<u);f.add((1<<u)|(1<<z))
            edges.append((u,z));s+=1
            I.append(z)
        f.add(sum(1<<i for i in I))
    return n,f,s,pins,owner,edges,aux

def check_structure(A):
    n,M,s,pins,owner,edges,aux=A
    D=Counter(i for p in M for i in H(p))
    assert max(D.values(),default=0)<=3
    Cs=[p for p in M if p.bit_count()==3]
    assert sum(p.bit_count() for p in Cs)==sum(Cs).bit_count()
    assert all((x.bit_count()==2) for x in M if any(D[i]==3 for i in H(x)))
    Q={i:i for i in range(n)}
    def get(i):
        while Q[i]!=i:i=Q[i]
        return i
    for u,v in edges:
        a,b=get(u),get(v)
        assert a!=b
        Q[a]=b
    assert len(aux)+len(pins)==s
    assert len(edges)==sum(p.bit_count()==2 for p in M)
    Fm=[]
    for c in Cs:
        p=sum(1<<owner[i] for i in H(c) if i in owner)
        Fm.append(p)
    return set(Fm)|({0} if 0 in M else set())

def test_copy():
    r=Random(371);c=0
    for n in range(1,7):
        for _ in range(25):
            A={i for i in range(1<<n) if i.bit_count()<=3 and r.randrange(3)==0}
            ans=copy_tree(A)
            N,Fx,s,pins,owner,edges,aux=ans
            assert check_structure(ans)==A
            if N<=19:
                assert direct(N,Fx)==direct(n,A)*F(1,1<<s)
                c+=1
            for j in range(10):
                active=set(range(N))-set(pins.values())-{v for v,_,_ in aux}
                X=sum(r.randrange(2)<<i for i in active)
                if j<3:
                    tr=r.randrange(1<<n)
                    X=sum((tr>>v&1)<<i for i,v in owner.items())|sum(1<<z for z in pins)
                coeff={y:((X>>i)^(X>>j))&1 for y,i,j in aux}
                coeff.update({a:1^(X>>z&1) for z,a in pins.items()})
                got={i:sum((p&(1<<i)!=0) and (p&~(1<<i))&X==(p&~(1<<i))
                         for p in Fx)%2 for i in coeff}
                assert got==coeff
    print("PASS 150 copy forests,",c,"full exhaustive amplification identities")

def strict_data(N,Q):
    M=list(sorted(Q-{0}));k=len(M)
    D=Counter(i for t in M for i in H(t))
    assert all(1<=d<=3 for d in D.values())
    w=[2*sum(D[i]==1 for i in H(t))+sum(D[i]==2 for i in H(t))-2 for t in M]
    assert min(w)>=1
    z=[F(0)]*(sum(w)+1)
    for S in range(1<<k):
        W=[(t,w[j]) for j,t in enumerate(M) if S>>j&1]
        U=0
        for t,s in W:U|=t
        bias=F((-2)**len(W),1<<U.bit_count())
        a=Counter(i for t,s in W for i in H(t))
        inc=F(2)**(sum(max(0,r-1) for r in a.values())+sum(1-t.bit_count() for t,s in W))
        assert inc*((-1)**len(W))==bias
        z[sum(s for t,s in W)]+=bias
    assert z[0]==1 and sum(z)>0
    assert sum(z)*(-1 if 0 in Q else 1)==direct(N,Q)
    return z

def positive():
    # Each cubic shares one read-three, one read-two, and one private bit.
    Q={1<<(i//3)|1<<(2+(i%3))|1<<(5+i) for i in range(6)}
    P=strict_data(11,Q)
    assert len(P)==7
    print("PASS genuine read-three strict two-group polynomial:",P)
    # Explicit physical Z bias of a 3-qubit H/CCZ/H circuit.
    U=[('H',0),('H',1),('H',2),('T',0,1,2),('H',2)]
    b=exact_circuit(3,U,2);n,h,Fx=path_echo(3,U+[('P',2)]+list(reversed(U)))
    assert b==F(1,2)
    assert b==F(2)**(n-h//2)*direct(n,Fx)
    G=copy_tree(Fx)
    assert check_structure(G)==Fx
    c=direct(n,Fx)*F(1,1<<G[2])
    assert F(2)**(n-h//2+G[2])*c==b
    print("PASS a physically normalized half-bias is unchanged by forest encoding")

if __name__=="__main__":
    test_copy();positive()
