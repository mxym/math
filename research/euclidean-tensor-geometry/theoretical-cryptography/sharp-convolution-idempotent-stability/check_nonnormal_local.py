from fractions import Fraction as F
from itertools import permutations, product
from math import comb

G=list(permutations(range(3)))
n=len(G)
assert G[0]==(0,1,2)
T=[[G.index(tuple(g[h[i]] for i in range(3))) for h in G] for g in G]
inv=[T[i].index(0) for i in range(n)]
Hlist=[tuple(i for i in range(n) if (k>>i)&1) for k in range(1<<n) if k&1 and
       all((k>>T[i][j])&1 for i in range(n) for j in range(n) if (k>>i)&1 and (k>>j)&1)]
assert sorted(map(len,Hlist))==[1,2,2,2,3,6]
def conv(a,b):
    c=[F(0)]*n
    for i,u in enumerate(a):
        if u:
            for j,v in enumerate(b):
                if v: c[T[i][j]]+=u*v
    return tuple(c)
def add(a,b): return tuple(u+v for u,v in zip(a,b))
def diff(a,b): return tuple(u-v for u,v in zip(a,b))
def sc(k,a): return tuple(k*u for u in a)
def norm(a): return sum(map(abs,a))
def un(H): return tuple(F(i in H,len(H)) for i in range(n))
def atom(i): return un((i,))
I=atom(0)
NU=[un(H) for H in Hlist]
def trans(a,j): return tuple(a[T[inv[j]][k]] for k in range(n))
def comp(n,k):
    if k==1:
        yield (n,)
    else:
        for i in range(n+1):
            for w in comp(n-i,k-1): yield (i,)+w

K=5
P=[tuple(F(x,K) for x in m) for m in comp(K,n)]
assert len(P)==comb(K+n-1,n-1)
eps=F(1,1<<32)
N=0; asymmetric=0
for H,nu in zip(Hlist,NU):
    for rho in P:
        mu=add(sc(1-eps,nu),sc(eps,rho))
        D=diff(mu,nu)
        d=norm(D)
        delta=norm(diff(conv(mu,mu),mu))
        hs=tuple(j for j in range(n) if norm(diff(trans(mu,j),mu))<1)
        assert hs==H and [norm(diff(mu,v0)) for v0 in NU].count(d)==1
        assert d==min(norm(diff(mu,v0)) for v0 in NU)
        assert delta>=d/2-d*d
        b=tuple(mu[i] if i not in H else F(0) for i in range(n))
        p=sum(b)
        u=add(tuple(D[i] if i in H else F(0) for i in range(n)),sc(2*p,nu))
        v=diff(add(conv(nu,b),conv(b,nu)),b)
        asymmetric+=conv(nu,b)!=conv(b,nu)
        L=diff(add(conv(nu,D),conv(D,nu)),D)
        assert L==diff(v,u) and sum(u)==sum(v)==p
        t=sum(max(-x,0) for x in u)
        s=sum(max(-x,0) for x in v)
        a=sum(min(max(u[i],0),2*p*nu[i]) for i in H)
        assert (d,norm(L)-d/2)==(4*p+2*t-2*a,t+2*s+a)
        B2=conv(b,b)
        U2=conv(u,u)
        allD2=conv(D,D)
        assert all(allD2[i]==U2[i]+B2[i] for i in H)
        assert delta>=2*sum(max(0,u[i]-U2[i]-B2[i]) for i in H)
        b1=tuple(max(x-2*p/len(H),0) for x in b)
        assert all(y<=max(0,-x) for x,y in zip(v,b1))
        assert sum(min(max(0,u[i]),B2[i]) for i in H)<=min(a+p*s,p*p)
        # Average translate stability; H may be nonnormal.
        Tv=[norm(diff(trans(mu,i),mu))/2 for i in range(n)]
        avg=sum(x*y for x,y in zip(mu,Tv))
        assert avg<F(1,32) and d/2<=10*avg
        if avg:
            B=[i for i in range(n) if Tv[i]<=4*avg]
            assert {T[i][inv[j]] for i in B for j in B}==set(H)
        N+=1
assert asymmetric>0
print('S3 subgroup panels / probabilities / full local witnesses / asymmetric outside convolutions:',
      len(Hlist),len(P),N,asymmetric)

# Real signed idempotents can be arbitrarily close to Haar:
# conjugate by a small invertible real group-ring element.
max_peaks=signed=0
for H,nu in zip(Hlist,NU):
    for g in range(n):
        for a in (F(1,8192),F(-1,8192),F(1,32768),F(-1,32768)):
            powers=[0]; h=g
            while h:
                powers.append(h)
                h=T[h][g]
            A=add(I,sc(a,atom(g)))
            Ainv=sc(1/(1-(-a)**len(powers)),tuple(
                sum(((-a)**j for j,h in enumerate(powers) if h==i),F(0))
                for i in range(n)))
            assert conv(A,Ainv)==conv(Ainv,A)==I
            e=conv(conv(A,nu),Ainv)
            assert conv(e,e)==e and sum(e)==1
            N0=sum(max(-x,0) for x in e)
            if N0==0: continue
            signed+=1
            assert N0<=F(1,10000)
            M=max(map(abs,e))
            for x0,y in enumerate(e):
                if abs(y)!=M: continue
                assert y>0
                c=[e[T[inv[x]][x0]]/M for x in range(n)]
                assert sum(x*y for x,y in zip(e,c))==1
                assert sum(x*(1-y) for x,y in zip(e,c) if x>0)<=2*N0
                eta=F(1,100)
                levels=tuple(i for i,x in enumerate(e) if x>=(1-eta)*M)
                assert sum(e[i] for i in levels)>=(1-eta)*(1-2*N0/eta)
                assert norm(diff(e,un(levels)))**2<=121*N0
                max_peaks+=1
assert signed>0
print('Exactly conjugated signed idempotents / all peak witnesses:',signed,max_peaks)
