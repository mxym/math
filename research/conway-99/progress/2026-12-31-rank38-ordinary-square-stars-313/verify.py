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
                x=4*5045*k+4*73*p-13133*m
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
assert v==-2275300 and 4*900172+v==4*331347
L=1049215+331347
assert L==1380562

def rhs(f):
    return 292*(12296*f*f-352251*f)+40302*(L+146*f*(f-1)-18600*f)
x=292*65745+40302*2399
y=40302*30223
assert (x,y)==(115882038,1218047346)
assert rhs(44)>rhs(45)<rhs(46)
assert rhs(45)==36199184544
assert y<11*x and 312*x<rhs(45)<313*x and 29*y<rhs(45)<30*y
print('PASS: 99-site cost',v,'joint surplus >= 331347; T+11N >= 313.')
