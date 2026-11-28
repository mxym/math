#!/usr/bin/env python3
"""Exact checks for the Pauli return-walk certificate (standard library only)."""
from fractions import Fraction as Q
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

Z = (Q(0), Q(0))
ONE = (Q(1), Q(0))
ROOTS = (ONE, (Q(0), Q(1)), (Q(-1), Q(0)), (Q(0), Q(-1)))

def add(a, b):
    return (a[0]+b[0], a[1]+b[1])

def scale(a, x):
    return (a[0]*x, a[1]*x)

def mul(a, b):
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])

def indices(n, s):
    return [i for i in range(n) if s >> i & 1]

def countmask(edge):
    a,b = edge[:2]
    return (1<<a)|(1<<b)

def term(gates, s):
    x=z=u=0
    w=Q(1)
    for j in s:
        a,b,zz,sign,t = gates[j]
        xx=(1<<a)|(1<<b)
        u += (xx&zz).bit_count() + 2*sign + 1 + 2*(z&xx).bit_count()
        x ^= xx
        z ^= zz
        w *= t
    return Z if x else scale(ROOTS[u%4],w)

def poly(gates, k=None):
    m=len(gates)
    if k is None: k=m
    out=[Z]*(k+1)
    for j in range(min(k,m)+1):
        for s in combinations(range(m),j):
            out[j]=add(out[j],term(gates,s))
    return out

def state_amplitude(gates):
    f={0:ONE}
    for a,b,z,sign,t in reversed(gates): # rightmost factor acts first
        x=(1<<a)|(1<<b)
        phase=(x&z).bit_count()+2*sign+1
        nf=f.copy()
        for u,c in f.items():
            v=u^x
            d=scale(mul(c,ROOTS[(phase+2*(u&z).bit_count())%4]),t)
            nf[v]=add(nf.get(v,Z),d)
        f=nf
    return f[0]

def vec_sum(x):
    s=Z
    for y in x: s=add(s,y)
    return s

def components(gates,s):
    left=set(s)
    out=[]
    while left:
        C=[left.pop()]
        for e in C:
            for f in list(left):
                if countmask(gates[e])&countmask(gates[f]):
                    C.append(f);left.remove(f)
        out.append(sorted(C))
    return out

def factor(gates,s):
    w=ONE
    for C in components(gates,s): w=mul(w,term(gates,C))
    return w

def commutes_disjoint(gates):
    for e,f in combinations(gates,2):
        a,b=countmask(e),countmask(f)
        if not a&b and ((e[2]&b).bit_count()+(f[2]&a).bit_count())%2:
            return False
    return True

def phase_local(n, gates):
    prior={}
    m=len(gates)
    for i,j in combinations(range(m),2):
        a,b=countmask(gates[i]),countmask(gates[j])
        if a&b: continue
        row=sum(1<<(j*n+v) for v in indices(n,a)) | sum(1<<(i*n+v) for v in indices(n,b))
        rhs=(gates[i][2]&b).bit_count()%2
        while row:
            key=row.bit_length()
            if key not in prior:
                prior[key]=(row,rhs)
                break
            x,y=prior[key]
            row^=x;rhs^=y
        else:
            if rhs:return False
    return True

def exact_inverse(A):
    n=len(A)
    M=[[Q(a) for a in r]+[Q(i==j) for j in range(n)] for i,r in enumerate(A)]
    for i in range(n):
        j=next((j for j in range(i,n) if M[j][i]),None)
        if j is None:return None
        M[i],M[j]=M[j],M[i]
        h=1/M[i][i]
        M[i]=[u*h for u in M[i]]
        for j in range(n):
            if j==i or not M[j][i]:continue
            c=M[j][i]
            M[j]=[a-c*b for a,b in zip(M[j],M[i])]
    return [r[n:] for r in M]

def certificate(gates, R, alpha):
    arcs=[(a,b,abs(t)) for a,b,z,s,t in gates for a,b in ((a,b),(b,a))]
    T=[[(R/(1-alpha))*t if b==c and i^1!=j else Q(0)
        for j,(c,d,t) in enumerate(arcs)] for i,(a,b,t) in enumerate(arcs)]
    A=exact_inverse([[Q(i==j)-t for j,t in enumerate(row)] for i,row in enumerate(T)])
    if A is None or not all(sum(row)>0 for row in A):return False,T,None
    bounds={}
    for i,(a,b,t) in enumerate(arcs):
        bounds[a]=bounds.get(a,Q(0))+ (1-alpha)*(A[i][i]-1)/2
    return all(v<=alpha for v in bounds.values()),T,bounds

def weighted_even_bound(gates, R,alpha):
    ret={}
    m=len(gates)
    for s in range(1,1<<m):
        S=indices(m,s)
        if len(components(gates,S))!=1: continue
        xx=vv=0
        p=Q(1)
        for j in S:
            g=gates[j];x=countmask(g)
            xx^=x;vv|=x;p*=R*abs(g[4])
        if xx: continue
        p/= (1-alpha)**(vv.bit_count()-1)
        for v in indices(vv.bit_length(),vv): ret[v]=ret.get(v,Q(0))+p
    return ret

def log(p):
    out=[Z]
    for j in range(1,len(p)):
        v=scale(p[j],j)
        for i in range(1,j):
            v=add(v,scale(mul(p[j-i],out[i]),-i))
        out.append(scale(v,Q(1,j)))
    return out

def log_connected(gates,k):
    m=len(gates)
    cache={}
    ans=[Z]*(k+1)
    for i in range(1,min(k,m)+1):
        for C in combinations(range(m),i):
            if len(components(gates,C))>1:continue
            for s in range(1<<i):
                D=tuple(C[j] for j in indices(i,s))
                if D not in cache: cache[D]=log(poly([gates[j] for j in D],k))
                y=cache[D]
                a=(-1)**(i-s.bit_count())
                ans=[add(x,scale(xp,a)) for x,xp in zip(ans,y)]
    return ans

def ordered_gates(edges,rng,vals=None,local=True):
    seq=edges[:];rng.shuffle(seq)
    res=[]
    for i,(u,v) in enumerate(seq):
        z=(countmask((u,v))&rng.randrange(1<<(max(u,v)+1))) if local else 0
        res.append((u,v,z,rng.randrange(2),Q(1,9) if vals is None else vals[(u,v)]))
    return res


def exact_zero_nonlocal():
    # Phase check on every union of six cycles: a single remote Z per leaf.
    n=6
    head=[(0,1,0,0,Q(1,3))]
    mid=[(4*j+1,4*j+2,1,0,Q(1,3)) for j in range(1,n)]
    back=[(1,2,0,0,Q(1,3)),(2,3,0,0,Q(1,3)),(3,0,0,0,Q(1,3))]
    for j in range(1,n):
        a=4*j;back.extend([(a,a+1,0,0,Q(1,3)),(a+2,a+3,0,0,Q(1,3)),(a+3,a,0,0,Q(1,3))])
    G=head+mid+back
    assert not commutes_disjoint(G) and not phase_local(4*n,G)
    for s in range(1<<n):
        I=indices(n,s)
        S=[j for j,e in enumerate(G) if e[0]//4 in I]
        parity=(0 in I)*(len(I)-1)
        assert term(G,S)==scale(ONE,Q(1,3)**(4*len(I))*(-1)**parity)
    # Rational zero and exact certificate for the center and leaf loops.
    info=[]
    for q,g,alpha in [(Q(1,2),4,Q(1,5)),(Q(1,3),4,Q(1,10)),(Q(3,5),8,Q(1,10))]:
        R=Q(21,20)
        assert (R*q/(1-alpha))**g < alpha
        x=q**g; d=(1-x)/(1+x); y=Q(1); j=0
        while y>x: y*=d;j+=1
        assert 0<y/q**(g-1)<=q and (1-x)**j-y*(1+x)**j==0
        for last in [q,y/q**(g-1)]:
            C=[(i,(i+1)%g,0,0,q if i else -last) for i in range(g)]
            assert certificate(C,R,alpha)[0]
        info.append(j)
    # Stress the strict-continuity extension at a finite point: two
    # representative cycle weights and a small nonzero bridge weight.
    C=[(i,(i+1)%4,0,0,Q(1,3)) for i in range(4)]
    D=[(a+4,b+4,z,s,t) for a,b,z,s,t in C]
    B=[(1,5,0,0,Q(1,100))]
    assert certificate(C+D+B,Q(21,20),Q(1,10))[0]
    assert vec_sum(poly(C+D+B))==mul(vec_sum(poly(C)),vec_sum(poly(D)))
    return info

def main():
    R=Q(21,20);rng=Random(21867);no=0;nc=0
    alpha=Q(1,10)
    for t in range(90):
        n=4+t%4
        edges=[e for e in combinations(range(n),2) if rng.randrange(4)==0]
        edges=edges[:9]
        if t%4==0 and edges: edges.append(edges[-1])
        gates=ordered_gates(edges,rng)
        assert commutes_disjoint(gates)
        p=poly(gates)
        assert vec_sum(p)==state_amplitude(gates)
        for s in range(1<<len(gates)):
            S=indices(len(gates),s)
            assert factor(gates,S)==term(gates,S)
        if t%3==0:
            k=5
            assert log_connected(gates,k)==log(poly(gates,k))
            nc+=1
        ok,T,bounds=certificate(gates,R,alpha)
        assert bounds is not None
        actual=weighted_even_bound(gates,R,alpha)
        assert all(b<=bounds[v] for v,b in actual.items())
        if ok:no+=1
    # Disjoint triangle components. Earliest remote Z commutes with
    # neither of the two edges incident with its chosen remote bit, but
    # its crossed phase with an entire even component is trivial.
    E=[(0,1),(3,4),(1,2),(2,0),(4,5),(5,3)]
    base=[(a,b,0,0,Q(1,7)) for a,b in E]
    early=base[:];early[0]=(0,1,1<<3,0,Q(1,7))
    assert not commutes_disjoint(early) and phase_local(6,early)
    assert vec_sum(poly(early))==state_amplitude(early)
    assert factor(early,list(range(6)))==term(early,list(range(6)))
    assert log_connected(early,6)==log(poly(early,6))
    # Moving the special gate across just one of the remote incident edges
    # breaks the factorization; flip-incidence alone is insufficient.
    broken=[early[1],early[0],*early[2:]]
    assert not phase_local(6,broken)
    assert factor(broken,list(range(6)))!=term(broken,list(range(6)))
    # A 2-cycle from explicit parallel instances, not immediate reversal of
    # a single edge. Either orientation gives its product in the inverse.
    parallel=[(0,1,0,0,Q(1,5)),(0,1,0,0,Q(1,8))]
    ok,T,bounds=certificate(parallel,R,alpha)
    assert ok and bounds[0]==bounds[1]>0
    tiny=Q(7,6)**2*Q(1,5)*Q(1,8)
    assert bounds[0]==(1-alpha)*tiny/(1-tiny)
    assert vec_sum(poly(parallel))==state_amplitude(parallel)
    # Scope of the rational sufficient bounds in Section 4.
    q=Q(35,38)
    assert Q(19,40)*Q(3,4)*q**60/(1-q) < Q(1,20)
    assert Q(27,20)*Q(3,4)**10 < Q(1,10)
    assert 4*Q(7,6)**2/10 < 1
    edges=[(j,(j+1)%10) for j in range(10)]
    weights={e:(Q(2) if e[0]%2==0 else Q(1,20)) for e in edges}
    strong=ordered_gates(edges,rng,weights)
    ok,T,bounds=certificate(strong,R,alpha)
    assert ok and max(bounds.values())<alpha
    assert vec_sum(poly(strong))==state_amplitude(strong)
    # A failed resolvent bound need not be a genuine zero.
    triangle=[(i,(i+1)%3,0,0,Q(3,4)) for i in range(3)]
    ok,T,bounds=certificate(triangle,R,alpha)
    assert not ok and bounds is not None and vec_sum(poly(triangle))!=Z
    print("PASS",{"ordered_products":94,"certified_random":no,"connected_logs":nc+1,
          "parallel":True,"strong_matching":True,"nonlocal":True,"failed_cutoff":True,"zero_cycle_counts":exact_zero_nonlocal()})

if __name__=="__main__":
    main()
