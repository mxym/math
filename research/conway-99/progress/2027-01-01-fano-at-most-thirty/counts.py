"""Check the global arithmetic under the local four-red theorem."""
from math import comb
if not __debug__:raise RuntimeError("enable assertions")
def pop(m):
    for z in range(m//5+1):
        for d in range((m-5*z)//4+1):
            for c in range((m-5*z-4*d)//3+1):
                n=m-5*z-4*d-3*c
                for b in range(n//2+1):
                    yield (n-2*b,b,c,d,z)
def sq(a,b,c,d,z):return a+4*b+9*c+16*d+25*z

def top30():
    for h in (44,43):
     L=[]
     for a,b,c,d,z in pop(75):
        D=sq(a,b,c,d,z)
        slack=14*(D-h)-1542-6*c-30*d-72*z
        if slack<0 or D+2*h>207+a+b+2*z or D+75-4*h<0:continue
        if 4*(99-a-b-c-d-z)>435-h-(435+D-6*h)//2:continue
        
        hi=9 if z else 6 if d else 3 if c else 1
        if 14+2*c+5*d+8*z-hi+1+slack//2<3*hi+9:continue
        L.append((a,b,c,d,z,D,slack,a+c+z))
     assert L==([] if h==44 else [(32,12,0,1,3,171,4,35),(46,2,0,0,5,179,2,51)])
     for a,b,c,d,z,D,sl,t in L:
        assert sl<18 and 14+16+sl//2<36
     print('30 axes,',h,'strong pairs:',len(L),'before the weighted degree test, zero after it.')
    
def verify_counts():
    top30()
    minimum=999
    for a,b,c,d,z in pop(61):
        D=sq(a,b,c,d,z)
        R0=28*b+78*c+138*d+208*z
        h=min(33,(R0-442)//14)
        if h<0:continue
        r=comb(31,2)-h-(501+D-6*h)//2
        x=4*(99-a-b-c-d-z)-r
        assert x==5*b+11*c+18*d+26*z-32-2*h
        assert 8*x>=186-2*h>0
        minimum=min(minimum,x)
    def fee(f,h):return 292*(comb(f,2)-h)-18600*f
    assert min(fee(f,5*f//2) for f in range(30))==-441872
    assert fee(30,42)==-443244
    for K,k,s in [(1845815,585,844),(1824629,576,439)]:
        assert k*2399-K-fee(30,42)==s and 0<=s<2399
        assert k*2399<K-441872
    print('31 minimum shortfall on this relaxation',minimum)
    print('PASS: given the local exclusions F<=30, T>=585 if N=0, T+13N>=576')
if __name__=='__main__':verify_counts()

