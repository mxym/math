"""Independent exact checks of the truncated lattice and divisor-pair counts."""
from math import gcd, isqrt
from fractions import Fraction as Q

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]
def mobius(n):
    ans=1
    for p in range(2,n+1):
        if n%p==0:
            n//=p
            if n%p==0: return 0
            ans=-ans
    return ans
def mult(T,m):
    # Number of indices divisible by m in [0,T).
    return (T+m-1)//m
def initial_count(b,T,m):
    h,r=divmod(T,b)
    return mult(h,m)*mult(b,m)+(h%m==0)*mult(r,m)
def discr(A,B,C):
    d=B*B-4*A*C
    return d>=0 and isqrt(d)**2==d
prefixes=pair_cells=0
for b in range(2,26):
    for A in range(1,b):
        ds=divisors(A)
        signs=[(m,mobius(m)) for m in ds if m>1 and mobius(m)]
        hits=0
        for T in range(b*b+1):
            if T:
                B,C=divmod(T-1,b)
                hits+=gcd(A,gcd(B,C))>1
            assert hits==-sum(s*initial_count(b,T,m) for m,s in signs)
            prefixes+=1
        for C in range(1,b):
            via_divisors=set()
            for u in divisors(4*A*C):
                v=4*A*C//u
                if u<=v and (u+v)%2==0:
                    B=(u+v)//2
                    if B<b: via_divisors.add(B)
            assert via_divisors=={B for B in range(b) if discr(A,B,C)}
            pair_cells+=b

# Rigorous interval enclosing the full infinite constant:
# integer-scaled lower and upper endpoints for 1/sqrt(a);
# decimal display is an outward rounding, including the entire tail.
K=12000
scale=10**13
phi2=[i*i for i in range(K+1)]
primes=bytearray([1])*(K+1)
for p in range(2,K+1):
    if not primes[p]:continue
    for j in range(p,K+1,p):
        phi2[j]=phi2[j]//(p*p)*(p*p-1)
    for m in range(p*p,K+1,p):primes[m]=0
lo=Q(0)
# Enclose each term on a common denominator to avoid an enormous exact sum.
units=10**11
err=Q(0)
for a in range(1,K+1):
    j=isqrt(scale*scale//a)
    k=isqrt(scale*scale//(a+1))
    rho_a=Q(a*a-phi2[a],a*a)
    lowterm=Q(2,3)*rho_a*max(0,Q(j-k-1,scale))
    bit=(lowterm*units).__floor__()
    lo+=Q(bit,units)
    err+=Q(1,units)+Q(4,3*scale)
upper=lo+err+Q(2,3)*Q(isqrt(scale*scale//(K+1))+1,scale)
def fixed(z): return str(z//100000)+"."+str(z%100000).zfill(5)
left=(lo*100000).__floor__();right=(upper*100000).__ceil__()
assert 0<left and left<right<66667
print("PASS: exact initial segments =",prefixes,"quadratic cells =",pair_cells)
print("rigorous enclosure from",K,"leading digits:",fixed(left),"< c <",fixed(right))
