"""Exact finite checks for shift-entropy and phase-blind Pauli recovery."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import isqrt
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")

Z=(0,0)
def add(a,b): return a[0]+b[0],a[1]+b[1]
def mul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a): return a[0],-a[1]
def sc(a,n): return a[0]*n,a[1]*n
def par(a): return -1 if a.bit_count()%2 else 1
def phase(k): return ((1,0),(0,1),(-1,0),(0,-1))[k%4]
def gs(items):
    v=Z
    for u in items: v=add(v,u)
    return v
def ac(P,Q):
    x,z=P;u,v=Q
    return ((x&v)^(z&u)).bit_count()%2
def expect(dr,x,z):
    u=gs(sc(v,par(a&z)) for (a,b),v in dr.items() if a^b==x)
    re,im=mul(u,phase((x&z).bit_count()))
    assert im==0
    return re
def density(vecs):
    dr=defaultdict(lambda:Z)
    for V in vecs:
        for (a,u),(b,v) in product(V.items(),repeat=2):
            dr[a,b]=add(dr[a,b],mul(u,conj(v)))
    return {p:z for p,z in dr.items() if z!=Z}

def basis(xs):
    res=[]; piv={}
    for x in xs:
        y=x
        while y:
            j=y.bit_length()-1
            if j not in piv:
                piv[j]=y
                res.append(x)
                break
            y^=piv[j]
    return res
def span(xs):
    S={0}
    for x in xs: S|={y^x for y in S}
    return S

def extract(dr,n):
    A={a:v[0] for (a,b),v in dr.items() if a==b and v[0]}
    tr=sum(A.values()); M=len(A)
    scales=400*M
    cand=[]
    for x in sorted({a^b for a in A for b in A}):
        s=sum(isqrt(scales*scales*w*A[a^x]) for a,w in A.items() if a^x in A)
        # Lower estimate differs by <1/400 even for trace one.
        if F(s,scales*tr)>=F(18,25): cand.append(x)
    B=basis(cand); h=len(B)
    assert (1<<(2*h))<=M**4
    B=basis(B+[1<<j for j in range(n)])
    cb=[0]
    for b in B: cb+=[a^b for a in cb]
    inv={v:k for k,v in enumerate(cb)}
    hi=1<<h
    diag=defaultdict(dict)
    for (a,b),z in dr.items():
        a=inv[a];b=inv[b]
        if a>>h==b>>h: diag[a>>h][a%hi,b%hi]=z
    EB={}
    for x,z in product(range(hi),repeat=2):
        EB[x,z]=sum(abs(expect(block,x,z)) for block in diag.values())
    H={P for P,v in EB.items() if F(v,tr)>=F(18,25)}
    for P,Q in product(H,repeat=2):
        assert not ac(P,Q)
    ext=span([x*hi+z for x,z in H])
    total=covered=anti=0
    for x,z in product(range(1<<n),repeat=2):
        pa=abs(expect(dr,x,z))
        x0=inv[x]
        if x0<hi:
            z0=sum(((B[j]&z).bit_count()%2)<<j for j in range(h))
            assert pa<=EB[x0,z0]
            for P in H:
                if ac(P,(x0,z0)):
                    assert EB[P]**2+EB[x0,z0]**2<=tr*tr
                    anti+=1
        if F(pa,tr)>F(29,40):
            assert x0<hi
            assert (x0,z0) in H and x0*hi+z0 in ext
            covered+=1
        total+=1
    return total,covered,anti,h,H,EB

def random_density(rng,n):
    Q=1<<n
    labels=rng.sample(range(Q),rng.randrange(1,min(Q,12)+1))
    Vs=[]
    for _ in range(rng.randrange(1,4)):
        Vs.append({a:(rng.randrange(-4,5),rng.randrange(-4,5)) for a in labels})
    if not any(any(z!=Z for z in V.values()) for V in Vs):
        Vs.append({labels[0]:(1,0)})
    return density(Vs)

def hidden_density(rng,n):
    # Internal graph-like X/Y phases with external Z signs, plus small
    # coherent off-code perturbations in a nontrivial linear coordinate frame.
    Q=1<<n
    h=rng.randint(1,min(2,n-1)); H=1<<h
    perm=list(range(n))
    rng.shuffle(perm)
    B=[1<<j for j in perm]
    for _ in range(15):
        i,j=rng.sample(range(n),2)
        B[i]^=B[j]
    cb=[0]
    for v in B:cb+=[a^v for a in cb]
    Vs=[]
    for _ in range(rng.randrange(1,4)):
        A={}
        for y in rng.sample(range(Q//H),rng.randrange(1,min(4,Q//H)+1)):
            coeff=(1000*rng.randrange(1,4),1000*rng.randrange(-2,3))
            for a in range(H):
                p=(a&1)+2*(((a&y).bit_count()+int(a==3))%2)
                A[cb[y*H+a]]=mul(coeff,phase(p))
        v=rng.randrange(Q); A[v]=add(A.get(v,Z),(3,2))
        Vs.append(A)
    return density(Vs)

def phase_cancellation():
    # External labels 0,e1,e2,e3 have no shift affinity above 1/2.
    # On half their weights the X expectation is +1, on the rest -1.
    vecs=[]
    for y in (0,1,2,4):
        v=par(y&3)
        vecs.append({2*y:(1,0),2*y+1:(v,0)})
    dr=density(vecs)
    t,c,a,h,H,E=extract(dr,4)
    assert h==1 and expect(dr,1,0)==0
    assert expect(dr,1,6)==8 and E[1,0]==8 and (1,0) in H
    return t,c,a

def trig(m):
    return F(m*m-1,m*m+1),F(2*m,m*m+1)
def norms(rng):
    q=F(359,1000)
    assert F(177,125)**2>2
    assert F(177,125)/4+F(1,200)==q
    assert 1-2*q*q>F(29,40)
    for _ in range(340):
        uc,us=trig(rng.randrange(2,90))
        vc,vs=trig(rng.randrange(2,90))
        fac=F(rng.randrange(10),9)
        error=(uc-fac*vc)**2+(us-fac*vs)**2
        sine=1-(uc*vc+us*vs)**2
        assert sine<=error
        excess=vs*vs-us*us-error
        assert excess<=0 or excess*excess<=4*us*us*error
    # The two-qubit strict instance from the proof.
    s0=trig(256)[1]
    assert F(1,40000)<6*s0*s0<F(1,16)
    assert all(trig(8*2**j)[1]<2*trig(8*2**(j+1))[1] for j in range(5))
    return 340

def main():
    r=Random(213016)
    sums=list(phase_cancellation()); rs=[]
    for n in (2,3,4,5,6):
        for kind,reps in ((random_density,7),(hidden_density,5)):
            for _ in range(reps):
                t,c,a,h,_,_=extract(kind(r,n),n)
                sums=[j+i for j,i in zip(sums,(t,c,a))]
                rs.append(h)
    assert len(rs)==60 and max(rs)>=3 and all(sums)
    print("PASS",len(rs)+1,"mixed/pure sparse densities;",sums,
          "physical Pauli, strong, anti-pair tests;",norms(r),
          "normalization identities; max shift rank",max(rs))
if __name__=="__main__":
    main()
