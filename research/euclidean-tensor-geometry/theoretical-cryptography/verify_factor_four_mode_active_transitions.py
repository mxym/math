#!/usr/bin/env python3
"""Exact weighted active inverse and arbitrary-parity excitation checks."""
from fractions import Fraction as Q
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")

ONE, ZERO = (Q(1), Q(0)), (Q(0), Q(0))


def cadd(z, w):
    return (z[0]+w[0], z[1]+w[1])


def cscale(z, f):
    return (z[0]*f, z[1]*f)


def cphase(z, i):
    x, y = z
    return ((x,y),(-y,x),(-x,-y),(y,-x))[i % 4]


def abs2(z):
    return z[0]**2 + z[1]**2


def add_at(v, y, z):
    v[y] = cadd(v.get(y, ZERO), z)


def majorana(a, x):
    j, r = divmod(a, 2)
    bit = (x >> j) & 1
    jw = (x & ((1 << j)-1)).bit_count() % 2
    return x ^ (1 << j), 2*jw + r*(1+2*bit)


def pair(a, c, x):
    y, p = majorana(c, x)
    z, q = majorana(a, y)
    return z, p+q


def spin(v, a, c, t, s):
    out = {}
    for x, z in v.items():
        y, phase = pair(a, c, x)
        add_at(out, x, cscale(z, t))
        add_at(out, y, cscale(cphase(z, phase), s))
    return {x:z for x,z in out.items() if z != ZERO}



from itertools import combinations, permutations
from collections import Counter, defaultdict
from math import comb

def mask(xs):
    return sum(1<<j for j in xs)


def act(I,x):
    p=0
    for a in reversed(I):
        x,q=majorana(a,x)
        p+=q
    return x,p%4


def stab(v,I):
    ans={}
    for x,z in v.items():
        y,p=act(I,x)
        add_at(ans,y,cphase(z,p))
    return ans


def inner(v,w):
    ans=ZERO
    for x,(a,b) in v.items():
        c,d=w.get(x,ZERO)
        ans=cadd(ans,(a*c+b*d,a*d-b*c))
    return ans


def ex(v,I):
    t=inner(v,stab(v,I))
    return cscale(t,1/inner(v,v)[0])


def cat(k):
    return {mask(j for l in range(k) if (x>>l)&1 for j in range(4*l,4*l+4)):ONE
            for x in range(1<<k)}



def B(v,I):
    return {x:cphase(z,len(I)//2) for x,z in stab(v,I).items()}


def expectation(v,I):
    z=inner(v,B(v,I))
    assert z[1]==0
    return z[0]/inner(v,v)[0]


def xi(I):
    a,b,c,d=I
    return (((a,b),(c,d),1),((a,c),(b,d),-1),((a,d),(b,c),1))


def pf(W,I):
    return sum(e*W[J]*W[L] for J,L,e in xi(I))


def linear(terms,v):
    out={}
    for I,w in terms:
        if not w:
            continue
        for x,z in (B(v,I) if I else v).items():
            add_at(out,x,cscale(z,w))
    return {x:z for x,z in out.items() if z!=ZERO}


def normal(W,I):
    yield I,Q(1)
    for J,L,e in xi(I):
        yield J,-e*W[L]
        yield L,-e*W[J]
    yield (),pf(W,I)


def plus(z,w):
    a,b=z
    c,d=w
    return (a*c-b*d,a*d+b*c)


def catloc(b,t,s,phase):
    return {0:(t,Q(0)),(1<<b)-1:cphase((s,Q(0)),phase)}


def locals_product(b,vs):
    out={0:ONE}
    for j,v in enumerate(vs):
        out={x+(y<<(b*j)):plus(a,z) for x,a in out.items() for y,z in v.items()}
    return out


def gram(m,n):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*n)] for row in m]


def components(mat):
    unseen=set(range(len(mat)))
    while unseen:
        H={min(unseen)}
        fresh=set(H)
        while fresh:
            fresh={j for i in fresh for j,a in enumerate(mat[i]) if a} - H
            H |= fresh
        yield sorted(H)
        unseen-=H



def zeros(n):
    return [[Q(0)]*n for _ in range(n)]


def identity(n):
    return [[Q(i==j) for j in range(n)] for i in range(n)]


def madd(A,B,c=1):
    return [[x+c*y for x,y in zip(r,s)] for r,s in zip(A,B)]


def f2(A):
    return sum(x*x for row in A for x in row)


def tr(A):
    return sum(row[j] for j,row in enumerate(A))


def exterior_map(A):
    pp=list(combinations(range(len(A)),2))
    return [[A[i][a]*A[j][b]-A[i][b]*A[j][a] for a,b in pp] for i,j in pp]


def alt_sign(z):
    return (-1)**sum(a>c for i,a in enumerate(z) for c in z[i+1:])


def qmat(T):
    pp=list(combinations(range(8),2))
    return [[alt_sign(I+J)*T.get(tuple(sorted(I+J)),0) if len(set(I+J))==4 else Q(0)
            for J in pp] for I in pp]


J=zeros(8)
for j in range(0,8,2):
    J[j][j+1]=-1
    J[j+1][j]=1
J2=exterior_map(J)
P=[[x/2 for x in row] for row in madd(identity(28),J2,-1)]
assert gram(P,P)==P and tr(P)==12
coords=list(combinations(range(8),4))
Tdiag={I:Q(1) for I in coords if I[0]%2==I[2]%2==0 and I[1]==I[0]+1 and I[3]==I[2]+1}
D=qmat(Tdiag)
assert gram(D,P)==gram(P,D)
assert gram(gram(D,D),P)==P

def local_T(t,s,phase):
    v=catloc(4,t,s,phase)
    W={I:expectation(v,I) for I in combinations(range(8),2)}
    T={I:expectation(v,I)-pf(W,I) for I in coords}
    return {I:x for I,x in T.items() if x}

catparams=[(Q(1),Q(0)),(Q(20,29),Q(21,29)),(Q(4,5),Q(3,5)),
           (Q(12,13),Q(5,13)),(Q(84,85),Q(13,85))]
catparams[1]=(Q(21,29),Q(20,29))
spectral=0
for t,s in catparams:
    for phase in range(4):
        T=local_T(t,s,phase)
        a=qmat(T)
        g=2*t*s
        if g:
            V=[[z/g for z in row] for row in madd(a,D,-g*g)]
            assert gram(P,V)==gram(V,P)==V
            assert gram(V,V)==[[4*x for x in row] for row in P]
        else:
            assert a==zeros(28)
        spectral+=1


def rot(R,i,j,a,b):
    ri,rj=R[i][:],R[j][:]
    R[i]=[a*x+b*y for x,y in zip(ri,rj)]
    R[j]=[a*y-b*x for x,y in zip(ri,rj)]


def crop(A,i,j):
    return [row[8*j:8*j+8] for row in A[8*i:8*i+8]]


def transpose(A):
    return [list(r) for r in zip(*A)]


def wedge4_move(Q0,a,c,t,s):
    out=defaultdict(Q)
    for I,z in Q0.items():
        ia,ic=a in I,c in I
        if ia==ic:
            out[I]+=z
            continue
        out[I]+=t*z
        old,new,k=(a,c,-s) if ia else (c,a,s)
        Y=tuple(new if x==old else x for x in I)
        out[tuple(sorted(Y))]+=alt_sign(Y)*k*z
    return {I:x for I,x in out.items() if x}

rng=Random(103563)
mass_tests=0
weighted=0
for k in (2,3,4):
    for trial in range(4):
        R=identity(8*k)
        plan=[]
        for _ in range(16):
            i,j=rng.sample(range(8*k),2)
            a,b=rng.choice([(Q(3,5),Q(4,5)),(Q(5,13),Q(12,13)),(Q(0),Q(1))])
            plan.append((i,j,a,b))
            rot(R,i,j,a,b)
        weights=[[Q(0)]*k for _ in range(k)]
        for j in range(k):
            mass=Q(0)
            for i in range(k):
                rr=crop(R,i,j)
                Z=gram(transpose(rr),rr)
                w=tr(Z)/8
                weights[i][j]=w
                v=tr(gram(P,exterior_map(Z)))
                assert v<=16*w*w and 12-v>=12*(1-w)
                mass+=v
                mass_tests+=1
            assert 12-mass>=4*(1-max(weights[i][j] for i in range(k)))
        assert all(sum(row)==1 for row in weights)
        assert all(sum(row[j] for row in weights)==1 for j in range(k))
        ca=[catparams[(trial+j)%len(catparams)] for j in range(k)]
        cd=[catparams[(trial+2*j+2)%len(catparams)] for j in range(k)]
        A={}
        Bc={}
        for j,((a,b),(c,d)) in enumerate(zip(ca,cd)):
            A.update({tuple(x+8*j for x in I):v for I,v in local_T(a,b,j+trial).items()})
            Bc.update({tuple(x+8*j for x in I):v for I,v in local_T(c,d,trial+j+1).items()})
        for args in plan:
            A=wedge4_move(A,*args)
        z2=sum((A.get(I,0)-Bc.get(I,0))**2 for I in A.keys()|Bc.keys())
        for arr,mat in ((ca,transpose(weights)),(cd,weights)):
            assert 6*z2>=4*sum((2*a*b)**2*(1-max(w)) for (a,b),w in zip(arr,mat))
        anti2=Q(0)
        gamma2=Q(0)
        for i,(u,v) in enumerate(cd):
            for j,(a,b) in enumerate(ca):
                Y=crop(R,i,j)
                A0=gram(Y,J)
                B0=gram(J,Y)
                delta=[[ (a*a-b*b)*x-(u*u-v*v)*y for x,y in zip(r,t)] for r,t in zip(A0,B0)]
                gamma2+=f2(delta)
                if b*b<Q(1,4) and v*v<Q(1,4):
                    Yanti=[[x/2 for x in row] for row in madd(Y,gram(J,gram(Y,J)))]
                    anti2+=f2(Yanti)
        assert anti2<=gamma2
        weighted+=1


def hopp(x,i,j):
    if not ((x>>j)&1):
        return -1,0
    y=x^(1<<j)
    if (y>>i)&1:
        return -1,0
    phase=(-1)**((x&((1<<j)-1)).bit_count()+ (y&((1<<i)-1)).bit_count())
    return y^(1<<i),phase


def psi_ref(j,refs):
    b,t,s,phase=refs[j]
    # Local coordinates x relabel actual occupations by xor with b.
    return {b:(t,Q(0)),b^15:cphase((s,Q(0)),phase)}


def ref_anchor(x,refs):
    vs=[]
    for j,(b,t,s,pp) in enumerate(refs):
        r=(x>>(4*j))&15
        if r==0:vs.append(psi_ref(j,refs))
        elif r==15:vs.append({b:cphase((-s,Q(0)),-pp),b^15:(t,Q(0))})
        else:vs.append({b^r:ONE})
    return locals_product(4,vs)


def conjugate(z):
    return z[0],-z[1]


def as_ref(w,refs):
    v=w
    for j,(b,t,s,phase) in enumerate(refs):
        nxt={}
        for x,z in v.items():
            y=((x>>(4*j))&15)^b
            target=(x & ~(15<<(4*j)))|(y<<(4*j))
            if not y:
                add_at(nxt,target,cscale(z,t))
                add_at(nxt,target^(15<<(4*j)),cphase(cscale(z,-s),phase))
            elif y==15:
                add_at(nxt,target^(15<<(4*j)),cphase(cscale(z,s),-phase))
                add_at(nxt,target,cscale(z,t))
            else:
                add_at(nxt,target,z)
        v={x:z for x,z in nxt.items() if z!=ZERO}
    return v


def npass(v,entries,mu):
    out={x:cscale(z,-mu) for x,z in v.items()}
    for i,j,c in entries:
        for x,z in v.items():
            y,sg=hopp(x,i,j)
            if sg:
                add_at(out,y,cscale(plus(c,z),sg))
    return {x:z for x,z in out.items() if z!=ZERO}


def nactive(v,entries,mu):
    out={x:cscale(z,-mu) for x,z in v.items()}
    for i,j,c in entries:
        for x,z in v.items():
            y,phase=pair(i,j,x)
            add_at(out,y,cscale(cphase(z,phase+1),c))
    return {x:z for x,z in out.items() if z!=ZERO}


def uv(j,v,kind,refs):
    base=refs[j][0]
    ans={}
    for x,z in psi_ref(j,refs).items():
        if kind=='c':
            y,p=majorana(v,x)
            add_at(ans,y^base,cphase(z,p))
        elif kind=='+':
            y,p=hopp(x,v,v)
            if not p:
                # Construct only one operator, not a number operator.
                y=x^(1<<v)
                add_at(ans,y^base,cscale(z,(-1)**((x&((1<<v)-1)).bit_count())))
        elif (x>>v)&1:
            add_at(ans,(x^(1<<v))^base,cscale(z,(-1)**((x&((1<<v)-1)).bit_count())))
    return {x:z for x,z in ans.items() if z!=ZERO}


def support(x,k):
    return [j for j in range(k) if (x>>(4*j))&15]


def jwp(x,j,i,refs):
    lo,hi=sorted((j,i))
    inter=sum(((x>>(4*l))&15).bit_count()%2 for l in range(lo+1,hi))
    background=sum(refs[l][0].bit_count() for l in range(lo,hi))
    return (-1)**(inter+background)


def swap_predict(x,entries,refs,active):
    out={}
    k=len(refs)
    for i,j,c in entries:
        q=8 if active else 4
        a,b=i//q,j//q
        if a==b:
            continue
        if active:
            C=(Q(0),c)
            types=[('c',a,b,i%q,j%q,C),('c',b,a,j%q,i%q,cscale(C,-1))]
        else:
            types=[('+',a,b,i%q,j%q,c),('-',b,a,j%q,i%q,cscale(c,-1))]
        for mode,to,fr,ii,jj,coef in types:
            S=(x>>(4*fr))&15
            if (x>>(4*to))&15 or not S:
                continue
            vfr=uv(fr,jj,mode,refs).get(S,ZERO)
            if vfr==ZERO:
                continue
            for r,vto in uv(to,ii,mode,refs).items():
                y=x^(S<<(4*fr))^(r<<(4*to))
                z=plus(plus(vto,conjugate(vfr)),coef)
                add_at(out,y,cscale(z,jwp(x,to,fr,refs)))
    return {y:z for y,z in out.items() if z!=ZERO}


swap_tests=0
sector_tests=0
for k in (2,3,4):
    refs=[(0 if j==0 else 1 if j%2 else 6, *catparams[(j+2)%len(catparams)], j%4)
          for j in range(k)]
    occ=[refs[0][2]**2]+[Q(1)]*(k-1)
    phi=ref_anchor(0,refs)
    for active in (False,True):
        n=(8 if active else 4)*k
        entries=[]
        if not active:
            for a in range(n):
                entries.append((a,a,(Q(rng.randrange(-4,5),9),Q(0))))
        for a,b in rng.sample(list(combinations(range(n),2)),min(32,3*n)):
            z=Q(rng.randrange(-5,6),17)
            if active:
                entries.append((a,b,z))
            else:
                val=(z,Q(rng.randrange(-5,6),13))
                entries.extend(((a,b,val),(b,a,conjugate(val))))
        fn=nactive if active else npass
        mean,im=inner(phi,fn(phi,entries,Q(0)))
        assert im==0
        if not active:
            cost=sum(occ[j//4]*abs2(z) for i,j,z in entries)
            hn=max(sum(abs(a)+abs(b) for i,j,(a,b) in entries if i==l) for l in range(n))
        else:
            cost=sum(z*z for i,j,z in entries)
        for q in range(0,min(3,k)+1):
            vec={}
            for A in combinations(range(k),q):
                for m in range(3):
                    x=sum(rng.randrange(1,16)<<(4*j) for j in A)
                    add_at(vec,x,(Q(rng.randrange(-3,4),11),Q(rng.randrange(-3,4),11)))
            combined={}
            for x,c in vec.items():
                Bx=as_ref(fn(ref_anchor(x,refs),entries,mean),refs)
                assert all(abs(len(support(y,k))-q)<=2 for y in Bx)
                swap={y:z for y,z in Bx.items() if len(support(y,k))==q and support(y,k)!=support(x,k)}
                assert swap==swap_predict(x,entries,refs,active)
                swap_tests+=len(swap)
                for y,z in Bx.items():
                    add_at(combined,y,plus(c,z))
            sumq=defaultdict(Q)
            for y,z in combined.items():
                sumq[len(support(y,k))]+=abs2(z)
            v2=sum(abs2(z) for z in vec.values())
            if active:
                assert sumq[q+2]<=128*comb(q+2,2)*cost*v2
                assert sumq[q+1]<=256*(q+1)**2*cost*v2
            else:
                assert sumq[q+2]<=2*comb(q+2,2)*cost*v2
                assert sumq[q+1]<=(q+1)*(32*cost+32*q*hn*hn)*v2
            sector_tests+=1
assert swap_tests>0
print("PASS anti-complex response",spectral)
print("PASS active block marginal and weighted inverse",mass_tests,weighted)
print("PASS generalized weighted passive and unweighted active sectors",sector_tests,swap_tests)
