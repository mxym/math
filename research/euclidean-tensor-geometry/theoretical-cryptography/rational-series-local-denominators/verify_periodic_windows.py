"""Independent exact valuation checks for scalar recurrence and phase windows."""
from fractions import Fraction as F
from itertools import product
from math import comb,lcm
Z=-10**12

def valuation(x,p):
    x=F(x)
    if not x:return -Z
    a,b=x.numerator,x.denominator;n=0
    while a%p==0:a//=p;n+=1
    while b%p==0:b//=p;n-=1
    return n
def lognorm(x,p):
    return -valuation(x,p)
def invert(A):
    n=len(A);A=[list(map(F,row))+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        i=next(i for i in range(j,n) if A[i][j])
        A[i],A[j]=A[j],A[i]
        k=A[j][j];A[j]=[x/k for x in A[j]]
        for i in range(n):
            if i!=j:
                k=A[i][j];A[i]=[x-k*y for x,y in zip(A[i],A[j])]
    return [row[n:] for row in A]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def getpi(a,k):
    H=[[a[i+j] for j in range(k)] for i in range(k)]
    I=invert(H);c=[-dot(row,a[k:2*k]) for row in I]
    assert all(a[n+k]==-dot(c,a[n:n+k]) for n in range(len(a)-k))
    return c,I
def verify(a,k,poly,ps):
    c,b=getpi(a,k)
    assert c==poly
    logden=lcm(*(F(x).denominator for x in poly))
    count=0
    for p in ps:
        if logden%p:
            assert max(lognorm(x,p) for x in a)<=max(lognorm(x,p) for x in a[:k])
            continue
        slope=max(F(lognorm(c[k-i],p),i) for i in range(1,k+1) if c[k-i])
        assert slope>=F(1,k)
        logi=max(lognorm(y,p) for x in b for y in x)
        for n in range(len(a)-k+1):
            L=max(lognorm(x,p) for x in a[n:n+k])
            assert L>=slope*(n-k+1)-logi
            count+=1
    return count
windows=0;recur=0
ps=(2,3,5,7,11)
for k,M in product(range(1,7),(2,3,6,15,77)):
    # A repeated expanding root. Some early values vanish exactly,
    # and further n can make the polynomial coefficient highly divisible.
    def pol(n):
        ans=1
        for i in range(k-1):ans*=n-(i*2+5)
        return ans
    a=[F(pol(n),M**n) for n in range(76)]
    c=[comb(k,j)*F(-1,M)**(k-j) for j in range(k)]
    windows+=verify(a,k,c,ps);recur+=1
for k,p in product(range(1,9),(2,3,5)):
    for s in range(k):
        a=[F(0) if n%k!=s else F(1,p**(n//k)) for n in range(91)]
        c=[F(-1,p)]+[F(0)]*(k-1)
        windows+=verify(a,k,c,ps);recur+=1
        if k>1:assert any(x==0 for x in a) and any(x!=0 for x in a)

# The visible series has both primes, but a single context can see just one.
def mm(a,b): return [[dot(row,c) for c in zip(*b)] for row in a]
covers=0
for p,q in [(2,3),(3,7),(5,11),(7,2)]:
    A=[[F(1,p),0],[0,F(1,q)]]
    X=[[0,1],[1,0]];I=[[1,0],[0,1]]
    vals={}
    for i,j in product(range(2),repeat=2):
        L,R=[I,X][i],[I,X][j];Y=I;a=[]
        for n in range(64):
            a.append(mm(mm(L,Y),R)[0][0])
            Y=mm(Y,A)
        vals[i,j]=a
    assert not any(vals[0,1]) and not any(vals[1,0])
    cp,_=getpi(vals[0,0],1);cq,_=getpi(vals[1,1],1)
    assert cp==[F(-1,p)] and cq==[F(-1,q)]
    assert lcm(cp[0].denominator,cq[0].denominator)==p*q
    assert (F(1,p)+F(1,q)).denominator==p*q
    covers+=1
print('independent scalar recurrence panels:',recur,'; contiguous p-adic windows:',windows)
print('two-prime ambient spectra requiring separate actual contexts:',covers)
