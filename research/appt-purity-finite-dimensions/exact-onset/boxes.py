"""Rational interval proof of the star-and-tail bound. Python 3.10+."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"failure-band"))
from bounds import last

def down(x):
    # Lower bound on sqrt(x) with an integer proof.
    s = 10**9
    return F(isqrt((s*s*x.numerator)//x.denominator),s)


def check_boxes(m):
    q = m-1
    n = last(m)+1
    leaves = [0,0,0]
    zero = F(0)
    def step(u,U,h,H,t,T,depth):
        # [u,U], [h,H], [t,T]. D and residual are upper bounds.
        D = q-2*t-q*q*u
        if D <= 0:
            leaves[0] += 1
            return
        residual = 1-u-(h+q*u)**2/D
        if residual < 0:
            leaves[1] += 1
            return
        V = min(H*H,(1+2*T/(q*(q-1)))*residual*q/(q-1))
        score = H*H/q+U*H+(U+H/q)*T+max(zero,((q-1)*V-t*down(V))/q)
        target = (n-F(1,64))*(1-m*m*U*U)/(4*m)
        if score < target:
            leaves[2] += 1
            return
        if depth <= 0:
            raise ArithmeticError((m,u,U,h,H,t,T,score,target))
        # Longest rescaled side. The two children share the midpoint.
        a,b,c = m*m*(U-u)**2,(H-h)**2/q,(2*(T-t)/q)**2
        if a >= b and a >= c:
            v = (u+U)/2
            step(u,v,h,H,t,T,depth-1)
            step(v,U,h,H,t,T,depth-1)
        elif b >= c:
            v = (h+H)/2
            step(u,U,h,v,t,T,depth-1)
            step(u,U,v,H,t,T,depth-1)
        else:
            v = (t+T)/2
            step(u,U,h,H,t,v,depth-1)
            step(u,U,h,H,v,T,depth-1)
    step(zero,F(1,m+5),zero,F(isqrt(q-1)+1),zero,F(q,2),48)
    return leaves


def large_m():
    # The endpoints of each interval are i/10 and (i+1)/10.
    m = 128
    for i in range(50,320):
        a,b = F(i,10),F(i+1,10)
        r = down(1+b)+F(1,10**9)
        upper = (b/(b+2))**2 + b/2*(F(1,m)+(r-1)/(m-1))
        lower = F(m+5,16)*a*(2*m+a)/(m+a)**2
        if not (r*r>1+b and upper<lower):
            raise ArithmeticError((i,upper,lower))
    if not 2+F(1,8)+F(m,(m-1)**2)<F(m+5,16)*(1-F(m,m+32)**2):
        raise ArithmeticError("wide range")


if __name__ == "__main__":
    counts = [0,0,0]
    for m in range(13,128):
        c = check_boxes(m)
        print(m,last(m)+1,*c)
        counts = [x+y for x,y in zip(counts,c)]
    print("Terminal boxes",counts,sum(counts))
    large_m()
    print("Large m interval checks",270)
    print("PASS")
