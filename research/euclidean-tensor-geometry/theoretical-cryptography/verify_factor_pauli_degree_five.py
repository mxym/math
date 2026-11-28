#!/usr/bin/env python3
"""Exact signed-state and finite layout checks for the degree-five reduction."""
from collections import Counter
from fractions import Fraction as F
from random import Random

if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

ROOTS = [(1,0),(0,1),(-1,0),(0,-1)]


def m(*ids):
    x=0
    for j in ids:
        x |= 1 << j
    return x


def rot(x,z,t=F(1),sgn=1):
    return x,z,F(t),sgn


def evolve(state, gates):
    D=1
    for x,z,t,sgn in gates:
        n=t.numerator
        d=t.denominator
        off=1+(x&z).bit_count()+2*(sgn<0)
        ret={i:(d*a,d*b) for i,(a,b) in state.items()}
        for i,(a,b) in state.items():
            u,v=ROOTS[(off+2*(z&i).bit_count())%4]
            j=i^x
            c,e=ret.get(j,(0,0))
            ret[j]=(c+n*(a*u-b*v),e+n*(a*v+b*u))
        state={j:u for j,u in ret.items() if u!=(0,0)}
        D*=d*d+n*n
    return state,D


def paths(N):
    assert N>=4 and not N%4
    return list(range(N)), [x+j for j in range(0,N,4) for x in (1,3,0,2)]


def prep(path):
    return [rot(m(a,b),m(b),sgn=-1) for a,b in zip(path,path[1:])]


def inv(seq):
    return [(x,z,-t,sgn) for x,z,t,sgn in reversed(seq)]


def zz(a,b,w,R,t):
    u,v,q=R
    return [rot(m(w,u),m(a),-1),
            rot(m(w,v),m(b,w),-t),
            rot(m(w,q),m(a),1)]


def transfer(a,b,ry,rx,RZ,mediated):
    return [rot(m(b,ry),m(b),-1),
            rot(m(*RZ),m(b),-1),
            *mediated,
            rot(m(a,rx),0,1),
            rot(m(a,b),0,-1)]


def encoding_tests():
    cnt=0
    for N in (4,8,12):
        for A in paths(N):
            for p in (0,1):
                S,D=evolve({p<<A[0]:(1,0)},prep(A))
                assert D==1<<(N-1)
                assert len(S)==1<<(N-1)
                assert all(j.bit_count()%2==p and u==(1,0) for j,u in S.items())
                cnt+=1
    return cnt


def transfer_tests():
    N=8
    A,B=paths(N)
    a,b,w,c=range(N,N+4)
    U=prep(A)+transfer(a,b,0,6,(1,5),zz(a,b,w,(2,3,4),F(1)))+inv(prep(B))
    assert len({x for x,_,_,_ in U})==len(U)
    for x in (0,1):
        for sp in (0,1):
            i=(x<<a)|(sp<<c)|((x^sp)<<A[0])
            S,D=evolve({i:(1,0)},U)
            assert D==1<<(2*N+5)
            expected={}
            for y in (0,1):
                j=(y<<b)|(sp<<c)|((y^sp)<<B[0])
                expected[j]=(((-1)**(x*y))<<(N+2),0)
            assert S==expected
    return 4


def mediation_tests():
    N=4
    A,B=paths(N)
    a,b,w=range(N,N+3)
    cnt=0
    for t in [F(1),F(-1),F(1,2),F(-1,2)]:
        U=prep(A)+zz(a,b,w,(0,1,2),t)+inv(prep(B))
        for x in (0,1):
            for y in (0,1):
                i=(x<<a)|(y<<b)|((x^y)<<A[0])
                j=(x<<a)|(y<<b)|((x^y)<<B[0])
                S,D=evolve({i:(1,0)},U)
                d,n=t.denominator,t.numerator
                assert D==(1<<(2*N))*(d*d+n*n)
                assert S=={j:(d<<N,((-1)**(x^y)*n)<<N)}
                cnt+=1
    return cnt


def make_layout(L,k):
    remaining=Counter(a for g,a,*r in L if g=="H")
    slot_ids=[]
    nslots=0
    for a in range(k):
        slot_ids.append(list(range(nslots,nslots+1+remaining[a])))
        nslots+=1+remaining[a]
    nmed=sum(g in ("H","ZZ") for g,*r in L)
    ndia=sum(g in ("H","Z") for g,*r in L)
    N=2*nslots+3*nmed+8*ndia
    N=max(4,((N+3)//4)*4)
    order=[]
    for a in range(nslots):
        order.extend([2*a,2*a+1,N+a])
    for j in range(nmed):
        o=2*nslots+3*j
        order.extend([o,o+1,o+2,N+nslots+j])
    order.extend(range(2*nslots+3*nmed,N))
    assert sorted(order)==list(range(N+nslots+nmed))
    index={a:i for i,a in enumerate(order)}
    live=[0]*k
    med=dia=0
    P,Q=paths(N)
    U=prep(P)

    def Z1(a,t):
        nonlocal dia
        o=2*nslots+3*nmed+8*dia
        dia+=1
        return rot(m(o,o+4),m(a),t)

    def Z2(a,b,t):
        nonlocal med
        o=2*nslots+3*med
        w=N+nslots+med
        med+=1
        return zz(a,b,w,(o,o+1,o+2),t)

    for g,a,b,t in L:
        i=slot_ids[a][live[a]]
        A=N+i
        if g=="H":
            live[a]+=1
            j=slot_ids[a][live[a]]
            B=N+j
            Zgate=Z1(B,-1)
            U.extend([rot(m(B,2*j),m(B),-1), Zgate,
                      *Z2(A,B,1), rot(m(A,2*i+1),0,1), rot(m(A,B),0,-1)])
        elif g=="Z":
            U.append(Z1(A,t))
        else:
            assert g=="ZZ"
            B=N+slot_ids[b][live[b]]
            U.extend(Z2(A,B,t))
    U.extend(inv(prep(Q)))
    assert med==nmed and dia==ndia
    E=set()
    D=Counter()
    maxbw=0
    for x,z,t,sgn in U:
        assert t in [F(1),F(-1),F(1,2),F(-1,2)] and sgn in (-1,1)
        assert x.bit_count()==2 and (x|z).bit_count()<=3
        assert x not in E
        E.add(x)
        a,b=(x&-x).bit_length()-1,x.bit_length()-1
        D[a]+=1
        D[b]+=1
        maxbw=max(maxbw,abs(index[a]-index[b]))
    maxd=max(D.values())
    assert maxd<=5 and maxbw<=4
    return maxd,maxbw,len(U)


def logical_native(L):
    seq=[]
    for g,a,b,t in L:
        if g=="H":
            # H = Z R_Y(1). Multiplying by i is harmless in C dagger Z C.
            seq.extend([rot(m(a),m(a),1),rot(0,m(a),1),rot(0,m(a),1)])
        elif g=="Z":
            seq.append(rot(0,m(a),t))
        else:
            seq.append(rot(0,m(a,b),t))
    return seq


def contrast(C,o):
    U=logical_native(C)
    S,D=evolve({0:(1,0)},U)
    p=F(sum(a*a+b*b for i,(a,b) in S.items() if i >> o & 1),D)
    assert F(sum(a*a+b*b for a,b in S.values()),D)==1
    T,D2=evolve({0:(1,0)},U+[rot(0,m(o),1)]*2+inv(U))
    assert D2==4*D*D
    a,b=T.get(0,(0,0))
    assert a==0 and F(b,2*D)==1-2*p
    return p


def main():
    print("prefix",encoding_tests(),transfer_tests(),mediation_tests())
    rng=Random(472211)
    prof=set();nall=0;ccheck=0
    for step in range(80):
        k=2+step%6
        L=[]
        cnt=step+1
        for _ in range(cnt):
            g=rng.choice(["H","Z","ZZ"])
            a,b=rng.sample(range(k),2)
            t=rng.choice([F(1),F(-1),F(1,2),F(-1,2)]) if g=="Z" else rng.choice([1,-1])
            L.append((g,a,b,t))
        o=step%k
        W=L+[("Z",o,0,F(1))]*2+[(g,a,b,-t) for g,a,b,t in reversed(L)]
        d,b,n=make_layout(W,k)
        prof.add((d,b))
        nall+=n
        if step<24:
            contrast(L,o);ccheck+=1
    assert (5,4) in prof
    assert contrast([],0)==0
    assert contrast([("H",0,0,1),("Z",0,0,1),("Z",0,0,1),("H",0,0,1)],0)==1
    print("PASS",{"parity_states":12,"clean_H":4,"ZZ_mediation":16,
                  "graph_instances":80,"validated_physical_gates":nall,
                  "degree_bandwidth_profiles":sorted(prof),"return_contrasts":ccheck+2})


if __name__=="__main__":
    main()
