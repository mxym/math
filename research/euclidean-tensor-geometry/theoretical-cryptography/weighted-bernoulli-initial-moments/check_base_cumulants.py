from collections import defaultdict
from fractions import Fraction as F
from math import comb
from random import Random

def diff(P):
    Q=defaultdict(int)
    for (i,j),a in P.items():
        Q[i,j+1]+=a*i
        if j:
            Q[i+1,j-1]-=2*a*j
    return {m:a for m,a in Q.items() if a}

C={2:{(1,0):1}}
for n in range(3,14):
    C[n]=diff(C[n-1])
assert C[3]=={(1,1):1}
assert C[4]=={(1,2):1,(2,0):-2}
assert C[5]=={(1,3):1,(2,1):-8}
assert C[6]=={(1,4):1,(2,2):-22,(3,0):16}

rng=Random(50127)
def norm_formula(w,m,r,z):
    T=r+4*w
    return [1,m,m*m+T-2,m**3-8*m+(3*T+4*w)*m-z*(T+4*w),
            m**4+(6*T-22+20*w)*m*m-4*m*z*(T+7*w)+r*r+z*z*r-44*w*r+16-48*w]

rational=0
for _ in range(180):
    a=F(rng.randint(1,19),20)
    V=[F(rng.randint(-35,35),7) for _ in range(2)]
    U=[a,1-a]; z=(2*a-1)*(V[0]-V[1]);w=a*(1-a)
    M=sum(x*y for x,y in zip(U,V)); r=w*(V[0]-V[1])**2
    actual=[sum(q*u**i*v**j for (i,j),q in C[n].items()
              for u,v in zip(U,V)) for n in range(2,7)]
    assert norm_formula(w,M,r,z)==actual
    rational+=len(actual)

def Delta(t):
    return 16*t**3-20*t*t-F(19,4)*t+2

def check_irrational_t(t):
    s=12*t-3   # the symbol x with x^2=s represents -z2.
    def mul(A,B):
        a,b=A; u,v=B
        return a*u+b*v*s,a*v+b*u
    def pw(A,n):
        out=(1,0)
        for j in range(n):
            out=mul(out,A)
        return out
    def add(A,B,k=1):
        return A[0]+k*B[0],A[1]+k*B[1]
    M=(0,F(4,3)*(t+F(1,4)))
    # Independent weighted moment computation using the two-root relation for v-M.
    def moments(w,z):
        r=t-4*w; P=[(1,0),(0,0)]
        for n in range(2,14):
            a=mul(z,P[n-1])
            P.append(add((-a[0],-a[1]),P[n-2],r))
        # u_i is the affine function (1-2w)+(zw/r)(v_i-M).
        A,B=(1-2*w,0),(z[0]*w/r,z[1]*w/r)
        out={}
        for n in range(2,8):
            acc=(0,0)
            for (i,j),q in C[n].items():
                for h in range(i):
                    for k in range(j+1):
                        prod=mul(mul(pw(A,i-1-h),pw(B,h)),mul(pw(M,j-k),P[h+k]))
                        acc=add(acc,prod,q*comb(i-1,h)*comb(j,k))
            out[n]=acc
        return out
    a=moments(F(1,4),(0,0)); b=moments(F(1,16),(0,-1))
    assert all(a[n]==b[n] for n in range(2,6))
    assert add(a[6],b[6],-1)==(Delta(t),0)
    assert -64*t*t+24*t-14<0
    return add(a[7],b[7],-1)

for j in range(35):
    check_irrational_t(F(4,3)+F(j,204))
assert Delta(F(4,3))==-F(53,27) and Delta(F(3,2))==F(31,8)
l,h=F(4,3),F(3,2)
for q in range(60):
    mid=(l+h)/2
    if Delta(mid)>0:
        h=mid
    else:
        l=mid
assert Delta(l)<0<Delta(h)
assert 48*l*l-40*h-F(19,4)>0
# The seventh cumulant is uv^5-52u^2 v^3+136u^3 v. After summing,
# the M^5 terms cancel; (M,z) are multiples of x and x^2=12T-3.
# For independent symbolic bookkeeping the degree after dividing by x is at most five.
N=6
rem=[F(0)]*N
for i in range(N):
    z=F(5,4)+F(i,29)
    c0,c1=check_irrational_t(z); assert c0==0
    weight=[F(1)]
    for j in range(N):
        if i==j:
            continue
        y=F(5,4)+F(j,29)
        g=[F(0)]*(len(weight)+1)
        for k,v in enumerate(weight):
            g[k]-=y*v/(z-y); g[k+1]+=v/(z-y)
        weight=g
    for k,v in enumerate(weight):
        rem[k]+=v*c1
for j in range(10):
    z=F(2)+F(j,21)
    assert check_irrational_t(z)==(0,sum(v*z**k for k,v in enumerate(rem)))
# Reduce the interpolated polynomial by Delta and bound its remainder on the isolate.
P=[F(2),F(-19,4),F(-20),F(16)]
for i in range(N-len(P),-1,-1):
    a=rem[i+3]/P[3]
    for j,v in enumerate(P):
        rem[i+j]-=a*v
assert rem[3:]==[0,0,0]
lo=sum(v*(l if v>=0 else h)**k for k,v in enumerate(rem[:3]))
hi=sum(v*(h if v>=0 else l)**k for k,v in enumerate(rem[:3]))
assert lo*hi>0 and lo<=hi
print("exact rational cumulant identities / algebraic base panels / root bisections / symbolic rank-seven check:",rational,51,60,1)
