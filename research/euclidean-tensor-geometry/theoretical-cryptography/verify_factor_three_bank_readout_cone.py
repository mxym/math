"""One deeper exact readout boundary and its minimal support."""
from fractions import Fraction as F
from random import Random
from time import perf_counter
from statistics import median
import sys
import numpy as np
from verify_factor_nonflat_matching_gram import matchings, phase
from verify_factor_packed_readout import fwht_inplace
from verify_factor_paired_suffix_sectors import refexact
from verify_factor_two_bank_readout_cone import (
    plan_cut, pruned_quartet, projected_local_pair, bit_walsh,
    halfdot, local as two_bank, baseline, gamma
)
if not __debug__: raise RuntimeError("Use ordinary Python mode.")

def geometry(n,M,d):
    t,q,r=plan_cut(n,M,d)
    flipped={t,*q[1:],*r[1:]};old={t,*q,*r}
    G=[g for g in M[(d-3)%len(M)] if set(g)&flipped]
    U=old.union(*G);new=sorted(U-old)
    active=new+[t,*r,*q]
    z={x:len(U)-1-j for j,x in enumerate(active)}
    # A spectator is a wire outside the observable's support, not a removed
    # amplitude index. Every spectator assignment still appears in the dot.
    order=[j for j in range(n) if j not in z]+active
    gates=[tuple(z[x] for x in g) for g in G]
    return t,q,r,sorted(U),active,order,gates,z

def err(n,h):
    g=gamma(h);N=1<<n
    e=g*(2+g)+gamma(2*N+2)*(1+g)**2
    return 3*e+F(1,1<<53)*(3+3*e)

def value(A,n,M,d,mode,B_phase=None):
    t,q,r,U,active,order,gates,z=geometry(n,M,d);u=len(U)
    if mode=='block':
        # Lay out the 11-wire support in each contiguous Walsh block, and
        # keep the old 7 subaxes at the least-significant end for the dot.
        A=A.reshape((2,)*n).transpose([n-1-j for j in order]).reshape(-1,1<<u)
        fwht_inplace(A,u)
        A*=phase(np.arange(1<<u,dtype=np.int32),gates)
        A=A.reshape(-1)
        base=halfdot(A,z[t])
        V=A.reshape(-1,2,8,8)
        W=pruned_quartet(pruned_quartet(V).swapaxes(-1,-2))
        corr=2*float(W[:,0].ravel()@W[:,1].ravel())
    else:
        for j in U:bit_walsh(A,j)
        A*=B_phase if B_phase is not None else phase(np.arange(1<<n,dtype=np.int32),M[(d-3)%len(M)])
        base=halfdot(A,t);corr=projected_local_pair(A,n,t,q,r)
    h=(d-4)*n+u
    return (base-corr/8)*2.0**(-n-h),err(n,h+4)


def folded_error(n,h):
    g=gamma(h);N=1<<n
    e=g*(2+g)+gamma(2*N+2)*(1+g)**2
    return 5*e+gamma(8)*(5+5*e)

def folded_value(A,n,M,d):
    context=geometry(n,M,d)
    s=len(context[3]);order=context[5]
    A=A.reshape((2,)*n).transpose([n-1-j for j in order]).reshape(-1,1<<s)
    return folded_on_layout(A,n,d,context)

def folded_on_layout(A,n,d,context):
    t,q,r,U,active,order,gates,z=context;s=len(U)
    assert A.ndim==2 and A.shape[1]==1<<s
    P=np.arange(1<<s,dtype=np.int32)
    # Base term: K conjugates the target flip to Z and the two neighboring
    # controls to an X-basis rank-one projector.
    target=1<<z[t]; B=next(g for g in gates if z[t] in g)
    j,k=[1<<v for v in B if v!=z[t]]
    D=A.reshape(-1,2,target)
    def ss(p):
        p=p.ravel(order='K');return float(p@p)
    bd=ss(D[:,0,:])-ss(D[:,1,:])
    I=P[(P&(target|j|k))==0]
    def minus_pair(I):
        return (A[:,I]-A[:,I^j])-(A[:,I^k]-A[:,I^j^k])
    bd-=0.5*(ss(minus_pair(I))-ss(minus_pair(I^target)))
    # In the correction K on the four control wires cancels across the
    # diagonal bank, replacing it by independent conjugated reflections.
    C={z[j] for j in (*q[1:],*r[1:])};Fwd=sorted(set(range(s))-C)
    V=A.reshape(-1)
    for i in Fwd:bit_walsh(V,i)
    nf=0
    for g in gates:
        u=[1<<j for j in g if j in C]
        out=sum(1<<j for j in g if j not in C)
        u0=sum(u)
        J=P[(P&(u0|out))==out]
        if len(u)==0:
            A[:,J]*=-1
        elif len(u)==1:
            z0=A[:,J].copy();Js=J^u[0]
            A[:,J]=A[:,Js];A[:,Js]=z0
        else:
            nf+=1
            Jx=[J^sum(bit for k,bit in enumerate(u) if w>>k&1) for w in range(1<<len(u))]
            z1=[A[:,j].copy() for j in Jx]
            parity=[-1 if i.bit_count()&1 else 1 for i in range(len(z1))]
            e=z1[0].copy()
            for x,p in zip(z1[1:],parity[1:]):
                if p==1:e+=x
                else:e-=x
            e*=2.0**(1-len(u))
            for j,x,p in zip(Jx,z1,parity):
                A[:,j]=x-e if p==1 else x+e
    bit=lambda x:((P>>z[x])&1)
    I=P[(bit(t)==0)&(bit(q[0])==(1^(bit(q[1])&bit(q[2]))))&
        (bit(r[0])==(1^(bit(r[1])&bit(r[2]))))]
    L=A[:,I].ravel(order='K');R=A[:,I^target].ravel(order='K')
    cr=2*float(L@R)*2.0**(-len(Fwd))
    beta=(bd-2*cr)*2.0**(-n*(d-3))
    return beta,folded_error(n,(d-4)*n+len(Fwd)+32*nf+4)

def three_bank(n,M,d,mode='folded'):
    X=np.arange(1<<n,dtype=np.int32)
    # Only sectors actually reached in the prefix are compiled here.
    phases=[phase(X,b) for b in M]
    A=np.ones(len(X))
    for i in range(d-3):
        A*=phases[i%len(M)]
        if i<d-4:fwht_inplace(A,n)
    return folded_value(A,n,M,d) if mode=='folded' else value(A,n,M,d,mode,phases[(d-3)%len(M)])

def static(n,M,d):
    t,q,r,U,active,order,gates,z=geometry(n,M,d)
    s=len(U)
    V=np.arange(1<<s,dtype=np.int32)
    phase_table=phase(V,gates).astype(np.int64)
    chi=lambda b:1-2*((V>>z[b])&1)
    possible=[]
    for masku in range(4):
        su=(2-chi(q[0])) if masku==0 else (-chi(q[0]) if masku<3 else chi(q[0]))
        for maskv in range(4):
            sv=(2-chi(r[0])) if maskv==0 else (-chi(r[0]) if maskv<3 else chi(r[0]))
            f=(1<<z[t])|sum(1<<z[q[1+j]] for j in range(2) if masku>>j&1)
            f|=sum(1<<z[r[1+j]] for j in range(2) if maskv>>j&1)
            row=((8 if not (masku or maskv) else 0)-su*sv)*phase_table*phase_table[V^f]
            possible.append((f,row.astype(np.int64)))
    wits={}
    for j in active:
        mask=1<<z[j]
        if any(f&mask and np.any(row) for f,row in possible):
            wits[j]='flip'
        elif any(np.any(row != row[V^mask]) for f,row in possible):
            wits[j]='depends'
    total=sum(int(np.count_nonzero(fwht_inplace(row.copy(),s))) for f,row in possible)
    if (n,d) in ((15,16),(18,10)):
        assert len(U)==len(wits)==11 and total=={15:880,18:664}[n]
    return U,wits,total

def self_test():
    rng=Random(415832);n=9;k=0
    for _ in range(400):
        M=[]
        for i in range(3):
            z=rng.sample(range(n),n)
            M.append([tuple(z[j:j+3]) for j in range(0,n,3)])
        d=rng.randrange(4,11)
        try:plan_cut(n,M,d)
        except AssertionError:continue
        a,e=three_bank(n,M,d);b,r=two_bank(n,M,d,True);c,f=three_bank(n,M,d,'sliced')
        assert abs(F(a)-F(b))<=e+r and abs(F(a)-F(c))<=e+f
        z,g=three_bank(n,M,d,'folded')
        assert abs(F(a)-F(z))<=e+g and abs(F(a)-F(baseline(n,M,d)))<=2*r
        k+=1
        if k==100:break
    assert k==100



def bench(n,d):
    A=[];B=[];C=[];D=[]
    Ts=[A,B,C,D]
    for i in range(19):
        for j in [(i+k)%4 for k in range(4)]:
            t=perf_counter();M=matchings(n)
            if j==0:b,e=three_bank(n,M,d,'sliced')
            if j==1:b,e=three_bank(n,M,d,'folded')
            if j==2:b,e=two_bank(n,M,d,True)
            if j==3:b=baseline(n,M,d)
            Ts[j].append(perf_counter()-t)
            if j<3:assert abs(F(b)-refexact(n))<=e
            else:assert abs(F(b)-refexact(n))<F(1,10**10)
    M=matchings(n);b,e=three_bank(n,M,d,'sliced')
    print(n,d,'actual',b,'certificate',float(e),'static',static(n,M,d),
          'sliced, folded, two-bank, baseline ms',[round(1000*median(x),3) for x in Ts],
          'trimmed ranges',[(round(sorted(x)[4]*1000,3),round(sorted(x)[-5]*1000,3)) for x in Ts],
          'paired median saving, wins',[ (1000*median(c-a for a,c in zip(x,C)),
                 sum(a<c for a,c in zip(x,C))) for x in (A,B)],flush=True)
if __name__=='__main__':
    assert sys.argv[1:] in ([],['--benchmark'])
    if sys.argv[1:]:self_test()
    for n,d in ((15,16),(18,10)):
        if sys.argv[1:]:bench(n,d)
        else:
            M=matchings(n);v,e=three_bank(n,M,d)
            print(n,d,'physical bias',v,'error at most',F((e*10**15).__ceil__(),10**15),'minimum support',static(n,M,d))
