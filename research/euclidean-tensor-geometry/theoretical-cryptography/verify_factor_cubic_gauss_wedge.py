"""Exact sparse-principal and component checks; use normal Python."""
if not __debug__:
    raise RuntimeError('Run without -O')

from verify_factor_signed_role_contraction import residual, OLD, NEW, indices
from collections import Counter
from random import Random
from fractions import Fraction
from itertools import combinations

def idx(p):
    while p:
        z=p&-p; yield z.bit_length()-1; p^=z

def solve_setup(vec):
    e={}
    for i,p in enumerate(vec):
        t=1<<i
        while p and p.bit_length() in e:
            a,b=e[p.bit_length()];p,t=p^a,t^b
        if p:e[p.bit_length()]=(p,t)
    def solve(p):
        t=0
        while p:
            q=e.get(p.bit_length())
            if q is None:return None
            p,t=p^q[0],t^q[1]
        return t
    return len(e),solve

def rank2_find(n,f):
    c=[p for p in f if p.bit_count()==3]
    edges=sorted({pair for p in c for pair in combinations(idx(p),2)})
    E={p:i for i,p in enumerate(edges)}
    em=[0]*n
    for p in c:
        for i in idx(p):
            em[i]^=1<<E[tuple(idx(p^(1<<i)))]
    s,sln=solve_setup(em)
    G=[0]*n
    for u,v in edges:
        G[u]|=1<<v
        G[v]|=1<<u
    answer={}
    def submask(a):
        b=a
        while True:
            yield b
            if not b:break
            b=(b-1)&a
    for u,v in edges:
        for a in submask(G[u]^(1<<v)):
            for b in submask(G[v]^(1<<u)):
                R=a|1<<v;S=b|1<<u
                mask=0;bad=False
                for i in idx(R|S):
                    row= (S if R>>i&1 else 0)^(R if S>>i&1 else 0)
                    if row&~G[i]:bad=True;break
                    for j in idx(row&~((1<<(i+1))-1)):
                        mask|=1<<E[i,j]
                if bad or mask in answer:continue
                x=sln(mask)
                if x is not None:answer[mask]=(x,R,S)
    return s,answer

def diff(F,a):
    out=set()
    for p in F:
        d=p&a
        t=d
        while t:
            out.symmetric_difference_update({p^t})
            t=(t-1)&d
    return out

def restrict(F,l,b):
    z=l&-l
    hi=[1<<i for i in idx(l^z)]+([0] if b else [])
    R={p for p in F if not p&z}
    for p in F:
        if p&z:
            for q in hi:R.symmetric_difference_update({(p^z)|q})
    return R


def full_kernel(n,f,a):
    aphase=diff(f,a)
    c=[p for p in f if p.bit_count()==3]
    omega=[p for p in aphase if p.bit_count()==2]
    init=[[] for _ in range(n)]
    for p in c:
        for i in idx(p):init[i].append(p^(1<<i))
    base={}
    out=[]
    for i in range(n):
        v=set()
        e=1<<i
        for p in omega:
            if p&e:v.symmetric_difference_update({p^e})
            for q in init[i]:
                if not p&q:v.symmetric_difference_update({p|q})
        y=e
        while v and max(v) in base:
            q,z=base[max(v)];v^=q;y^=z
        if v:base[max(v)]=(v,y)
        else:
            out.append((y, sum((p&y)==p for p in aphase if p)&1))
    return out

from itertools import product
from functools import lru_cache
def rank4_find(n,f):
    c=[p for p in f if p.bit_count()==3]
    edges=sorted({pair for p in c for pair in combinations(idx(p),2)})
    E={p:i for i,p in enumerate(edges)}
    em=[0]*n
    for p in c:
        for i in idx(p):
            em[i]^=1<<E[tuple(idx(p^(1<<i)))]
    s,sln=solve_setup(em)
    G=[0]*n
    for u,v in edges:
        G[u]|=1<<v; G[v]|=1<<u
    anchors=sorted({tuple(sorted(a+b)) for a,b in combinations(edges,2) if len(set(a+b))==4})
    def submask(a):
        b=a
        while True:
            yield b
            if not b:break
            b=(b-1)&a
    @lru_cache(maxsize=None)
    def irows(F):
        B=[0]*4
        for i,j in F:B[i]|=1<<j;B[j]|=1<<i
        cols=[0]*16
        inv=[None]*16
        for v in range(16):
            w=sum((((v&a).bit_count()&1)<<i) for i,a in enumerate(B))
            if inv[w] is not None:return None
            inv[w]=v
        return B,inv
    ans={}
    seen=set()
    for S in anchors:
        inps=tuple((i,j) for i,j in combinations(range(4),2) if (S[i],S[j]) in E)
        maskS=sum(1<<u for u in S)
        outside=[list(submask(G[u]&~maskS)) for u in S]
        for choose in range(1<<len(inps)):
            F=tuple(inps[i] for i in idx(choose))
            G1=irows(F)
            if G1 is None:continue
            B,iv=G1
            cx0=[0]*n
            for j,u in enumerate(S):cx0[u]=B[j]
            for T in product(*outside):
                C=cx0[:]
                for i,v in enumerate(T):
                    for j in idx(v):C[j]|=1<<i
                rows=[(j,w,iv[w]) for j,w in enumerate(C) if w]
                edg=0;fail=False
                for i,(x,z,w) in enumerate(rows):
                    for y,z1,w1 in rows[i+1:]:
                        if (w&z1).bit_count()&1:
                            h=E.get((x,y))
                            if h is None:
                                fail=True;break
                            edg|=1<<h
                    if fail:break
                if fail or edg in seen:continue
                seen.add(edg)
                a=sln(edg)
                if a is not None:ans[edg]=a
    return s,ans,len(anchors),len(seen)

def low_components(n,f,cap=20):
    G=[0]*n
    cube=[p for p in f if p.bit_count()==3]
    for p in cube:
        for u in idx(p):G[u]|=p^(1<<u)
    U=(1<<n)-1
    cs2=[];d4=[]
    while U:
        V=U&-U
        q=V
        while q:
            t=q&-q;q^=t
            u=t.bit_length()-1
            b=G[u]&~V
            q|=b;V|=b
        U^=V
        ii=list(idx(V));m=len(ii);I={v:i for i,v in enumerate(ii)}
        if m>cap: raise ValueError(("component too large",m))
        H=[[] for j in range(m)]
        for p in cube:
            if p&V:
                assert not p&~V
                for i in idx(p):
                    x,y=(I[t] for t in idx(p^(1<<i)))
                    H[I[i]].append((x,1<<y));H[I[i]].append((y,1<<x))
        rows=[0]*m
        F2=[]
        a=0
        for step in range(1,1<<m):
            b=(step&-step).bit_length()-1
            a^=1<<ii[b]
            for u,v in H[b]:rows[u]^=v
            E={};rr=0
            for x in rows:
                while x and x.bit_length() in E:x^=E[x.bit_length()]
                if x:
                    E[x.bit_length()]=x;rr+=1
                    if rr>4:break
            assert rr
            if rr==2:F2.append(a)
            elif rr==4:d4.append(a)
        cs2.append(F2)
    for x,y in combinations(cs2,2):
        d4.extend(a^b for a in x for b in y)
    return [a for x in cs2 for a in x],d4

def one_reduce(n,f,a,b):
    piv=next((1<<i|1<<j for i,j in combinations(range(n),2)
               if (bit(a,i)*bit(b,j))^(bit(a,j)*bit(b,i))),None)
    assert piv is not None
    va={m for m in diff(f,a) if not m&piv}
    vb={m for m in diff(f,b) if not m&piv}
    g={m for m in f if not m&piv}
    for p in va:
        for q in vb:g.symmetric_difference_update({p|q})
    assert all(t.bit_count()<=3 for t in g)
    co={i:j for j,i in enumerate(i for i in range(n) if not (1<<i&piv))}
    return {sum(1<<co[i] for i in idx(m)) for m in g},piv

def bit(z,i):return (z>>i)&1


def spans(n,f,directions):
    out=set()
    h=Counter()
    for a in directions:
        F=full_kernel(n,f,a)
        if not any(c for x,c in F):continue
        h[len(F)]+=1
        assert len(F)<12
        opts=[(0,0)]
        for x,c in F:opts += [(y^x,d^c) for y,d in opts]
        for b,d in opts:
            if d:out.add(tuple(sorted((a,b,a^b))))
    return out,h

def polval(F,x):
    return sum((m&x)==m for m in F)&1

def mobius(f,n):
    g=f[:]
    for i in range(n):
        bit=1<<i
        for u in range(1<<n):
            if u&bit:g[u]^=g[u^bit]
    return {u for u,v in enumerate(g) if v}

def brute_spans(n,f):
    t=[polval(f,x) for x in range(1<<n)]
    out=set()
    for a in range(1,1<<n):
        for b in range(a+1,1<<n):
            if b>a^b: continue # only one ordered basis per plane here
            if not all(t[x]^t[x^a]^t[x^b]^t[x^a^b] for x in range(1<<n)):
                continue
            piv=next((1<<i|1<<j for i,j in combinations(range(n),2)
                      if (bit(a,i)*bit(b,j))^(bit(a,j)*bit(b,i))),None)
            Z=list(idx(((1<<n)-1)^piv))
            fs=[t[z]^((t[z]^t[z^a])*(t[z]^t[z^b])) for k in range(1<<(n-2))
                for z in [sum(1<<i for j,i in enumerate(Z) if k>>j&1)]]
            g=mobius(fs,n-2)
            assert sum(1-2*q for q in t)==2*sum(1-2*q for q in fs)
            if all(m.bit_count()<=3 for m in g):
                assert g==one_reduce(n,f,a,b)[0]
                out.add(tuple(sorted((a,b,a^b))))
    return out

def small():
    rng=Random(377)
    c=0
    for j in range(85):
        n=3+j%4
        F={s for s in range(1<<n) if s.bit_count()<=3 and rng.randrange(3)==0}
        r2,d2=rank2_find(n,F)
        if r2!=n:continue
        r4,d4,*_=rank4_find(n,F)
        assert r4==n
        assert set(low_components(n,F)[0])=={v[0] for v in d2.values()}
        assert set(low_components(n,F)[1])==set(d4.values())
        A,h=spans(n,F,[v[0] for v in d2.values()]+list(d4.values()))
        assert A==brute_spans(n,F)
        c+=1
    assert c>=35
    # Simultaneous blocks which are not coordinate subsets: exact entire fibres.
    for j in range(12):
        r=1+j%2;m=2*r+1;n=3*m
        F={7<<(3*i) for i in range(m)}
        F|={(1<<(6*i))|(1<<(6*i+3)) for i in range(r)}
        extra=1<<(6*r)
        W=[(1<<(3*i)) | (extra if rng.randrange(2) else 0) for i in range(2*r)]
        if extra not in [w&extra for w in W]:W[0]|=extra
        xs=[0]
        for w in W:xs += [q^w for q in xs]
        J=tuple(i for i in range(n) if i not in {3*j for j in range(2*r)})
        zz=[0]
        for j in J:zz += [q^(1<<j) for q in zz]
        ds=[sum(1-2*polval(F,z^w) for w in xs) for z in zz]
        assert set(abs(c) for c in ds)=={1<<r}
        G=mobius([c<0 for c in ds],n-2*r)
        assert max(t.bit_count() for t in G)==4
    print("PASS",c,"small complete pair replays and 12 noncoordinate simultaneous blocks")

def run():
    from verify_factor_signed_role_contraction import minfill, contract
    from verify_factor_regular_echo_stress import exact_radical
    for wires,M,source,expected in ((9,OLD,0,(171,13890,6)),
                                     (12,NEW,1,(204,20049,0))):
        n,f,e=residual(wires,M,source,6)
        r,d2=rank2_find(n,f)
        r1,d4,*_=rank4_find(n,f)
        assert r==r1==n
        cs2,cs4=low_components(n,f)
        assert set(cs2)=={v[0] for v in d2.values()} and set(cs4)==set(d4.values())
        c0=Counter()
        for a,R,S in d2.values():
            g=diff(f,a)
            for u in (R,S,R^S):
                assert (u&a).bit_count()%2==0
                for b in (0,1):
                    z=restrict(g,u,b)
                    assert z not in (set(),{0})
            c0[a.bit_count()]+=1
        pairs,h=spans(n,f,cs2+cs4)
        assert (len(cs2),len(cs4),len(pairs))==expected
        assert h==(Counter({3:9}) if wires==9 else Counter())
        print("PASS",wires,"wire complete fixed residual",expected,"rank-two widths",sorted(c0.items()))
        if not pairs:continue
        group=[([30,42],[29,43],88,145,10107,11),
               ([30,42],[29,30,43],98,136,8986,11),
               ([29,30,42],[29,43],98,136,8986,11),
               ([29,30,42],[30,43],108,127,7902,12),
               ([29,42],[30,43],102,127,7919,12),
               ([29,42],[29,30,43],108,127,7902,12)]
        done=set()
        for A,B,size,c2,c4,width in group:
            a,b=[sum(1<<i for i in T) for T in (A,B)]
            child=tuple(sorted((a,b,a^b)))
            assert child in pairs and child not in done
            done.add(child)
            u,piv=one_reduce(n,f,a,b)
            assert list(idx(piv))==[29,30]
            k,v,s,d=exact_radical(n-2,u)
            assert (k,s,d,len(v))==(67,0,0,size) and v==u
            ds2,ds4=low_components(k,v)
            assert (len(ds2),len(ds4))==(c2,c4)
            S,stats=spans(k,v,ds2+ds4)
            assert not S and not stats
            order,w=minfill(v,[],range(k))
            assert w==width
            signed,actual_w=contract(v,[],order,True)
            assert actual_w==w and signed==111031615488
            assert Fraction(signed,1<<(k-(e-1)))==Fraction(3309,8192)
        assert done==pairs
        print("PASS all six one-step cubic gauges replay physical beta=3309/8192; none has a second pair")

if __name__=="__main__":
    small()
    run()
