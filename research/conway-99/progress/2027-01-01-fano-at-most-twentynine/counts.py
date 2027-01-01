"""Check the global arithmetic under the local five-red theorem."""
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

def top29():
    for h in [52,51]:
     lst=[]
     for a,b,c,d,z in pop(89):
        D=sq(a,b,c,d,z)
        L=14*(D-h)-1828-6*c-30*d-72*z
        if L<0 or 445-D-2*h<198-a-b-2*z or D+106-4*h<0:continue
        if 406-h-(367+D-6*h)//2<5*(99-a-b-c-d-z):continue
        H=9 if z else 6 if d else 3 if c else 0
        if H and 3*H+12>14+2*c+5*d+8*z-H+1+L//2:continue
        lst.append((a,b,c,d,z,D,L))
     assert len(lst)==(0 if h==52 else 21)
     for a,b,c,d,z,D,L in lst:
        assert z-L//18>=2 and L<=24 and L//2+2<18
     print('F = 29, strong pairs =',h,'before double-site inequality:',len(lst))
    assert max(2*c+5*d+8*z for c in range(5) for d in range(4) for z in range(3) if 3*c+4*d+5*z<=12)==16
    assert all(2*e<=e*(e+1)//2+1 for e in range(30))

def verify_counts():
    top29()
    smallest=999
    for a,b,c,d,z in pop(75):
        D=sq(a,b,c,d,z)
        B=28*b+78*c+138*d+208*z
        h=min(42,(B-492)//14)
        if h<0:continue
        r=435-h-(435+D-6*h)//2
        shortage=5*(99-a-b-c-d-z)-r
        assert shortage==6*b+13*c+21*d+30*z-60-2*h
        assert 104*shortage>=1140+2*h
        smallest=min(smallest,shortage)
    assert 28*247-3*582==5170 and 5170//98==52
    assert (7*(2*106+2*89)+2*89**2)//4-15*9*89+99*7*8==-1828
    fee=lambda f,h:292*(comb(f,2)-h)-18600*f
    assert min(fee(f,5*f//2) for f in range(29))==-430864
    assert fee(29,50)==-435448
    for K,k,s in [(1845815,588,245),(1824629,580,2239)]:
        assert k*2399-K-fee(29,50)==s and 0<=s<2399
        assert k*2399<K-430864
    print('Minimum red shortfall at F=30 in the relaxation:',smallest)
    print('PASS: conditional on the local test F<=29; N=0 gives T>=588; T+13N>=580.')
if __name__=='__main__':verify_counts()

