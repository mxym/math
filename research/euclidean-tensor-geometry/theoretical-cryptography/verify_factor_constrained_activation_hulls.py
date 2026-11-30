"""Exact parity-constrained activation tests, including two pinned physical echoes."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode, not -O.")
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from random import Random
from verify_factor_terminal_cubic_blocks import affine, rank, ix, out, polar, sample_poly, gauss
from verify_factor_paired_activations import gram, greedy, subrank, pair, legal
from verify_factor_signed_role_contraction import residual, OLD, NEW

def odd(x):return x.bit_count()&1

def apply(cols,x):
    y=0
    for i in ix(x):y^=cols[i]
    return y

def independent(items):
    out=[]
    for x in items:
        if rank(out+[x])>len(out):out.append(x)
    return out

def space(b):
    x=[0]
    for v in b:x += [u^v for u in x]
    return x

def column_hull(K,h,d):
    mask=(1<<h)-1
    bases=[independent([(M>>(j*h))&mask for M in K]) for j in range(d)]
    U=[];V=[];off=0
    for j,b in enumerate(bases):U+=b;V+=[1<<j]*len(b)
    T=[0]*len(K)
    for j,B in enumerate(bases):
        rows=[sum(((v>>i)&1)<<k for k,v in enumerate(B)) for i in range(h)]
        for i,M in enumerate(K):
            a,s=affine(((r,(M>>(j*h+ii))&1) for ii,r in enumerate(rows)),len(B))
            assert not s and apply(B,a)==((M>>(j*h))&mask)
            T[i]^=a<<off
        off+=len(B)
    return U,V,independent(T),tuple(map(len,bases))

def matrix_hull(K,h,d):
    C=column_hull(K,h,d)
    KT=[sum(((M>>(j*h+i))&1)<<(i*d+j) for i in range(h) for j in range(d)) for M in K]
    U,V,T,rs=column_hull(KT,d,h)
    return (V,U,T,rs) if len(U)<len(C[0]) else C

def relations(T,n):
    _,H=affine(((x,0) for x in T),n)
    P=[]
    for i in range(n):
        x=sum(((v>>i)&1)<<j for j,v in enumerate(H))
        if rank([y for _,y in P]+[x])>len(P):P.append((i,x))
    P=[i for i,_ in P];assert len(P)==len(H)==n-len(T)
    Q=[i for i in range(n) if i not in P]
    t0,B=affine([(x,0) for x in H],n)
    assert t0==0 and len(B)==len(T)
    # Solve directly from specified nonpivot coordinates.
    lift=lambda y:affine([(x,0) for x in H]+[(1<<i,(y>>j)&1) for j,i in enumerate(Q)],n)[0]
    return H,P,Q,lift

def restrict_chart(C,V,I,P,d):
    _,Z=affine(((V[i],0) for i in P),d)
    V0=[sum(odd(v&w)<<j for j,w in enumerate(Z)) for v in V]
    I0=greedy(C,V0)
    assert not set(I0)&set(P)
    pivrank=rank(V[i] for i in P)
    seq=[]
    for i in I:
        if rank([V0[j] for j in seq]+[V0[i]])>len(seq):seq.append(i)
    J=tuple(seq[i] for i in greedy([[C[j][k] for k in seq] for j in seq],[V0[j] for j in seq]))
    assert legal(C,V0,J) and len(J)>=len(I)-2*pivrank
    return J,I0,pivrank

def qmatrix(q,d):
    return [sum(polar(q,1<<i,1<<j)<<j for j in range(d)) for i in range(d)]

def small():
    rng=Random(3821);filled=Counter();fibre_count=0
    for _ in range(180):
        h,d,n=rng.randrange(2,7),rng.randrange(2,6),rng.randrange(2,8)
        mat=[]
        U=[];V=[]
        for j in range(n):
            for _ in range(32):
                u=rng.randrange(1,1<<h);v=rng.randrange(1,1<<d)
                x=sum(u<<(h*i) for i in ix(v))
                if rank(mat+[x])>len(mat):
                    U.append(u);V.append(v);mat.append(x)
                    break
            else:break
        n=len(mat)
        D=independent(rng.getrandbits(n) for _ in range(rng.randrange(0,n+4)))
        H,P,Q,lift=relations(D,n);r=len(D)
        Tu=tuple(lift(y) for y in range(1<<r))
        assert set(Tu)==set(space(D)) and len(set(Tu))==1<<r
        q=sample_poly(h,rng);A=qmatrix(q,h);C=gram(A,U)
        I=greedy(C,V);J,I0,pv=restrict_chart(C,V,I,P,d)
        M=[rng.getrandbits(h) for _ in range(d)]
        q0=sample_poly(d,rng)
        Qs=[sample_poly(d,rng) for _ in range(n)]
        ls=[rng.getrandbits(h) for _ in range(n)]
        c=rng.getrandbits(h)
        qs=tuple(sum_poly for sum_poly in Qs)
        Pivs=independent(V[i] for i in P)
        zgroups={}
        for z in range(1<<d):
            b=sum(odd(z&a)<<i for i,a in enumerate(Pivs))
            zgroups.setdefault(b,[]).append(z)
        assert len(zgroups)==1<<pv
        signed=0
        for b,zz in zgroups.items():
            b0,zdirs=affine(((a,(b>>j)&1) for j,a in enumerate(Pivs)),d)
            assert {b0^z for z in space(zdirs)}==set(zz)
            hists={}
            for t in Tu:
                def ff(z):
                    a=c^apply(M,z)^apply(ls,t)
                    a^=apply(U,sum(1<<i for i in ix(t) if odd(V[i]&z)))
                    return out(q,a)^out(q0,z)^sum(out(qs[i],z) for i in ix(t))%2
                o=ff(b0);q1=[ff(b0^x) for x in zdirs]
                pr=rank([sum((ff(b0^x^y)^o^q1[i]^q1[j])<<j
                        for j,y in enumerate(zdirs)) for i,x in enumerate(zdirs)])
                ss=sum(1-2*ff(z) for z in zz)
                assert ss==0 or abs(ss)==1<<(len(zdirs)-pr//2)
                signed+=ss
                jmask=sum(1<<i for i in J)
                K=t&sum(1<<i for i in Q)&~jmask
                hist,ref=hists.setdefault(K,(Counter(),Counter()))
                hist[pr//2]+=1
                ref[subrank(C,[i for i in J if t>>i&1])//2]+=1
            for hist,ref in hists.values():
                for k in range(len(J)//2+1):
                    assert sum(v for j,v in hist.items() if j>=k)>=sum(v for j,v in ref.items() if j>=k)
                fibre_count+=1
        ans=F(signed,1<<(r+d))
        assert abs(ans)<=F(7,8)**(len(J)//2)<=F(7,8)**max(0,len(I)//2-pv)
        filled[len(P),pv]+=1
        # Explicit column hull and a second exact check of the span dimensions.
        KC=[apply(mat,x) for x in D]
        Uc,Vc,Tc,rr=column_hull(KC,h,d)
        assert len(Tc)==len(D) and sum(rr)==len(Uc)==len(Vc)
    assert any(pv<c for c,pv in filled) and any(pv>0 for c,pv in filled)
    return 180,fibre_count,len(filled)

# Fixed coordinate charts, selected without calling a black-box rank solver.
CHART={
 9:([3,5,7,12,14,16,20,26,28,29,35,37,41,43,48,49,50,55,56,57,64,66],
    [1,2,8,9,11,13,21,22,23,24,30,31,32,36,40,42,44,46,47,51,54,59,61,62,63,68]),
 12:([1,8,11,13,15,20,23,27,32,37,44,46,47,48,52,54,55,60,63,66,68,69,75,78,80,81],
     [0,3,6,9,10,12,16,19,21,24,25,26,28,34,35,36,38,43,45,49,50,57,58,59,61,70,71,72,73,76,77,79,82]),
 13:([0,6,7,9,12,18,19,21,25,26,28,29,37,40,41,42,48,52,57,64,70,71,73,76,82,85],
     [3,4,8,10,14,16,17,22,24,27,30,34,38,43,44,45,49,53,54,55,58,60,61,63,66,69,72,75,78,80,81,83])}
def chart(f,n,gamma,W,Z):
    m,d=len(W),len(Z)
    Y=sorted(set(range(n))-set(W)-set(Z))
    WM,ZM=sum(1<<i for i in W),sum(1<<i for i in Z)
    wi={b:i for i,b in enumerate(W)}
    zi={b:i for i,b in enumerate(Z)}
    data={j:[0]*d for j in Y}
    wquad={sum(1<<wi[j] for j in ix(t)) for t in f
                          if not t&~WM and t} # exclude constant
    for t in f:
        if t.bit_count()!=3:continue
        wt,zt=t&WM,t&ZM
        assert wt.bit_count()<=1
        assert (not wt and zt.bit_count()<=2) or (wt and zt.bit_count()<=1)
        if wt and zt:
            yn=next(ix(t^wt^zt)); w=wi[next(ix(wt))];z=zi[next(ix(zt))]
            data[yn][z]^=1<<w
    assert all(t.bit_count()<=2 for t in wquad)
    B=qmatrix(wquad,m)
    assert rank(B)==m
    Bi=[]
    for i in range(m):
        x,L=affine(((b,int(j==i)) for j,b in enumerate(B)),m)
        assert not L and all(odd(b&x)==int(j==i) for j,b in enumerate(B))
        Bi.append(x)
    g0=gauss(wquad)
    assert abs(g0)==F(1,1<<(m//2))
    mat=[sum(x<<(m*i) for i,x in enumerate(v)) for v in data.values()]
    U,V,T,rr=matrix_hull(mat,m,d);n1=len(U)
    C=gram(Bi,U)
    H,P,Q,lift=relations(T,n1)
    I=greedy(C,V);J,I0,pv=restrict_chart(C,V,I,P,d)
    return m,len(Y),d,gamma-m//2,len(T),n1,len(H),pv,len(I),len(J),len(I0),1 if g0>0 else -1

def actual():
    n,f,gamma=residual(9,OLD,0,6)
    n2,f2,gamma2=residual(12,NEW,1,6)
    one=chart(f,n,gamma,*CHART[9])
    two=chart(f2,n2,gamma2,*CHART[12])
    alt=chart(f2,n2,gamma2,*CHART[13])
    assert one==(22,21,26,19,20,22,2,2,22,20,20,1)
    assert two==(26,27,33,24,26,27,1,1,26,24,24,1)
    assert alt==(26,28,32,24,27,27,0,0,26,26,26,1)
    return one,two,alt

def regressions():
    # Equality in the lost-k bound with a hull generated by the actual coefficient columns.
    for k in [1,2,3,5,32]:
        for c in [0,k//2,k]:
            # tied activations t_odd=t_even plus a fixed shift at one endpoint
            # remove precisely the c pairs; each untouched pair averages to 7/8.
            gs=[F(sum(1-2*(t*((t^1)&b)*a) for t in range(2) for a in range(2) for b in range(2)),8)]*c
            us=[F(sum(1-2*(x*y*a*b) for x in range(2) for y in range(2) for a in range(2) for b in range(2)),16)]*(k-c)
            assert all(x==1 for x in gs) and all(x==F(7,8) for x in us)
            b=F(1)
            for x in gs+us:b*=x
            assert b==F(7,8)**(k-c)
    # No rank-one point in the original even-diagonal space, codimension one in the hull.
    for k in range(1,8):
        n=2*k
        C=[q for q in range(1<<n) if not odd(q)]
        assert all(q.bit_count()!=1 for q in C)
        ans=sum(F(1,1<<sum(((q>>(2*j))&3)==3 for j in range(k))) for q in C)/len(C)
        assert ans==F(7,8)**k+F(-1,8)**k
    return 15,7

if __name__=="__main__":
    print("rank-one hulls and conditioned exact rank tails:",small())
    print("actual echo charts:",actual())
    print("sharp/pure correlated activation checks:",regressions())
    print("parity constraints and rank-one hulls: exact PASS")
