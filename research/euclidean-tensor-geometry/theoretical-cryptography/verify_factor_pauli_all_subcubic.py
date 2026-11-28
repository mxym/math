#!/usr/bin/env python3
"""Exact checks for the K4 saturation and quadratic Fourier lemma."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random
import verify_factor_pauli_information_packing as pack

if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

Z=(F(0),F(0));ONE=(F(1),F(0))
roots=pack.roots
add,mul=pack.plus,pack.mul

def scale(z,x):return (z[0]*x,z[1]*x)

def yy(x,c):
    x1,x2,x3=(x>>j&1 for j in range(3))
    return ((x2^x3)|((x1^x2^x3)<<1)|((x1^x2)<<2))^c

def law(bits):
    a=[]
    for x in range(8):
        v=F(1)
        for i,t in enumerate(bits):v*=t[x>>i&1]
        a.append(v)
    return a

def gamma2_data(t,c):
    p=[];q=[]
    for i,z in enumerate(t):
        l=q if i>=3 else p
        l.append((F(1)/(1+z*z),z*z/(1+z*z)))
    P=law(p); Y=law(q)
    T=[Y[yy(x,c)] for x in range(8)]
    W=[]
    for x in range(8):
        z=F(1)
        for j,u in enumerate(t):
            if (x|(yy(x,c)<<3))>>j&1:z*=abs(u)
        W.append(z)
    M=sum(W)
    if not M:return None
    N=F(1)
    for z in t:N*=1+z*z
    g=M*M/N
    assert 0<g<=1
    return P,T,[v/M for v in W],M,1-g

def dichotomy(t,c):
    data=gamma2_data(t,c)
    if not data:return "zero",None
    P,T,V,M,d=data
    m=[(1-u*u)/(1+u*u) for u in t[:3]]
    for i in range(8):
        assert V[i]**2*(1-d)==P[i]*T[i]
    for z,c0 in [(m[0]*(1-m[1]**2*m[2]**2),6),
                 (m[2]*(1-m[0]**2*m[1]**2),6),
                 (m[1]*(1-m[0]**2*m[1]**2*m[2]**2),8)]:
        assert z*z<=c0*c0*d
    if d>F(1,10**10):return "bad",data
    if max(abs(m[0]),abs(m[2]))<F(1,2):
        assert all((8*v-1)**2<=900*d for v in V)
        return "uniform",data
    x=sum((1<<j) for j,z in enumerate(m) if z<0)
    assert all(V[j]**2<=100*d**3 for j in range(8) if j!=x)
    return "deterministic",data

def qvalue(c,a,E,x):
    return (c+sum(z for j,z in enumerate(a) if x>>j&1)+
             2*sum((x&e)==e for e in E))%4

def desc(n,fn):
    c=fn(0)
    a=[(fn(1<<j)-c)%4 for j in range(n)]
    E=[]
    for i,j in combinations(range(n),2):
        z=(fn((1<<i)|(1<<j))-c-a[i]-a[j])%4
        assert z in (0,2)
        if z:E.append((1<<i)|(1<<j))
    return c,a,E

def col_mat(a,E):
    n=len(a);C=[(v%2)<<i for i,v in enumerate(a)]
    for e in E:
        k=(e&-e).bit_length()-1;l=e.bit_length()-1
        C[k]|=1<<l;C[l]|=1<<k
    return C

def coset(K,t):
    X=[t]
    for u in K:X += [x^u for x in X]
    return X

def support_data(c,a,E):
    N=len(a);C=col_mat(a,E);K,t=pack.kernel_and_solve(C)
    assert t==0
    L=[];b=0
    for j,e in enumerate(K):
        z=(qvalue(c,a,E,e)-c)%4
        assert z in (0,2)
        b|=(z//2)<<j
    for i in range(N):L.append(sum(((s>>i)&1)<<j for j,s in enumerate(K)))
    basis,u=pack.kernel_and_solve(L,b)
    assert u is not None
    U=[];M=[]
    for i,x in enumerate(C):
        if pack.rank(M+[x])>len(M): U.append(1<<i);M.append(x)
    assert len(U)==len(basis)==N-len(K)
    return basis,u,U

def char(u,x):return (-1)**((u&x).bit_count())

def fourier(c,a,E,U,y):
    v=Z
    for x in U:v=add(v,scale(roots[qvalue(c,a,E,x)],char(y,x)))
    return scale(v,F(1,len(U)))

def moments(V):
    return [sum(v*char(u,x) for x,v in enumerate(V)) for u in range(8)]

def exact_weighted(c,a,E,laws):
    basis,u0,U=support_data(c,a,E); B=coset(basis,u0);L=coset(U,0)
    r=len(basis);rho=[moments(V) for V in laws]
    v=Z
    for y in B:
        z=fourier(c,a,E,L,y)
        assert z[0]**2+z[1]**2==F(1,1<<r)
        w=F(1)
        for j,table in enumerate(rho):w*=table[y>>(3*j)&7]
        v=add(v,scale(z,w))
    n=len(a)
    J=[]
    for i in range(n):
        x=sum((s>>i&1)<<j for j,s in enumerate(basis))
        if pack.rank([p for _,p in J]+[x])>len(J):J.append((i,x))
    assert len(J)==r
    bb=F(1)
    for j,table in enumerate(rho):
        d=sum(i//3==j for i,_ in J)
        bb*=1+(2**d-1)*max(abs(t) for t in table[1:])
    assert (v[0]**2+v[1]**2)*(1<<r)<=bb*bb
    return v,r

def brute_weighted(c,a,E,laws):
    out=Z
    for V in product(range(8),repeat=len(laws)):
        x=sum(t<<(3*j) for j,t in enumerate(V))
        w=F(1)
        for j,t in enumerate(V):w*=laws[j][t]
        out=add(out,scale(roots[qvalue(c,a,E,x)],w))
    return out

def mod2phase(E,s,x0):
    z=0;u=0
    for j,(x,y,k,t) in enumerate(E):
        if s>>j&1:
            u+=(x&y).bit_count()+2*k+1+2*(z&x).bit_count()+2*(t<0)
            z^=y
    return (u+2*(z&x0).bit_count())%4

def circuit_trial(rng,modes):
    K4=[(0,1),(1,2),(2,3),(0,2),(0,3),(1,3)]
    n=4*len(modes)+3
    coords=[];ad=[]
    for j,mode in enumerate(modes):
        o=4*j;c=rng.randrange(8)
        xstar=rng.randrange(8);star=xstar|(yy(xstar,c)<<3)
        if mode==0:t=[F(10**7+rng.randrange(-7,8),10**7) for _ in range(6)]
        elif mode==1:t=[F(10**8) if star>>i&1 else F(1,10**8) for i in range(6)]
        else:t=[F(i+1,i+2) for i in range(6)]
        kind,data=dichotomy(t,c);assert kind==["uniform","deterministic","bad"][mode]
        klist=[]
        for k,(a,b) in enumerate(K4):klist.append((1<<(o+a))|(1<<(o+b)))
        coords.append(klist);ad.append((c,data))
    XX=[(1<<(n-3+j))|(1<<(n-3+(j+1)%3)) for j in range(3)]
    allg=[(p,rng.randrange(1<<n),rng.randrange(2),F((-1)**k,2+k),-1,k)
          for k,p in enumerate(XX)]
    for j,(mode,(c,data)) in enumerate(zip(modes,ad)):
        P,T,V,M,d=data
        # Recover rational magnitudes without using the test's arbitrary
        # amplitudes in inference. Repeat the same local t rule deterministically.
        if mode==0: t=[F(1)]*6
        elif mode==1:
            x=max(range(8),key=V.__getitem__);y=x|(yy(x,c)<<3)
            t=[F(10**8) if y>>k&1 else F(1,10**8) for k in range(6)]
        else:t=[F(k+1,k+2) for k in range(6)]
        ad[j]=(c,gamma2_data(t,c))
        for k,p in enumerate(coords[j]):
            allg.append((p,rng.randrange(1<<n),rng.randrange(2),t[k]*(-1)**rng.randrange(2),j,k))
    rng.shuffle(allg)
    E=[z[:4] for z in allg];rmap={(j,k):i for i,(*_,j,k) in enumerate(allg)}
    X=[p for p,*_ in E]
    def selector(R,ks):
        w=0
        for k in range(3):
            if R>>k&1:w|=1<<rmap[-1,k]
        for j,x in enumerate(ks):
            c,_=ad[j];y=x|(yy(x,c)<<3)
            for k in range(6):
                if y>>k&1:w|=1<<rmap[j,k]
        return w
    r0=rng.randrange(8);target_sel=selector(r0,[0]*len(modes))
    b=0
    for j,p in enumerate(X):
        if target_sel>>j&1:b^=p
    inp=rng.randrange(1<<n)
    Et=[(x,z,k+((z&inp).bit_count()%2),t) for x,z,k,t in E]
    exact=pack.state(Et,b)
    mass=F(1)
    for _,data in ad:mass*=data[3]
    z=Z
    for R in (r0,r0^7):
        value=F(1)
        for k in range(3):
            if R>>k&1:value*=abs(E[rmap[-1,k]][-1])
        U=[j for j,mode in enumerate(modes) if mode==0]
        Fxd=[j for j,mode in enumerate(modes) if mode!=0]
        for y in product(range(8),repeat=len(Fxd)):
            vv=value;kw=[0]*len(modes)
            for t,j in zip(y,Fxd):
                kw[j]=t;vv*=ad[j][1][2][t]
            def fn(mask):
                for i,j in enumerate(U):kw[j]=mask>>(3*i)&7
                return mod2phase(E,selector(R,kw),inp)
            c,a,eq=desc(3*len(U),fn)
            for mask in range(1<<(3*len(U))):assert qvalue(c,a,eq,mask)==fn(mask)
            ans,_=exact_weighted(c,a,eq,[ad[j][1][2] for j in U])
            z=add(z,scale(ans,vv))
    assert exact==scale(z,mass)

def main():
    rng=Random(691577);kinds={"uniform":0,"deterministic":0,"bad":0,"zero":0}
    for i in range(185):
        c=rng.randrange(8); mode=i%3
        if mode==0:t=[F(10**7+rng.randrange(-7,8),10**7) for _ in range(6)]
        elif mode==1:
            x=rng.randrange(8);S=x|(yy(x,c)<<3)
            t=[F(10**8) if S>>j&1 else F(1,10**8) for j in range(6)]
        else:t=[F(rng.randrange(1,14),rng.randrange(1,14)) for _ in range(6)]
        kind,data=dichotomy(t,c);kinds[kind]+=1
        if mode!=2:assert kind==["uniform","deterministic"][mode]
    assert dichotomy([F(0)]*6,1)[0]=="zero"
    for _ in range(38):
        d=1+rng.randrange(3);n=3*d
        c=rng.randrange(4);a=[rng.randrange(4) for _ in range(n)]
        E=[(1<<i)|(1<<j) for i,j in combinations(range(n),2) if rng.randrange(3)==0]
        if rng.randrange(2):a=[0]*n
        laws=[]
        for j in range(d):
            V=[F(rng.randrange(18)) for _ in range(8)]
            laws.append([x/sum(V) for x in V])
        z,r=exact_weighted(c,a,E,laws)
        assert z==brute_weighted(c,a,E,laws)
    for pat in [(0,0),(0,1),(0,2),(1,2),(1,1),(2,2),(0,0,0)]:
        circuit_trial(rng,pat)
    eps=F(1,8);N=60;eta=eps/8
    a=[1]*N;E=[]
    B,u,U=support_data(0,a,E)
    assert len(B)==N and len(U)==N and F(1,1<<N)<=eta**2
    print("PASS",{"local_cells":kinds,"quadratic_product_bounds":38,"full_circuits":7,
                  "vanishing_fixture_rank":N})

if __name__=="__main__":
    main()
