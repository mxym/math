#!/usr/bin/env python3
"""Exact Bell PostBPP lower and upper one-shot construction checks."""
from fractions import Fraction as F
from itertools import product
from random import Random
from verify_factor_product_magic_width import rr,act
from verify_factor_uniform_bell_readout import (
    E,ZERO,cj,plus,mul,dots,weights,W,sign,
)

G=(2,0,1,3)
GG=tuple(G[G[i]] for i in range(4))


def compile_classical(n,gates,keep,out):
    m0=n+len(gates)
    rows=[(1<<(2*i),0) for i in range(m0)]
    for j in range(len(gates)):
        t,args=gates[j][0],gates[j][1]
        assert all(i<n+j for i in args)
    blocks=[]
    for j,(op,args) in enumerate(gates):
        w=n+j
        if op=="and":
            x,y=args
            blocks += [((1<<x,1),(1<<w,0)),((1<<x,0),((1<<y)|(1<<w),0))]
        elif op=="not":
            rows.append(((1<<(2*w+1))^(1<<(2*args[0]+1)),1))
        elif op=="xor":
            rows.append(((1<<(2*w+1))^(1<<(2*args[0]+1))^(1<<(2*args[1]+1)),0))
        else: raise ValueError(op)
    for j,L in enumerate(blocks):
        q=2*m0+6*j
        for k,(wire,b) in enumerate(L):
            rows.append(((1<<(q+k))^sum(1<<(2*i+1)
                                     for i in range(m0) if wire>>i&1),b))
        for j1,p in enumerate((G,GG),1):
            for k in (0,1):
                mask=1<<(q+2*j1+k)
                mask^=sum((((p[1<<i]^p[0])>>k)&1)<<(q+i) for i in (0,1))
                rows.append((mask,p[0]>>k&1))
    rows.append((1<<(2*keep+1),1))
    def pair_count(u):
        return sum(bool(u&(3<<j)) for j in range(0,2*m0+6*len(blocks),2))
    assert all(pair_count(r)<=3 for r,b in rows)
    return rows,blocks,m0


def classical_truth(n,gates,keep,out):
    q=[0,0]
    for x in range(1<<n):
        l=[(x>>i)&1 for i in range(n)]
        for t,inds in gates:
            a=l[inds[0]]
            if t=="not": v=1^a
            else:
                b=l[inds[1]]
                v=(a&b) if t=="and" else (a^b)
            l.append(v)
        if l[keep]: q[l[out]]+=1
    return q


def direct_lower(n,gates,keep,out,exhaustive=False):
    rows,B,m0=compile_classical(n,gates,keep,out)
    m=m0+3*len(B)
    q=[0,0]
    for y in range(1<<m0):
        x=sum(((y>>i)&1)<<(2*i+1) for i in range(m0))
        a=1
        has=True
        for j,L in enumerate(B):
            h=sum((dots(mask,y)^t)<<i for i,(mask,t) in enumerate(L))
            if h==3: has=False; break
            for i,z in enumerate((h,G[h],GG[h])):
                a*=W[z]
                x|=z<<(2*m0+6*j+2*i)
        if has and all(dots(r,x)==b for r,b in rows):
            assert a==1<<len(B)
            q[y>>out&1]+=a
    corr=classical_truth(n,gates,keep,out)
    assert q==[a<<len(B) for a in corr]
    assert sum(corr)>0
    if exhaustive:
        V=[0,0]
        for xs in product((0,1,2),repeat=m):
            xx=sum(x<<(2*i) for i,x in enumerate(xs))
            if any(dots(xx,r)!=b for r,b in rows): continue
            t=1
            for a in xs: t*=W[a]
            V[xx>>(2*out+1)&1]+=t
        assert V==q
    return q


def upper(m,A,b,f,z,k,D,V):
    p=sum(v for x,v in enumerate(V) if act(A,x)==b)
    if not p: return False
    N=plus(mul(mul(D[x],cj(D[x^f])),E[(2*k+4*dots(z,x))%8])
           for x,v in enumerate(V) if v and act(A,x)==b)
    assert N[2]==0 and N[1]==-N[3]
    if N==ZERO: return False
    Cpow=0   # C = (sqrt(2))^(-Cpow)
    S=0
    T=0
    for i in range(m):
        ff=(f>>(2*i))&3
        Cpow+=int(ff in (1,3))+2*int(ff==2)
    for x in range(1<<(2*m)):
        if act(A,x)!=b: continue
        w=1
        for i in range(m):
            l=(x>>(2*i))&3
            j=(f>>(2*i))&3
            w *= (2 if W[l] and W[l^j] else 0) if j else W[l]
        if w:
            Q=mul(mul(D[x],cj(D[x^f])),E[(2*k+4*dots(z,x))%8])
            assert Q[2]==0 and Q[3]==-Q[1]
            S+=w*sign(Q[0],Q[1])
            T+=w
    C=1<<((Cpow+1)//2)
    cnum=(0,1,0,-1) if Cpow%2 else (1,0,0,0)
    assert tuple(C*a for a in N)==tuple(S*v for v in cnum)
    assert sign(C*p-T*cnum[0],-T*cnum[1])>=0
    # C' = 1/C: its ratio to C is either 1 or 1/sqrt(2).
    classical=F(S,p*C+T)
    assert sign(N[0],N[1])*(1 if classical>0 else -1)==1
    assert abs(classical)>=F(abs(S),4*p*C)*(1+Cpow%2)
    return True


def sample(rng):
    count=0
    for m in range(1,6):
        D,V=weights(m)
        for _ in range(45):
            d=rng.randrange(m+1)
            while True:
                A=[rng.randrange(1<<(2*m)) for i in range(d)]
                if rr(A)==d: break
            f=rng.choice([x for x in range(1<<(2*m)) if not act(A,x)])
            z=rng.randrange(1<<(2*m))
            k=((f&z).bit_count()+2*rng.randrange(2))%4
            count+=upper(m,A,rng.randrange(1<<d),f,z,k,D,V)
    return count


def bent():
    for k in range(1,5):
        q=[(-1)**dots(x&((1<<k)-1),x>>k) for x in range(1<<(2*k))]
        F0=[sum((-1)**dots(h,x)*v for x,v in enumerate(q))
            for h in range(len(q))]
        assert all(abs(v)==1<<k for v in F0)


def main():
    assert direct_lower(2,[("and",(0,1))],0,2,True)==[4,4]
    assert direct_lower(2,[("and",(0,1)),("not",(2,))],3,2)==[12,0]
    assert direct_lower(3,[("xor",(0,1)),("and",(3,2)),
                          ("and",(1,3)),("xor",(4,5))],3,6)==[32,32]
    n=sample(Random(254))
    bent()
    print(f"PASS exact classical gate fibers; {n} nonzero signed two-mode readouts; bent-affine obstruction checks")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("run in normal Python mode without -O")
    main()
