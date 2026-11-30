#!/usr/bin/env python3
"""Check readout-dependent path degree and phase formula for controlled Pauli sectors."""
from fractions import Fraction as F
from itertools import product
from random import Random
from verify_factor_central_pauli_readout import (
    I, bdot, centres, conj, construct, coord, dense, dense_cliff,
    gate_descr, hp, ids, label, mul, raw_decompose, seqmul, signed, span, sp, xor_all)

if not __debug__:
    raise RuntimeError("Run without -O.")

def mode(P,tests):
    if not P or (1,0) in tests:
        return 0
    if len(P)==1:
        return 1
    if len(P)==2:
        return 2 if not any(x!=(0,0) for x in tests) else 3
    assert len(P)==3
    return 4

def prep(n,S,G,O):
    k,c,f,L=raw_decompose(n,S,G,O)
    T=[(H,gate_descr(k,H)) for H in L[1:-1]]
    return k,c,f,L,T

def action(k,p,q,u):
    return (p if sp(k,q,u) else 0)^(q if sp(k,p,u) else 0)

def cert(k,L,T,limit=None,naive=False):
    """Highest ordered reach level seeded by readout and any rank-three insertions."""
    start=label(k,L[-1][0][0])
    red=(lambda Z: {z for z in Z if z}) if naive else span
    lev=[red([start])]
    b=0
    for _,(P,e,ts) in reversed(T):
        m=mode(P,ts)
        if m==4:
            b+=1
            lev[0]=red([*lev[0],*(label(k,u) for u in P)])
            if naive:
                lev[0]={xor_all(label(k,P[i]) for i in ids(s))^v
                        for s in range(1<<len(P)) for v in [0,*lev[0]]}
                lev[0].discard(0)
        if m not in (2,3):
            continue
        p,q=(label(k,u) for u in P)
        if m==2:
            lev=[red([u^action(k,p,q,u) for u in s]) for s in lev]
        else:
            if lev[-1]:
                lev.append(red([]))
            for j in reversed(range(1,len(lev))):
                lev[j]=red([*lev[j],*(action(k,p,q,u) for u in lev[j-1])])
            if limit is not None and len(lev)>limit+1 and lev[limit+1]:
                return None,b
    return max((j for j,s in enumerate(lev) if s),default=0),b

def ev_aff(y,l):
    return l[0]^bdot(y,l[1])

def subset_terms(H):
    d=len(H)
    for u in range(1<<d):
        w=seqmul(H[i][0] for i in ids(u))
        l=xor_all(H[i][1] for i in ids(u))
        c=F((-1 if u.bit_count()%2==0 else 1),1<<(d-1))+(1 if not u else 0)
        if c:
            yield w,l,c

def make_eval(k,L,T):
    h=[label(k,p) for p,_ in L[0]]
    C=list(h)
    for i in range(2*k):
        a=1<<i
        if coord(C,a) is None:
            C.append(a)
    m=(1<<len(h))-1
    annotated=[(H,D,mode(D[0],D[2]),list(subset_terms(H)) if len(D[0])==3 else [])
               for H,D in reversed(T)]
    def sector(y,profile=False):
        p,l=L[-1][0]
        B=[(signed(p,bdot(l,y)),F(1))]
        for H,(P,e,ts),m0,ex in annotated:
            if m0 in (0,1,2,3) and any(ev_aff(y,x) for x in ts):
                continue
            if m0==0:
                continue
            N=[]
            for R,c in B:
                v=label(k,R)
                com=[sp(k,label(k,p),v) for p in P]
                if m0==1:
                    N.append((signed(R,com[0]),c))
                elif m0 in (2,3):
                    a,b=com
                    flip=(a&b)^(b&ev_aff(y,e[0]))^(a&ev_aff(y,e[1]))
                    q=signed(mul(mul(R,P[0] if b else I),P[1] if a else I),flip)
                    N.append((q,c))
                else:
                    for p,a,s in ex:
                        for q,b,t in ex:
                            N.append((signed(mul(mul(p,R),q),bdot(a^b,y)),c*s*t))
            B=N
        ans=[]
        re=im=F(0)
        for p,c in B:
            v=label(k,p)
            row=coord(C,v)
            assert row is not None
            resid=row>>len(h)
            if resid and not profile:
                continue
            pp=seqmul(signed(L[0][i][0],bdot(L[0][i][1],y)) for i in ids(row&m))
            exp=(p[2]-pp[2])%4
            if profile:
                ans.append((v,resid,exp,c))
            if not resid:
                if exp%2==0:
                    re+=c if not exp else -c
                else:
                    im+=c if exp==1 else -c
        assert not im
        return (re,ans) if profile else re
    return sector

def mobi(degdata):
    b=degdata[:]
    n=len(b).bit_length()-1
    assert len(b)==1<<n
    for i in range(n):
        for s in range(1<<n):
            if s>>i&1:
                b[s]^=b[s^(1<<i)]
    return max((j.bit_count() for j,t in enumerate(b) if t),default=0)

def small_tests():
    r=Random(348)
    levels={}
    phases=zero=0
    for run in range(40):
        n=6
        Z=lambda j:(0,1<<j,0)
        X=lambda j:(1<<j,0,0)
        Y=lambda j:mul((0,0,1),mul(X(j),Z(j)))
        k0=3
        loc=lambda q:r.choice([X(q),Y(q),Z(q)])
        C=[('H',j) for j in range(k0,n)]
        C+=r.sample([('H',i) for i in range(k0)]+[('S',i) for i in range(k0)]+[('C',0,1),('C',1,2)],4)
        v=[(1,0)]+[(0,0)]*63
        for g in C:
            v=dense_cliff(v,g)
        S=[conj(n,C,Z(j)) for j in range(n)]
        G=[[a] for i in range(k0) for a in (Z(i),X(i))]+[[Z(j)] for j in range(k0,n)]
        Ga=[]
        for j in range(5):
            t,u=r.sample(range(k0),2)
            a,b=r.sample(range(k0,n),2)
            p,q=mul(loc(t),Z(a)),mul(loc(u),Z(b))
            if j<3 and run<36:
                Ga.append([p,q,signed(Z(r.randrange(k0,n)),r.randrange(2))])
            elif j==3:
                Ga.append([p,q,signed(mul(p,q),1)])
            else:
                Ga.append([p,Z(a),Z(b)])
        if run%3==0:
            Ga.append([loc(j) for j in range(3)])
        r.shuffle(Ga)
        G+=Ga
        O=seqmul(loc(j) for j in range(k0))
        k,c,f,L,T=prep(n,S,G,O)
        assert (k,c,f)==(3,3,3)
        d,b=cert(k,L,T)
        assert (d,b)==cert(k,L,T,naive=True)
        assert cert(k,L,T,limit=d)==(d,b)
        if d:
            assert cert(k,L,T,limit=d-1)[0] is None
        levels[d]=levels.get(d,0)+1
        ev=make_eval(k,L,T)
        values=[ev(y,True) for y in range(1<<f)]
        bias=sum(t for t,_ in values)/(1<<f)
        assert bias==dense(n,v,G,O)
        for col in zip(*(z for _,z in values)):
            ll,eq,ph,frac=zip(*col)
            assert len(set(frac))==1
            assert mobi(list(ll))<=d and mobi(list(eq))<=d
            assert mobi([h&1 for h in ph])<=d+1
            assert mobi([h>>1 for h in ph])<=2*d+2
            phases+=any(h%2 for h in ph)
            zero+=any(eq)
    assert max(levels)>=2 and phases and zero and 0 in levels
    print('PASS exact dense sector and phase comparisons, levels',sorted(levels.items()),
          'odd phase branches',phases,'nontrivial projectors',zero)

def family(m):
    # m^3 disjoint active paths, three shared banks of classical sector bits.
    bank=list(product(range(m),repeat=3))
    count=len(bank);k=4*count;c=3*m;n=k+c
    X=lambda j:(1<<j,0,0)
    Z=lambda j:(0,1<<j,0)
    zs=lambda j,i:Z(k+j*m+i)
    S=[signed(Z(v),v%4==0) for v in range(k)]+[X(j) for j in range(k,n)]
    Gates=[[Z(4*a+h),X(4*a+h+1),zs(h,key[h])]
           for h in range(3) for a,key in enumerate(bank)]
    Gates += [[X(4*a),zs(0,key[0]),zs(2,key[2])] for a,key in enumerate(bank)]
    Gates += [[Z(4*a+3),zs(0,key[0]),zs(1,key[1])] for a,key in enumerate(bank)]
    O=seqmul(Z(4*a+3) for a in range(count))
    return n,S,Gates,O

def family_test():
    n,S,G,O=family(2)
    k,c,f,L,T=prep(n,S,G,O)
    assert (k,c,f)==(32,6,6) and cert(k,L,T)==(3,0)
    assert centres(n,S,G,O,True)==(32,6,6,6)
    ev=make_eval(k,L,T)
    vals=[]
    checks=[]
    # The central normal form may relabel the sector coordinates, so
    # compare the complete signed value multiset and prove the raw XOR independently.
    for sh in range(1<<f):
        vals.append(ev(sh))
        bits=[int(i%4==0) for i in range(k)]
        for L0 in G:
            a,b,z=L0
            if a[0] or b[0]:
                x=(a[0]|b[0]).bit_length()-1
                aa=[q for q in ids(a[1]|b[1]|z[1]) if q<k]
                cc=[q-k for q in ids(a[1]|b[1]|z[1]) if q>=k]
                if all(bits[p] for p in aa) and all(sh>>q&1 for q in cc):
                    bits[x]^=1
        ref=sum(bits[4*j+3] for j in range(k//4))&1
        expected=1
        for j in range(3):
            expected &= ((sh>>(2*j))&3).bit_count()&1
        assert ref==expected
        checks.append(1-2*ref)
    assert all(v in (-1,1) for v in vals)
    assert sorted(checks)==sorted(vals)
    assert sum(vals)/(1<<f)==F(3,4)
    n,S,G,O=family(3)
    k,c,f,L,T=prep(n,S,G,O)
    assert (k,c,f)==(108,9,9) and cert(k,L,T)==(3,0)
    assert centres(n,S,G,O,True)==(108,9,9,9)
    print('PASS physical depth-three controlled CNOT family, bias 3/4, (k,c,w)=(32,6,6),(108,9,9)')

def regular():
    C=[[(8,0,5),(1,4,7),(6,2,3)],[(7,8,2),(4,6,5),(1,3,0)],
       [(0,2,4),(3,7,5),(8,1,6)]]
    U=[('H',i) for i in range(9)]
    for i in range(6):
        U += [('T',*w) for w in C[i%3]]
        if i<5:
            U += [('H',j) for j in range(9)]
    U += [('H',6)]
    S,G,O=construct(9,U,6)
    k,c,f,L,T=prep(9,S,G,O)
    assert (k,c,f,cert(k,L,T))==(9,0,0,(0,18))
    print('PASS regular stress still outside: degree 0, all 18 exceptions')

if __name__=='__main__':
    small_tests()
    family_test()
    regular()
