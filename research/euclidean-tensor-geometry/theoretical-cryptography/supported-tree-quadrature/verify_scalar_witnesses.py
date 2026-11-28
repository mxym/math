#!/usr/bin/env python3
"""Independent scalar barycentric pruning; compact runs and fourth-order cost."""
from fractions import Fraction as F
from math import prod, isqrt, comb
from collections import defaultdict

def reduce_packet(chunk):
    # A signed affine dependence comes from the top Lagrange coefficient.
    by={}
    for x,w,tag in chunk:
        a,old=by.get(x,(0,tag))
        by[x]=(a+w,old)
    pivots=0
    while len(by)>5:
        xs=list(by)[:6]
        u=[1/prod(x-y for y in xs if y!=x) for x in xs]
        assert all(not sum(v*x**k for x,v in zip(xs,u)) for k in range(5))
        t=min(by[x][0]/v for x,v in zip(xs,u) if v>0)
        for x,v in zip(xs,u):
            w,tag=by[x]
            if w==t*v: del by[x]
            else:
                assert w-t*v>0
                by[x]=(w-t*v,tag)
        pivots+=1
    return [(x,w,tag) for x,(w,tag) in by.items()],pivots

def moments(atoms):
    return tuple(sum(w*x**k for x,w,_ in atoms) for k in range(5))

def solve(n,eps):
    values=[F(1)]+[F(1,2**(j+16)) for j in range(1,n)]
    V=[sum(a*a for a in values[j:]) for j in range(n+1)]
    T=[3*V[j]**2-2*sum(a**4 for a in values[j:]) for j in range(n+1)]
    tau=eps/(16*(1+isqrt(n)))
    center,states=[F(0)],[[(F(0),F(1),0)]]
    labels=[]; peak=piv=0
    exact_global=(F(1),F(0),V[0],F(0),T[0])

    def run(tag,j):
        y=F(0); loc=0
        for k in range(j):
            s=(tag>>k)&1
            loc=labels[k][loc,s]
            y+=(2*s-1)*values[k]
        return y,loc

    for j,a in enumerate(values,1):
        grouped=defaultdict(list); seeds={}; label={}
        for i,o in enumerate(center):
            for s in range(2):
                d=(2*s-1)*a
                x=o+d
                z=x**4+6*x*x*V[j]+T[j]
                if z:
                    k=(z.numerator.bit_length()-z.denominator.bit_length())//4
                    while z<F(2)**(4*k): k-=1
                    while z>=F(2)**(4*(k+1)): k+=1
                else:
                    k=None
                pool=seeds.setdefault(k,[])
                for c,g in pool:
                    if k is None or abs(c-x)<=tau*F(2)**k: break
                else:
                    g=len(grouped); pool.append((x,g))
                grouped[g].extend((u+d,w/2,mask | (s<<(j-1)))
                                  for u,w,mask in states[i])
                label[i,s]=g
        labels.append(label)
        states=[]; center=[]
        for g,group in grouped.items():
            sm=moments(group)
            packet,p=reduce_packet(group)
            assert moments(packet)==sm
            piv+=p
            assert len(packet)<=5
            assert all(run(tag,j)==(x,g) for x,w,tag in packet)
            center.append(sm[1]/sm[0])
            states.append(packet)
        peak=max(peak,len(states))
        if n<=12:
            actual=defaultdict(list)
            for tag in range(1<<j):
                x,g=run(tag,j)
                actual[g].append((x,F(1,2**j),tag))
            assert len(actual)==len(states)
            for g,packet in enumerate(states):
                assert moments(packet)==moments(actual[g])

    assert moments([a for packet in states for a in packet])==exact_global
    # Polynomial coupling formula, independent of pair enumeration.
    D=F(0); pair=F(0)
    for packet in states:
        m=moments(packet)
        D+=sum((-1)**k*comb(4,k)*m[k]*m[4-k]
               for k in range(5))/m[0]
        pair+=sum(w*v*(x-y)**4 for x,w,_ in packet
                  for y,v,_ in packet)/m[0]
    assert D==pair and 0<D<=eps**4*T[0]
    assert sum(map(len,states))<2**n and piv>0
    print("bits",n,"true outputs",2**n,"peak cells",peak,"final cells",len(states),
          "final witnesses",sum(map(len,states)),"pivots",piv,
          "moments, honest witnesses, certified W4 bound PASS")

if __name__=="__main__":
    solve(10,F(3,4))
    solve(40,F(1))
