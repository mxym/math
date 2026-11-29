#!/usr/bin/env python3
"""Exact congruence and Gauss checks over small unramified Witt rings."""
from itertools import combinations, product
from random import Random

from verify_field_quotient_exact_simulation import Field
from verify_witt_field_simulation import Lift, red

if not __debug__:
    raise RuntimeError("Run without -O")


def val(L,a):
    for i in range(L.h):
        if any(x%L.p**(i+1) for x in a):
            return i
    return L.h


def div(L,a,j):
    p=L.p**j
    assert all(x%p==0 for x in a)
    return tuple(x//p for x in a)


def inv(L,a):
    assert val(L,a)==0
    return L.power(a,(L.K.q-1)*L.K.q**(L.h-1)-1)


def ss(L,values):
    a=L.zero
    for v in values:
        a=L.add(a,v)
    return a


def lin(L, cols, x):
    return [ss(L,(L.mul(c[i],xj) for c,xj in zip(cols,x))) for i in range(len(x))]


def unit(L,n,i):
    return [L.one if j==i else L.zero for j in range(n)]


def outer(L,a,b):
    return [L.add(x,y) for x,y in zip(a,b)]


def Q_at(L,Q,x):
    return ss(L,(L.mul(a,L.mul(x[i],x[j])) for (i,j),a in Q.items()))


def fit(L,n,Q,T):
    diag=[Q_at(L,Q,c) for c in T]
    out={(j,j):a for j,a in enumerate(diag)}
    for i,j in combinations(range(n),2):
        p=Q_at(L,Q,outer(L,T[i],T[j]))
        out[i,j]=L.sub(L.sub(p,diag[i]),diag[j])
    return out


def pair_solve(L,A,B,C,x,y):
    """Solve (A B; B C) times (u,v) = (x,y) with unit determinant."""
    det=L.sub(L.mul(A,C),L.mul(B,B))
    det=inv(L,det)
    u=L.mul(det,L.sub(L.mul(C,x),L.mul(B,y)))
    v=L.mul(det,L.sub(L.mul(A,y),L.mul(B,x)))
    return u,v


def decomposition(L,n,Q):
    W=[unit(L,n,i) for i in range(n)]
    i=0
    blocks=[]

    def remap(T):
        nonlocal W,Q
        Q=fit(L,n,Q,T)
        W=[lin(L,W,c) for c in T]

    while i<n:
        r=min((val(L,x) for (a,b),x in Q.items() if a>=i),default=L.h)
        if r==L.h:
            blocks += [(j,1,r,"zero") for j in range(i,n)]
            break
        sq=next((a for a in range(i,n) if val(L,Q[a,a])==r),None)
        cr=next(((a,b) for a,b in combinations(range(i,n),2)
                 if val(L,Q[a,b])==r),None)
        if L.p==2 and cr is not None:
            a,b=cr
            labels=list(range(i))+[a,b]+[j for j in range(i,n) if j not in (a,b)]
            remap([unit(L,n,j) for j in labels])
            M=L.scale(2,div(L,Q[i,i],r))
            N=div(L,Q[i,i+1],r)
            P=L.scale(2,div(L,Q[i+1,i+1],r))
            T=[unit(L,n,j) for j in range(n)]
            for j in range(i+2,n):
                x=L.scale(-1,div(L,Q[i,j],r))
                y=L.scale(-1,div(L,Q[i+1,j],r))
                T[j][i],T[j][i+1]=pair_solve(L,M,N,P,x,y)
            remap(T)
            assert all(Q[k,j]==L.zero for k in (i,i+1) for j in range(i+2,n))
            blocks.append((i,2,r,"pair"))
            i+=2
            continue

        if sq is None:
            assert L.p%2 and cr is not None
            a,b=cr
            T=[unit(L,n,j) for j in range(n)]
            T[a][b]=L.one
            remap(T)
            sq=a
            assert val(L,Q[sq,sq])==r
        T=[unit(L,n,j) for j in range(n)]
        T[i],T[sq]=T[sq],T[i]
        remap(T)
        c=div(L,Q[i,i],r)
        d=r+int(L.p==2)
        divisor=inv(L,c if L.p==2 else L.scale(2,c))
        T=[unit(L,n,j) for j in range(n)]
        for j in range(i+1,n):
            T[j][i]=L.scale(-1,L.mul(div(L,Q[i,j],d),divisor))
        remap(T)
        assert all(Q[i,j]==L.zero for j in range(i+1,n))
        blocks.append((i,1,r,"unary"))
        i+=1
    return W,Q,blocks


def hist(L,Q,ell,values,T):
    out=[0]*L.mod
    for x in product(values,repeat=len(ell)):
        A=ss(L,[Q_at(L,Q,x)]+[L.mul(a,b) for a,b in zip(ell,x)])
        out[T[A]]+=1
    return out


def circ(a,b):
    d=len(a)
    out=[0]*d
    for i,v in enumerate(a):
        for j,w in enumerate(b):
            out[(i+j)%d]+=v*w
    return out


def block_value(L,Q,ell,f,values,T):
    i,s,j,kind=f
    bq={(x-i,y-i):Q[x,y] for x in range(i,i+s) for y in range(x,i+s)}
    ll=ell[i:i+s]
    zero=[0]*L.mod
    if kind=="zero":
        return [len(values)]+[0]*(L.mod-1) if ll[0]==L.zero else zero
    if any(val(L,l)<j for l in ll):
        return zero
    if s==1:
        c=div(L,bq[0,0],j)
        if L.p==2 and L.h-j==1:
            target=L.K.pow(L.residue(c),L.K.q//2)
            good=L.residue(div(L,ll[0],j))==target
            return [len(values)]+[0]*(L.mod-1) if good else zero
        if L.p==2:
            if val(L,ll[0])<j+1:
                return zero
            t=[L.mul(div(L,ll[0],j+1),inv(L,c))]
        else:
            t=[L.mul(div(L,ll[0],j),inv(L,L.scale(2,c)))]
    else:
        A=L.scale(2,div(L,bq[0,0],j))
        B=div(L,bq[0,1],j)
        C=L.scale(2,div(L,bq[1,1],j))
        t=pair_solve(L,A,B,C,div(L,ll[0],j),div(L,ll[1],j))
    z=hist(L,bq,[L.zero]*s,values,T)
    sh=T[L.scale(-1,Q_at(L,bq,t))]
    return [z[(i-sh)%L.mod] for i in range(L.mod)]


def random_elem(L,rng):
    return tuple(rng.randrange(L.mod) for _ in range(L.a))


def test(L,rng):
    values=list(L.all())
    T={v:L.trace(v) for v in values}
    for x in values:
        f=[0]*L.mod
        for y in values:
            f[T[L.mul(x,y)]]+=1
        assert red(f,L.p,L.h)==(
            ((len(values),)+(0,)*((L.p-1)*L.p**(L.h-1)-1))
            if x==L.zero else (0,)*((L.p-1)*L.p**(L.h-1)))
    checks=0
    kinds=set()
    for ii in range(18):
        n=3 if len(values)<=16 else 2
        Q={}
        for i in range(n):
            for j in range(i,n):
                if ii%5==0:
                    w=L.zero
                elif ii%5==1 and i==j:
                    w=L.scale(L.p**(L.h-1),L.one)
                elif ii%5==2 and i==j:
                    w=L.one
                elif ii%5 in (1,2):
                    w=L.scale(L.p**L.h,random_elem(L,rng))
                else:
                    w=L.scale(L.p**(ii%L.h),random_elem(L,rng))
                Q[i,j]=w
        W,V,blocks=decomposition(L,n,Q)
        for _ in range(8):
            x=[random_elem(L,rng) for j in range(n)]
            assert Q_at(L,V,x)==Q_at(L,Q,lin(L,W,x))

        for mode in range(3):
            if mode==0:
                ell=[random_elem(L,rng) for j in range(n)]
            elif mode==1:
                ell=[L.zero]*n
            else:
                # Linear part that is visibly a polar translation of Q.
                w=[random_elem(L,rng) for i in range(n)]
                ell=[L.sub(L.sub(Q_at(L,Q,outer(L,w,unit(L,n,i))),
                                 Q_at(L,Q,w)),Q_at(L,Q,unit(L,n,i))) for i in range(n)]
            newl=[ss(L,(L.mul(x,y) for x,y in zip(ell,c))) for c in W]
            want=hist(L,Q,ell,values,T)
            pred=[1]+[0]*(L.mod-1)
            for block in blocks:
                a=block_value(L,V,newl,block,values,T)
                pred=circ(pred,a)
                kinds.add(block[3])
            assert red(pred,L.p,L.h)==red(want,L.p,L.h)
            checks+=1

    # Substitute an affine torsion fiber u=u0+p^e z, then divide coefficients.
    divs=0
    for _ in range(20):
        e=rng.randrange(L.h+1)
        d=rng.randrange(L.h+1)
        r=L.scale(L.p**max(d-e,0),random_elem(L,rng))
        u0=random_elem(L,rng)
        c=L.sub(L.scale(L.p**d,random_elem(L,rng)),L.mul(r,u0))
        ct=L.add(c,L.mul(r,u0))
        rt=L.scale(L.p**e,r)
        a,b=div(L,ct,d),div(L,rt,d)
        for z in values:
            u=L.add(u0,L.scale(L.p**e,z))
            k=L.add(c,L.mul(r,u))
            h=L.add(a,L.mul(b,z))
            assert L.scale(L.p**d,h)==k
            divs+=1
    return checks,divs,kinds


def main():
    fs=[(Field(2,(1,)),2),(Field(2,(1,)),3),(Field(2,(1,)),4),
        (Field(2,(1,1)),2),(Field(2,(1,1)),3),(Field(3,(1,)),2)]
    rng=Random(1729)
    p=a=b=0
    kinds=set()
    for K,h in fs:
        L=Lift(K,h)
        c,d,e=test(L,rng)
        p+=K.q**h
        a+=c
        b+=d
        kinds.update(e)
    assert kinds=={"pair","unary","zero"}
    print("PASS primitive_rows=%d quadratic_fibers=%d coefficient_divisions=%d kinds=3"
          %(p,a,b))


if __name__=="__main__":
    main()
