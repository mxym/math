#!/usr/bin/env python3
"""Exact finite checks for FactorTwoVisitBusPrecision.md."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Use normal Python, without -O.")


def eval_energy(gates,output,assignment):
    out=1-assignment[output]
    for z,(op,*inputs) in gates:
        x=assignment[inputs[0]]
        v=assignment[z]
        if op=="and":
            y=assignment[inputs[1]]
            out+=x*y-2*x*v-2*y*v+3*v
        else:
            out+=(x+v-1)**2
    return out


def eval_circuit(inputs,gates,output):
    a={i+1:w for i,w in enumerate(inputs)}
    for z,(op,*refs) in gates:
        if op=="and":
            a[z]=a[refs[0]]*a[refs[1]]
        else:
            a[z]=1-a[refs[0]]
    return a[output]


def spin_coeffs(gates,output):
    poly=defaultdict(int)
    def add(p,v):
        poly[tuple(sorted(set(p)))]+=v
    add((),1)
    add((output,),-1)
    for z,(op,*refs) in gates:
        x=refs[0]
        if op=="and":
            y=refs[1]
            add((x,y),1)
            add((x,z),-2)
            add((y,z),-2)
            add((z,),3)
        else:
            add((),1)
            add((x,),-1)
            add((z,),-1)
            add((x,z),2)
    C=0
    J=defaultdict(int)
    for h,g in poly.items():
        if not h:
            C+=4*g
        elif len(h)==1:
            C+=2*g
            J[0,h[0]]-=2*g
        else:
            a,b=h
            C+=g
            J[0,a]-=g
            J[0,b]-=g
            J[a,b]+=g
    return C,{e:a for e,a in J.items() if a}


def layout(t,J,j):
    # Logical vertex types and graph edges, numbered in release order.
    requests=[[] for i in range(t)]
    links=[]
    for (a,b),w in J.items():
        for _ in range(abs(w)*j):
            eid=len(links)
            links.append(w>0)
            requests[a].append((eid,0))
            requests[b].append((eid,1))
    ports={}
    clones=set()
    path={}
    n=0
    for group in requests:
        depth=0
        def append(token):
            nonlocal n,depth
            if depth:
                path[n-1]=2
                path[n]=2
                n+=1
            clones.add(n)
            if token is not None:
                ports[token]=n
            n+=1
            depth+=1
        for token in group:
            i,j0=token
            wanted=int(j0==1 and not links[i])
            if depth%2!=wanted:
                append(None)
            append(token)
        if not group:
            append(None)
    returns={}
    for eid,sgn in enumerate(links):
        returns[n]=[(ports[eid,0],1),(ports[eid,1],1)]
        n+=1
    edges=[(i,i+1,a) for i,a in path.items()]
    edges += [(u,i,a) for i,ll in returns.items() for u,a in ll]
    assert all((i in clones) != (j in clones) for i,j,a in edges)
    co=Counter(i for u,v,w in edges for i in (u,v))
    assert max(co.values(),default=0) <=3
    cons=Counter()
    physical={n-1:0}
    gates=[]
    # current logical index i is on bus 0; fresh leaf index i+1.
    for i in range(n):
        for u,a in returns.get(i,[]):
            leaf=physical[u]
            gates.append((leaf,a,False))
            cons[leaf]+=1
        if i+1<n:
            leaf=i+1
            gates.append((leaf,path.get(i,0),True))
            physical[i]=leaf
            cons[leaf]+=1
    assert max(cons.values(),default=0)<=2
    mask=sum(1<<physical[i] for i in clones)
    return n,len(clones),gates,mask


def circuit_cases():
    instances=[
      (2,[(3,("and",1,2))],3),
      (2,[(3,("and",1,2)),(4,("not",3))],4),
      (2,[(3,("not",2)),(4,("and",1,3)),(5,("not",4))],5),
      (3,[(4,("not",1)),(5,("and",4,2)),(6,("and",5,3)),(7,("not",6))],7),
      (1,[(2,("not",1)),(3,("and",1,2))],3),
      (1,[(2,("and",1,1)),(3,("not",2))],3),
    ]
    assertions=0
    worst=0
    for ni,gs,o in instances:
        h=ni+len(gs)
        scores=Counter()
        C,J=spin_coeffs(gs,o)
        B=sum(abs(w) for w in J.values())
        A=(B-C)//2
        assert 2*A==B-C
        for s in product((1,-1),repeat=h+1):
            a={i:(1-s[0]*s[i])//2 for i in range(1,h+1)}
            E=eval_energy(gs,o,a)
            H=sum(abs(w)*(s[i]==(s[j] if w>0 else -s[j]))
                  for (i,j),w in J.items())
            assert E>=0 and H==A+2*E and 0<=H<=B
            scores[H]+=1
            assertions+=1
        sat=sum(eval_circuit(a,gs,o) for a in product((0,1),repeat=ni))
        R=2**(h+2)
        n,N,gates,mask=layout(h+1,J,2*(h+2))
        observed=sum(Q(cnt,R**b) for b,cnt in scores.items())/2**N
        count=observed*2**N*R**B
        assert count.denominator==1
        got=count.numerator//R**(B-A)%R//2 if 0<=A<=B else 0
        assert got==sat
        worst=max(worst,n)
    return assertions,len(instances),worst


def dense_expect(n,gates,mask):
    # Each computational string has one cyclotomic phase modulo 32.
    # Model the monomial star gates, then use X parity:
    # Phi_32(z)=z^16+1. No floating point.
    G=[0]*(1<<n)
    M=len(G)
    for leaf,a,sw in gates:
        B=[0]*M
        m=1|(1<<leaf)
        for x,g in enumerate(G):
            par=(x&m).bit_count()%2
            y=x^(m if (sw and par) else 0)
            B[y]=(g+(a if not par else -a))%32
        G=B
    cnt=Counter((G[x]-G[x^mask])%32 for x in range(M))
    coeff=[cnt[j]-cnt[j+16] for j in range(16)]
    assert all(v==0 for v in coeff[1:])
    return Q(coeff[0],M)


def exact_contact_tests():
    exact=0
    for t,J,j in (
       (2,{(0,1):1},2),
       (2,{(0,1):-1},2),
       (3,{(0,2):1},2),
       (3,{(1,2):-1},2),
       (1,{},2),
    ):
        n,N,gates,mask=layout(t,J,j)
        F=Q(0)
        for s in product((1,-1),repeat=t):
            w=sum(abs(c)*(s[i]==(s[k] if c>0 else -s[k])) for (i,k),c in J.items())
            F+=Q(1,2**(j//2*w))
        assert dense_expect(n,gates,mask)==F/2**N
        exact+=n
    return exact


def digit_tests():
    rng=Random(173)
    n=10
    m=1<<n
    cases=0
    for _ in range(8):
        lin=[rng.randint(-32,32)*2 for i in range(n)]
        pairs={(i,j):4*rng.randint(-32,32) for i in range(n) for j in range(i+1,n)}
        for b in range(1,5):
            f=[]
            for x in range(m):
                e=sum(v for i,v in enumerate(lin) if x&(1<<i))
                e+=sum(v for (i,j),v in pairs.items() if x&(1<<i) and x&(1<<j))
                f.append((e>>b)&1)
            for i in range(n):
                for x in range(m):
                    if x&(1<<i):
                        f[x]^=f[x^(1<<i)]
            assert max((x.bit_count() for x,y in enumerate(f) if y),default=0)<=2**(b-1)
            cases+=1
    return cases


if __name__ == "__main__":
    print("EXACT energy/frozen count/max emitted vertices",*circuit_cases())
    print("EXACT direct star phase parity, vertices across cases",exact_contact_tests())
    print("EXACT digit degree distributions",digit_tests())
    print("PASS")
