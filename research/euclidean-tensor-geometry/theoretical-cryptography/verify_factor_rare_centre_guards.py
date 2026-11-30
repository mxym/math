#!/usr/bin/env python3
"""Check centered guards for rare ordered depth and control-dependent CCZ pruning."""
from fractions import Fraction as F
from random import Random
from verify_factor_central_pauli_readout import (
    I, afpoly, bdot, conj, construct, coord, dense, dense_cliff, ids, label, mul,
    seqmul, signed, solve, sp, span, xor_all)
from verify_factor_ordered_centre_degree import action, cert, ev_aff, make_eval, mode, prep, subset_terms
if not __debug__:
    raise RuntimeError("Run without -O.")
def mass(f,G):
    rs=solve(f,((r>>1,r&1) for r in G))
    return F(0) if rs is None else F(1,1<<(f-len(rs[1])))
def affine_guard(f,P):
    """Annihilator equations for the affine hull of a union of Boolean supports."""
    eq=[]
    for Q in P:
        rows={}
        for i in range(f+1):
            bit=1<<(i-1) if i else 0
            for q in Q:
                x=q|bit
                rows[x]=rows.get(x,0)^(1<<i)
        eq.extend((r,0) for r in rows.values())
    return solve(f+1,eq)[1]
def affine_union(f,P):
    rows=[]
    for C in P:
        s=solve(f,((r,c) for c,r in C))
        if s is not None:
            z,L=s
            rows+=[1|z<<1]+[v<<1 for v in L]
    return solve(f+1,((r,0) for r in rows))[1]
def holds(G,y):
    z=1|y<<1
    return all(not bdot(r,z) for r in G)
def one_test(P,ts):
    return next((t for t in ts if t!=(0,0)),(0,0))
def ordered_e(k,L,T,keep,d,f):
    u=label(k,L[-1][0][0])
    W=[[(u,())] if u else []]+[[] for _ in range(d)]
    bad=[]
    for j,(_, (P,e,ts)) in reversed(list(enumerate(T))):
        m=mode(P,ts)
        if m==4 and j in keep:
            W[0].extend((label(k,p),()) for p in P)
        if m in (2,3):
            p,q=(label(k,u) for u in P)
            if m==2:
                W=[[(u^action(k,p,q,u),E) for u,E in w] for w in W]
            else:
                cond=one_test(P,ts)
                for l in reversed(range(d+1)):
                    new=[(v,E+(cond,)) for u,E in W[l] if (v:=action(k,p,q,u))]
                    if l<d:
                        W[l+1].extend(new)
                    else:
                        bad.extend(E for v,E in new)
    return affine_union(f,bad),bad
def add(v,p,d):
    for a,b in p.items():
        m=a|d
        v[m]=v.get(m,0)^b
        if not v[m]:
            del v[m]
def vector_sum(vv):
    p={}
    for v in vv:
        add(p,v,0)
    return p
def symbolic_f(k,L,T,keep,d,f):
    q=label(k,L[-1][0][0])
    paths=[[{0:q}]+[{} for _ in range(d)]]
    bad=[]
    for j,(_, (P,e,ts)) in reversed(list(enumerate(T))):
        m=mode(P,ts)
        if not m:
            continue
        if m==4:
            if j not in keep:
                for VV in paths:
                    v=vector_sum(VV)
                    for w in P:
                        x=label(k,w)
                        bad.append({s for s,y in v.items() if sp(k,x,y)})
            else:
                W=[xor_all(label(k,P[i]) for i in ids(s)) for s in range(1<<len(P))]
                q=[]
                for VV in paths:
                    for x in W:
                        z=[a.copy() for a in VV]
                        add(z[0],{0:x},0)
                        q.append(z)
                paths=q
        elif m in (2,3):
            p,q=(label(k,u) for u in P)
            if m==2:
                paths=[[{m:y^action(k,p,q,y) for m,y in v.items()} for v in VV] for VV in paths]
            else:
                i,jj=one_test(P,ts)
                sel=afpoly((1^i,jj))
                for VV in paths:
                    for l in reversed(range(d)):
                        u={s:action(k,p,q,w) for s,w in VV[l].items()}
                        for cond in sel:
                            add(VV[l+1],u,cond)
    return affine_guard(f,bad),bad
def simulate_truncated(k,L,T,keep,d):
    O,z=L[-1][0]
    active=label(k,O)
    h=[label(k,p) for p,_ in L[0]]
    annotated=[(j,H,P,e,ts,mode(P,ts),list(subset_terms(H)) if len(P)==3 else [])
               for j,(H,(P,e,ts)) in reversed(list(enumerate(T)))]
    def value(y):
        rs=[((active,)+(0,)*d,(O[2]+2*bdot(z,y))%4,F(1))]
        for j,H,P,e,ts,m,ex in annotated:
            if not m or (m==4 and j not in keep):
                continue
            if m in (1,2,3) and any(ev_aff(y,t) for t in ts):
                continue
            nxt=[]
            for L0,t,c in rs:
                u=xor_all(L0)
                mask=(1<<k)-1
                R=(u&mask,u>>k,t)
                C=[sp(k,label(k,p),u) for p in P]
                if m==1:
                    nxt.append((L0,(t+2*C[0])%4,c))
                elif m in (2,3):
                    a,b=C
                    t0=(a*b)^(b&ev_aff(y,e[0]))^(a&ev_aff(y,e[1]))
                    K=signed(mul(mul(R,P[0] if b else I),P[1] if a else I),t0)
                    p,q=(label(k,w) for w in P)
                    if m==2:
                        L1=tuple(v^action(k,p,q,v) for v in L0)
                    else:
                        L1=(L0[0],)+tuple(L0[i]^action(k,p,q,L0[i-1]) for i in range(1,d+1))
                    nxt.append((L1,K[2],c))
                else:
                    for p,r,w in ex:
                        for q,s,v in ex:
                            K=signed(mul(mul(p,R),q),bdot(r^s,y))
                            L1=(L0[0]^label(k,p)^label(k,q),)+L0[1:]
                            nxt.append((L1,K[2],c*w*v))
            rs=nxt
        ans=F(0)
        for L0,t,c in rs:
            v=xor_all(L0)
            q=coord(h,v)
            if q is not None:
                P=seqmul(signed(L[0][i][0],bdot(L[0][i][1],y)) for i in ids(q))
                h0=(t-P[2])%4
                if h0%2==0:
                    ans+=c if h0==0 else -c
        return ans
    return value
def make(n,S,G,O,keep,d):
    k,c,f,L,T=prep(n,S,G,O)
    GE,E=ordered_e(k,L,T,keep,d,f)
    GF,F0=symbolic_f(k,L,T,keep,d,f)
    GU=solve(f+1,[(x,0) for x in GE])[1]
    HV=solve(f+1,[(x,0) for x in GF])[1]
    # Annihilator of the union: intersect the annihilator spaces.
    GU=solve(f+1,[(x,0) for x in GU+HV])[1]
    b=sum(mode(D[0],D[2])==4 and j in keep for j,(_,D) in enumerate(T))
    Mb=F(25,4)**b
    error=min((1+Mb)*mass(f,GE)+2*mass(f,GF),(1+Mb)*mass(f,GU))
    return (k,c,f,L,T),(GE,GF,GU,tuple(E),tuple(F0),error)
def random_test():
    r=Random(351)
    stats={}
    for i in range(48):
        n=6
        k0=3
        X=lambda j:(1<<j,0,0)
        Z=lambda j:(0,1<<j,0)
        Y=lambda j:mul((0,0,1),mul(X(j),Z(j)))
        loc=lambda j:r.choice([X(j),Y(j),Z(j)])
        G0=[[p] for j in range(k0) for p in (X(j),Z(j))]+[[Z(j)] for j in range(k0,n)]
        G=[]
        for _ in range(4):
            a,b=r.sample(range(k0),2)
            c,d=r.sample(range(k0,n),2)
            G.append([mul(loc(a),Z(c)),loc(b),signed(Z(d),r.randrange(2) if i%2 else 0)])
        j0=r.randrange(len(G)+1)
        G.insert(j0,[(loc if i%2 else Z)(j) for j in range(k0)])
        G.insert(r.randrange(len(G)+1),[(loc if i%2 else Z)(j) for j in range(k0)])
        keep=set() if i%2==0 else {len(G0)+r.randrange(len(G))}
        G=G0+G
        J=[('H',j) for j in range(k0,n)]+[('H' if r.randrange(2) else 'S',r.randrange(k0)) for _ in range(4)]
        S=[conj(n,J,Z(j)) for j in range(n)]
        O=seqmul((loc if i%2 else Z)(j) for j in range(k0))
        d=i%3
        (k,c,f,L,T),(GE,GF,GU,E,F0,error)=make(n,S,G,O,keep,d)
        assert (k,c,f)==(3,3,3)
        true=make_eval(k,L,T);ap=simulate_truncated(k,L,T,keep,d)
        (ok,bad)=(0,0)
        E0=[];F1=[]
        va=vt=F(0)
        for y in range(1<<f):
            e=any(all(not ev_aff(y,a) for a in R) for R in E)
            s=any(sum((mn&y)==mn for mn in z)%2 for z in F0)
            if e: E0.append(1|y<<1)
            if s: F1.append(1|y<<1)
            assert not e or holds(GE,y)
            assert not s or holds(GF,y)
            assert not (e or s) or holds(GU,y)
            u,v=true(y),ap(y)
            va+=v;vt+=u
            if not (e or s):
                ok+=1
                assert u==v,(i,d,y,u,v)
            else:
                bad+=1
        for rows,g in ((E0,GE),(F1,GF),(E0+F1,GU)):
            P=span(rows)
            assert all(holds(g,y)==(coord(P,1|y<<1) is not None) for y in range(1<<f))
        assert abs(va-vt)/(1<<f)<=error
        if i<8:
            v=[(1,0)]+[(0,0)]*((1<<n)-1)
            for g in J:
                v=dense_cliff(v,g)
            assert vt/(1<<f)==dense(n,v,G,O)
        stats[d]=tuple(a+b for a,b in zip(stats.get(d,(0,0)),(ok,bad)))
    assert sum(x[0] for x in stats.values())>=36
    print('PASS actual vs surrogate on 48 rank-three mixed circuits (good, exceptional):',stats)
def chain(m,d,flip=False):
    a=m+3; f=m-int(flip);n=a+f
    X=lambda i:(1<<i,0,0)
    Z=lambda i:(0,1<<i,0)
    S=[signed(Z(i),i==0) for i in range(a)]+[X(i) for i in range(a,n)]
    # Many genuine active rank-three reflections before the relay chain.
    G=[[q(i) for i in (0,m+1,m+2)] for _ in range(15) for q in (X,Z)]
    for j in range(1,m+1):
        z=Z(a+j-1-int(flip and j==m))
        G.append([Z(j-1),X(j),signed(z,flip and j==m)])
    O=Z(m)
    (k,c,nf,L,T),(GE,GF,GU,E,F0,err)=make(n,S,G,O,set(),d)
    assert f==nf and c==f and k==a
    assert cert(k,L,T)==(m,30)
    if m==4:
        v=[(int(x&((1<<a)-1)==1),0) for x in range(1<<n)]
        val=dense(n,v,G,O)
        assert val>=F(7,8)
    return mass(f,GE),mass(f,GF),mass(f,GU),err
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
    (k,c,f,L,T),(GE,GF,GU,E,F0,e)=make(9,S,G,O,set(),1)
    assert not f and mass(0,GF)==1 and e==2
    print('PASS all-drop attempt correctly declines regular full-H calibration')
if __name__=='__main__':
    random_test()
    p=chain(24,3)
    assert p==(F(1,16),F(0),F(1,16),F(1,8)),p
    q=chain(4,4)
    assert q==(F(0),F(1,16),F(1,16),F(1,8)),q
    u=chain(20,1,True)
    assert u==(F(0),F(0),F(0),F(0)),u
    print('PASS 30 rank-three gates in each chain:',p,q,u)
    regular()
