"""Exact local prices and the 99-station residue calculation; no optimizer."""
from math import comb
if not __debug__:
    raise RuntimeError("run without -O")

# Expand the three jointly retained terms of the 55-term identity.
assert (11139*436+5794*730)==31*293104
assert (11139*13+5794*2)==31*5045
assert (11139*8+5794*6)==31*3996
assert 293104+146*4158==900172
assert 5045*8+3996+56*146==4*13133

from fractions import Fraction as Q
assert 5045-2*146==4753
assert 4753*8+3996+292*8+56*146==4*13133
# Contact and dark panel, all edges counted once.
k=27*36+12**2-9*2*(12+12+12+24-24)
assert k==468
w2=Q(64)-Q(44**2,99)
wz=24-Q(44*12,99)
assert w2==Q(400,9) and wz==Q(56,3)
assert wz*wz>w2*Q(k,63)
assert comb(6,2)-3<15
for k in range(1,6):
    assert 16*k*k>(k+1)*(4*k+4*comb(k,2))

def local():
    # Largest m for each k, as proved by the active-tip enumeration.
    cap=[0,0,0,0,1,0,3,6,8,11,15,19,23,23,23]
    price={}
    for k,mx in enumerate(cap):
        for m in range(int(k>0),mx+1):
            for j in range(max(0,k-7),k//2+1):
                s=min(comb(k,2)-j-m,84-2*m-comb(14-k,2)+(7-k+j))
                if s<0:continue
                # binom(v,2) >= i*v - binom(i+1,2) for every integer v
                p=max(5*m*i-comb(i+1,2)*s for i in range(6))
                x=4*4753*k+4*73*p-13133*m
                price[m]=min(price.get(m,x),x)
    return price
def minimum(price):
    dp={(0,0):0}
    for _ in range(99):
        nxt={}
        for (r,e),val in dp.items():
            for m,cost in price.items():
                key=((r+m)%16,min(9,e+int(m%2==0)))
                nxt[key]=min(nxt.get(key,val+cost),val+cost)
        dp=nxt
    return dp[0,9]
price=local()
assert sorted(price)==list(range(24))
print('Local costs for m=0..23:',[price[m]for m in range(24)])
v=minimum(price)

L=1049215+900172+292*1386+v//4
assert v==-3634852 and L==1445386
def limits(n,t,f):
    p=f*(f-1)//2
    lower=max(0,p-(2399*t+18600*f+30223*n-L)//292)
    edge=(65745*t-12296*f*f+352251*f)//40302
    r=14*f%8
    occupancy=(972*f-20*f*f+36*t-9*r*(8-r))//72
    tau=sum(i//10 for i in range(f))
    if t<tau:return 1,0
    proj=(f*(36-f)+9*t+18*min(t//2,t-tau))//18
    return lower,min(p,edge,occupancy,proj)

def possible(n,t):
    return [f for f in range(55) if (lambda l,h:l<=h)(*limits(n,t,f))]

def main():
    for x in range(9):
        for y in range(9):
            z=(x+y)%8
            assert x*(8-x)+y*(8-y)>=z*(8-z)


    expected=[346,334,322,310,299,287,275,263,252,241,230,220,209,199,188,178,167,
              157,146,136,126,116,105,95,85,76,67,58,50,42,36,30,26,22,19,16,12,
              9,7,6,4,2,0]
    for n,t in enumerate(expected):
        assert possible(n,t)
        assert not t or not possible(n,t-1)
        assert t+11*n>=340 and t+12*n>=346
    assert len(expected)==43 and 11*43>=340 and 12*43>=346
    print("First admissible T in the stated relaxation:",expected)
    print("PASS: T+12N >= 346; T+11N >= 340; T=0 implies N >= 42.")
if __name__=='__main__':main()
