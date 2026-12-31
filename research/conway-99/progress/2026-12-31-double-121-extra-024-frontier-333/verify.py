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

assert 5045-146==4899
assert 4899*8+3996+146*8+56*146==4*13133
# In a companion's positive shore, the three marked Fano roots
# partition the opposite shore. Each meets the dark cycles as stated.
assert [(c,i,j) for c in range(4) for i in range(4) for j in range(4)
        if c+i+j==3 and 2*i+c==2*j+c==3]==[(1,1,1),(3,0,0)]
assert [(h,z,4*h+2-h-2*z)for h in (0,1)for z in (0,1)
        if 4*h+2-h-2*z in (1,3)]==[(1,1,3)]
assert (7-1-1)-(4-1)==2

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
                x=4*4899*k+4*73*p-13133*m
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

assert v==-2955076
assert 4*(900172+146*1386)+v==4*363759
assert 1049215+363759==1412974
def limits(n,t,f):
    p=f*(f-1)//2
    lower=max(0,p-(2399*t+18600*f+30223*n-1412974)//292)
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

    expected=[333,321,310,298,286,274,262,251,240,230,219,209,198,188,177,167,
              156,145,135,125,115,105,95,85,76,67,58,49,42,36,30,26,22,18,16,12,9,7,5,4,2,0]
    for n,t in enumerate(expected):
        assert possible(n,t)
        assert not t or not possible(n,t-1)
        assert t+11*n>=328 and t+12*n>=333
    assert len(expected)==42 and 11*42>=328 and 12*42>=333
    print('First admissible T for the displayed tests, N=0,...,41:',expected)
    print('PASS: T+12N >= 333; T+11N >= 328; T=0 requires N >= 41.')
if __name__=='__main__':main()
