from fractions import Fraction as F
from collections import Counter
from functools import lru_cache
from math import isqrt,ceil

def parts(s,k):
    if s==0:yield ()
    for a in range(1,min(s,k)+1):
        for tail in parts(s-a,a):yield (a,)+tail

def ub(ds):
    n=len(ds);mu=F(sum(ds),n);v=F(sum(d*d for d in ds),n)-mu**2
    if mu<=2:return F(max(ds))
    w=(mu-2)**2+4*v; p=10**6
    L=(mu+2+F(isqrt(w.numerator*p*p//w.denominator)+1,p))/2
    return min(L,F(max(ds)))

why=Counter()
def cut(ds,L):
    s=sum(ds);n=len(ds);z4=2*sum(k*k for k in ds)-s
    beta=F(5*sum(d for d in sorted(x for x in ds if x>=2)[:3]),3)-5
    if sum(d>=2 for d in ds)<3: beta=0  # no triangle anyway
    lf=float(L);g=lf-2;u0=lf**2
    def eval4(a):
        return z4+(a*a+2*a*(L-2)-2*L)*s-2*L*a*a*n-2*L*(L-2)*(L+a)**2
    ca=s-2*lf*n-2*lf*g;cb=2*g*s-4*lf*lf*g
    a=max(-g/2,-cb/(2*ca))
    if z4+(a*a+2*a*g-2*lf)*s-2*lf*a*a*n>2*lf*g*(lf+a)**2+1e-7:
        A=max(F(ceil(a*1024),1024),-(L-2)/2)
        if 2*A+L-2>=0 and abs(2+A)<=abs(L+A) and eval4(A)>0:why['quartic']+=1;return True
    for j in range(11,121):
        u=j/10
        v=max(((u-2)*s-g*(u0+u*lf))/(2*n+g),(-float(beta)-u*u+4*u)/2)
        lo=(2*u-2)*z4+(2*u*v-2*u*u-4*v)*s-2*n*v*v;hi=g*(u0+u*lf+v)**2
        if lo<=hi+1e-7:continue
        U=F(j,10);V=max(F(ceil(v*1024),1024),(-beta-U*U+4*U)/2)
        if 2*U-2<0 or U**2+2*V-4*U+beta<0:continue
        if (2*U-2)*z4+(2*U*V-2*U**2-4*V)*s-2*n*V**2>(L-2)*(L**2+U*L+V)**2:
            if L**2+U*L+V<=0:continue
            if (L-2)*(L**2+U*L+V)**2 < (L-2)*max((4+2*U+V)**2,(L**2+U*L+V)**2):continue
            why['quintic']+=1;return True
    return False

@lru_cache(None)
def recur(ds,depth):
    ds=tuple(d for d in ds if d) # remove isolates
    n=len(ds);s=sum(ds)
    if n<8 or s<=2*n:return False
    dd=tuple(sorted(ds,reverse=True))
    if max(ds)>=n or s%2 or any(sum(dd[:i])>i*(i-1)+sum(min(i,a) for a in dd[i:]) for i in range(1,n+1)):
        why['elementary degree']+=1;return True
    if cut(ds,ub(ds)):return True
    if depth==0:return False
    def children(d0):
        c=Counter(ds);c[d0]-=1;p=[(d,k) for d,k in sorted(c.items()) if k]
        def gen(i,left,seq):
            if i==len(p):
                if left==0:yield tuple(sorted(seq))
                return
            d,k=p[i]
            for a in range(max(0,left-sum(h for _,h in p[i+1:])),min(k,left)+1):
                yield from gen(i+1,left-a,seq+[d]*(k-a)+[d-1]*a)
        yield from gen(0,d0,[])
    for d0 in dict.fromkeys([min(ds),max(ds)]):
        if all(recur(z,depth-1) for z in children(d0)):why['all deletes']+=1;return True
    return False

def verify(t=1,W=613):
    ebase=1339-2*W+3*t; m=5
    def f(d):return max(0,(84*d+36*(W+t)-22542+17)//18)
    assert all(f(d)>=4*max(0,d-m) for d in range(51))
    for R in range(0,2*(W-360-3*t)+1,2):
        e0=ebase+R; xmax=3*R//4
        if 51*m+xmax<2*e0:continue
        count=0;bad=[]
        for X in range(xmax+1):
            for xx in parts(X,50-m):
                if sum(f(m+x) for x in xx)>3*R:continue
                for Y in range(51*m+X-2*e0+1):
                    s=51*m+X-Y
                    if s%2 or 38*R+56*(s//2-e0)>308298-500*W-797*t-17*(4-t):continue
                    for yy in parts(Y,m):
                        if len(xx)+len(yy)>51:continue
                        ds=tuple(sorted([m+x for x in xx]+[m-y for y in yy]+[m]*(51-len(xx)-len(yy))))
                        count+=1
                        if not recur(ds,3):bad.append((xx,yy))
        print(R,count,len(bad),bad[:3],flush=True)
        assert not bad
    print('VERIFIED fifth layer',dict(why),recur.cache_info())
if __name__=='__main__': verify()