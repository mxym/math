"""Small integer counts conditional on the local five-axis result."""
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

def test31():
    # At 34 contacts, retain just the two main population inequalities.
    kept=[]
    for a,b,c,d,z in pop(61):
        D=sq(a,b,c,d,z)
        slack=14*(D-34)-1296-6*c-30*d-72*z
        if slack<0 or D+68>169+a+b+2*z:continue
        assert d+z>0
        upper=14+2*c+5*d+8*z-(8 if z else 5)+slack//2
        assert upper < (33 if z else 24)
        kept.append((a,b,c,d,z,slack,upper))
    assert len(kept)==8
    print('31 top tables',kept)

def verify_counts():
    # Independent substitution into the selected-family formulas.
    for F in (30,31,32):
        mass=495-14*F
        for D in [mass,mass+2]:
            for h in (0,1):
                W=(135-4*F)*F-4*h-5*mass+D
                q=2*(W+D+(30-F)*mass)
                t2=(7*(q+4*D)+2*mass**2)//4
                v2mv=t2-(2*(36-F)+1)*9*mass+99*(36-F)*(37-F)
                assert v2mv==14*(D-h)-{30:1542,31:1296,32:1090}[F]
                blue2=1980-9*mass+D-F*(F-1)-6*h
                assert 28*F-blue2-8*h=={30:405,31:367,32:331}[F]-D-2*h
    assert (28*207-3*492)//98==44 and (28*169-3*442)//98==34
    test31()
    # At F=32 maximize h under the weighted blind and v tests alone.
    best=999
    for a,b,c,d,z in pop(47):
        D=sq(a,b,c,d,z)
        h=min((D-11-a)//4,D-(1090+6*c+30*d+72*z+13)//14)
        if h<0:continue
        r=comb(32,2)-(565+D-6*h)//2-h
        shortage=3*(99-a-b-c-d-z)-r
        assert shortage==4*b+9*c+15*d+22*z-34-2*h
        assert 104*shortage>=1216-54*h and 22*shortage>=14*h-195
        best=min(best,shortage)
    print('32 minimum red shortfall',best)
    assert best>0
    def fee(f,h):return 292*(comb(f,2)-h)-18600*f
    assert min(fee(f,5*f//2) for f in range(30))==-441872
    assert fee(30,44)==-443828 and fee(31,33)==-450456
    for K,k,s in [(1845815,582,859),(1817903,571,2382)]:
        assert k*2399-K-fee(31,33)==s and 0<=s<2399
        assert k*2399<K+fee(30,44)
    print('PASS: under the local exclusions F<=31, T>=582 if N=0, T+13N>=571')
if __name__=='__main__':verify_counts()

