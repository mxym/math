#!/usr/bin/env python3
"""Exact support-span, quadratic rank, and cubic frame checks."""
from fractions import Fraction as F
from itertools import product, combinations
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O.")

def bit(a,b): return (a&b).bit_count()&1
def xx(L):
    p=0
    for a in L: p^=a
    return p
def sign(a): return 1-2*(a&1)
def gc(a): return a[0],-a[1]
def gp(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def ga(a,b): return a[0]+b[0],a[1]+b[1]
def gs(a,s): return a[0]*s,a[1]*s
def gn(a): return a[0]**2+a[1]**2
def sm(L):
    z=(0,0)
    for a in L: z=ga(z,a)
    return z
def pr(L):
    z=(1,0)
    for a in L: z=gp(z,a)
    return z
def pol(q,z): return sum((z&a)==a for a in q)&1
def anf2(f,n):
    c=f(0)
    q=[0] if c else []
    l=[f(1<<i)^c for i in range(n)]
    q += [1<<i for i in range(n) if l[i]]
    q += [1<<i|1<<j for i in range(n) for j in range(i)
          if f(1<<i|1<<j)^l[i]^l[j]^c]
    return q

def basis(A):
    p={}; ss=[]
    for x in A:
        u=x
        while u:
            i=u.bit_length()-1
            if i not in p:
                p[i]=u;ss.append(x);break
            u^=p[i]
    return ss
def rank(A): return len(basis(A))

def restate(tables,ds,q):
    T=[];orig=0;vec=[];left=0
    for A,d in zip(tables,ds):
        if not A: return None
        o=next(iter(A))
        B=basis(u^o for u in A)
        R={o^xx(v for j,v in enumerate(B) if z>>j&1):z for z in range(1<<len(B))}
        K={R[u]:w for u,w in A.items()}
        assert 0 in K and all(1<<i in K for i in range(len(B)))
        T.append((len(B),K))
        orig|=o<<left;vec.extend(v<<left for v in B);left+=d
    def phase(z):
        return pol(q,orig^xx(v for j,v in enumerate(vec) if z>>j&1))
    return T,anf2(phase,len(vec))

def cuts(T,q):
    d=sum(k for k,A in T)
    G=[0]*d
    for a in q:
        if a.bit_count()==2:
            i=a.bit_length()-1;j=(a^1<<i).bit_length()-1
            G[i]^=1<<j;G[j]^=1<<i
    bounds=[];b=0;full=(1<<d)-1
    for k,A in T[:-1]:
        b+=k
        M=full^((1<<b)-1)
        bounds.append(rank(a&M for a in G[:b]))
    return G,bounds

def dynamic(T,q):
    G,bounds=cuts(T,q)
    full=(1<<len(G))-1
    S={0:(sign(pol(q,0)),0)}
    left=0
    for k,A in T:
        B=((1<<k)-1)<<left
        tail=full^((1<<(left+k))-1)
        N={}
        opts=[]
        for a,w in A.items():
            u=a<<left
            ph=sign(pol(q,u)^pol(q,0))
            l=xx(G[i] for i in range(left,left+k) if u>>i&1)&tail
            opts.append((u,gs(w,ph),l))
        for e,z in S.items():
            for u,w,l in opts:
                k1=(e&tail)^l
                N[k1]=ga(N.get(k1,(0,0)),gs(gp(z,w),sign(bit(e,u))))
        S=N;left+=k
    assert set(S)=={0}
    return S[0],bounds

def direct(T,q):
    cc=[d for d,A in T]
    st=[sum(cc[:i]) for i in range(len(cc))]
    return sm(gs(pr(T[j][1][x] for j,x in enumerate(xs)),
                 sign(pol(q,xx(x<<st[j] for j,x in enumerate(xs)))))
              for xs in product(*(list(A) for d,A in T)))

def samples():
    r=Random(362)
    phases=[(1,0),(-1,0),(0,1),(0,-1),(F(3,5),F(4,5))]
    for _ in range(90):
        b=r.randrange(2,7);ds=[r.randrange(1,3) for _ in range(b)]
        n=sum(ds)
        W=[a for a in range(1<<n) if a.bit_count()<=2]
        q=r.sample(W,r.randrange(min(28,len(W))+1))
        T=[]
        for d in ds:
            P=r.sample(range(1<<d),r.randrange(1,(1<<d)+1))
            vals=[r.randrange(1,5) for _ in P]
            t=sum(vals)
            T.append({a:gs(r.choice(phases),F(x,t*r.randrange(1,3))) for a,x in zip(P,vals)})
        # The varying shrink factors keep L1 <= 1 and p_min >= 1/32.
        lam=F(1,32)
        W,Q=restate(T,ds,q)
        exact,RR=dynamic(W,Q)
        assert exact==direct(list(zip(ds,T)),q)
        d=max(k for k,A in W)
        if d:
            for R in RR:
                assert gn(exact)<=(1-2*lam**2)**((R+d*d-1)//(d*d))
    r=120;p=F(3,10);eps=F(1,10000)
    q=[1<<i|1<<(i+r) for i in range(r)]
    R=max(cuts([(1,{}) for i in range(2*r)],q)[1])
    assert R==r
    true=(1-2*p*p)**r
    assert true**2<=(1-2*p*p)**r<eps**2
    p=F(1,r)
    assert (1-2*p*p)**r>F(49,50)
    print("PASS 90 arbitrary support-span DP cases; rank-120 zero certificate and weak-floor stress")

def cube_poly(n,r):
    L=[0]+[1<<i for i in range(n)]
    L += [sum(1<<j for j in vv) for d in (2,3) for vv in combinations(range(n),d)]
    return r.sample(L,r.randrange(len(L)+1))
def frame(n,r):
    a=[1<<i for i in range(n)]
    for _ in range(20):
        i,j=r.sample(range(n),2)
        a[j]^=a[i]
    z=r.randrange(1<<n)
    p=[z^xx(a[i] for i in range(n) if x>>i&1) for x in range(1<<n)]
    q=cube_poly(n,r)
    s=[sign(pol(q,x)) for x in range(1<<n)]
    inv=[p.index(y) for y in range(1<<n)]
    return p,s,inv

def frame_push(v,Fx,rev=False):
    p,s,t=Fx
    return [gs(v[p[y]],s[y]) if rev else gs(v[t[y]],s[t[y]])
            for y in range(len(v))]
def pshift(v,a,b):
    return [gs(v[z^a],sign(bit(b,z^a))) for z in range(len(v))]
def make_w(n,ds,r):
    T=[];V=[]
    for d in ds:
        z=[(r.randrange(-2,3),r.randrange(-2,3)) if r.randrange(4) else (0,0)
           for u in range(1<<d)]
        if not any(map(gn,z)): z[0]=(1,0)
        T.append(z)
    for x in range(1<<n):
        j=0;z=(1,0)
        for d,A in zip(ds,T):
            z=gp(z,A[x>>j&((1<<d)-1)]);j+=d
        V.append(z)
    return T,V
def term(n,F0,F1,L,R,a,b):
    # H numerator is X+Z, one Pauli factor L on the left, one R on right.
    p,s,t=F0; pp,ss,tt=F1
    sh=None; v=[]
    for x in range(1<<n):
        y=p[x];z=s[x]
        y0=y^R[0];z*=sign(bit(y,R[1]))
        y1=tt[y0];z*=ss[y1]
        y2=y1^a; z*=sign(bit(y1,b))
        y3=pp[y2];z*=ss[y2]
        y4=y3^L[0];z*=sign(bit(y3,L[1]))
        y5=t[y4];z*=s[y5]
        if sh is None: sh=x^y5
        assert sh==x^y5
        v.append(int(z==-1))
    q=anf2(v.__getitem__,n)
    assert v==[pol(q,x) for x in range(1<<n)]
    return sh,q

def framed():
    r=Random(36249)
    for it in range(48):
        n=6;ds=[2,1,1,2];G,V=make_w(n,ds,r)
        F0,F1=frame(n,r),frame(n,r)
        q=r.randrange(n);a,b=r.randrange(1<<n),r.randrange(1<<n)
        H=[(1<<q,0),(0,1<<q)]
        B=frame_push(V,F0)
        C=[ga(x,y) for x,y in zip(pshift(B,*H[0]),pshift(B,*H[1]))]
        D=frame_push(C,F1,True)
        E=pshift(D,a,b)
        true=gs(sm(gp(gc(x),y) for x,y in zip(D,E)),F(1,sum(map(gn,D))))
        T=[]
        for L,R in product(H,repeat=2):
            sh,q=term(n,F0,F1,L,R,a,b)
            A=[];j=0
            for d,w in zip(ds,G):
                k=(sh>>j)&((1<<d)-1)
                p=sum(map(gn,w))
                A.append({i:gs(gp(gc(w[i^k]),x),F(1,p))
                          for i,x in enumerate(w) if gn(x)*gn(w[i^k])!=0})
                j+=d
            z=restate(A,ds,q)
            T.append((0,0) if z is None else dynamic(*z)[0])
        assert gs(sm(T),F(1,2))==true
    print("PASS 48 exact cubic/affine frame transfers through a physical H gate")

if __name__=="__main__":
    samples()
    framed()
