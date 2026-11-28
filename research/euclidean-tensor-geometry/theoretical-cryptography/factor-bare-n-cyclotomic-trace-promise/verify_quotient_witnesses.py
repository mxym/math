"""Independent exact trace orders in theta quotient rings and residue checks."""
from math import gcd, isqrt, prod


def subtract(a,b):
    return tuple(x-y for x,y in zip(a,b))


def in_quotient(f,h):
    n=len(h)-1
    u=list(f)+[0]*max(0,n-len(f))
    for j in range(len(u)-1,n-1,-1):
        z=u[j]
        for k in range(n):
            u[j-n+k]-=z*h[k]
    return tuple(u[:n])


def multiply(a,b,h):
    v=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            v[i+j]+=x*y
    return in_quotient(v,h)


def order_of_trace(p,h,cap):
    at0=in_quotient([2],h)
    at1=in_quotient(p,h)
    for j in range(1,cap+1):
        if at1==in_quotient([2],h):
            return j
        at0,at1=at1,subtract(multiply(at1,in_quotient(p,h),h),at0)
    raise AssertionError("no bounded trace order")


def digits(n,b):
    a=[]
    while n:
        n,d=divmod(n,b)
        a.append(d)
    return a


def signed_horner(a,b):
    return sum(c*b**j for j,c in enumerate(a))


# This independent checker tests explicit proof witnesses by modular recurrence.
# The other checker generates fixture factors without these witnesses.
vals=[]
for g,b,p,order in [
    ([6,6,1],125,[6,6,1],4),
    ([41,78,49,12,1],125,[6,6,1],5),
    ([3,6,2],125,[6,6,1],4),
    ([1,0,1],2,[0,0,1],3),
]:
    d=len(g)-1
    a=g[-1]
    h=[g[j]*a**(d-1-j) for j in range(d)]+[1]
    scaled=[x*a**j for j,x in enumerate(h)]
    content=gcd(*scaled)
    assert g==[x//content for x in scaled]
    q=signed_horner(g,b)
    assert digits(q,b)==g
    assert all(q%t for t in range(2,isqrt(q)+1))
    assert order_of_trace(p,h,8*d*d)==order
    vals.append(q)
print(f"PASS direct Chebyshev order witnesses and prime digits: {vals}")
assert vals[0]*vals[1]==4395899355121
assert prod(vals[:3])==140681967061937363
assert order_of_trace([0,1],[-2,1],2)==1
assert order_of_trace([0,1],[2,1],2)==2
print("PASS endpoint trace orders 1, 2 and complete fixture products")
