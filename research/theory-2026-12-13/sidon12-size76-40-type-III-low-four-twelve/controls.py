from itertools import combinations
from collections import Counter
from functools import reduce
from operator import xor
def dot(x,y):return (x&y).bit_count()&1
def X(S):return reduce(xor,S,0)
Y=[0,8,4,13,2,10,6,15,32,33,48,49]
N=[0,1,18,19]
K=range(64)
ev=[sum(dot(t,y)<<i for i,y in enumerate(Y))for t in K]
ann=[t for t in K if not any(dot(t,x)for x in N)]
def vv(f):return [12-2*(f^e).bit_count()for e in ev]
A=[f for f in range(4096)if f.bit_count()%2==0 and f==min(f^ev[t]^b for t in ann for b in (0,4095))]
assert len(A)==64
def allow(F):return max(map(abs,F))<=8 and max(abs(F[t]) for t in ann)<=4
def lift(f,b):
    ys=N+[x+64+128*((f>>i)&1)+256*((b>>i)&1)for i,x in enumerate(Y)]
    assert len(set(ys))==16
    T={}
    for i,j,k,l in combinations(range(16),4):
        if ys[i]^ys[j]^ys[k]^ys[l]:continue
        z,c=(1<<i)|(1<<j)|(1<<k)|(1<<l),1
        while z:
            x=z&-z
            if x not in T:T[x]=(z,c);break
            y,d=T[x];z^=y;c^=d
        if not z and c:return None
    w=0
    for x in sorted(T,reverse=True):
        z,c=T[x]
        if dot(z,w)!=c:w|=x
    lifted=[x+512*((w>>i)&1)for i,x in enumerate(ys)]
    assert len({x^y for x,y in combinations(lifted,2)})==120
    return w
# First two local tests in the three size-twelve representatives.
Y1=[1,2,3,4,5,6,7,8,16,24,32,32]
N1=[0,8,16,24]
N2=[0,1,14,15]
Y2=[0,1,2,3,4,5,8,9,16,16,32,32]
def spectral(Y,t):return sum(1-2*dot(t,y)for y in Y)
def pairs(Y):return Counter(x^y for x,y in combinations(Y,2))
assert spectral(Y1,32)==8 and spectral(N1,32)==4
assert pairs(Y2)[1]==4 and pairs(N2)[1]==2
assert all((spectral(Y,t)//4+spectral(N,t)//4)%2==dot(t,3)for t in K)
assert pairs(Y)[3]+pairs(N)[3]==0
print('rho=1 frequency',32,'rho=2 direction',1,'ordinary sum linear vector',3)
# Rows are indexed; keep one representative modulo the two allowed shears.
for T in N[1:]:
    F=[f for f in A if max(map(abs,vv(f)))<=8 and all(((v//4)&1)==(int(t in ann)^1^dot(t,T))for t,v in enumerate(vv(f)))]
    assert len(F)==1
    f=F[0]
    stats=Counter();pos={}; good=[]
    for b in A:
        g=lift(f,b)
        key=(allow(vv(b)),allow(vv(f^b)),g is not None)
        stats[key]+=1
        if all(key):good.append((b,g))
        if key not in pos:pos[key]=(b,g)
    print('T',T,'sign',f,'gates',sorted(stats.items()))
    assert len(good)==(12 if T==1 else 0)
    for b,g in good:
        assert f==17
        print('xi,eta,lift',f,b,g)

