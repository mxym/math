"""Replay the actual 84 far labels for the true-026 rooted short-pair bounds."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

def main():
    pairs = [(i,j) for i,j in combinations(range(14),2) if i//2 != j//2]
    Qs = [(0,2,4,6),(0,1,2,4),(0,1,2,3)]
    for k,Q in enumerate(Qs):
        v = [-int(i in Q) for i in range(14)]
        # On the link K = 3I - mate + J/9. Its solution has sum -9/8.
        a = [(3*(v[i]+F(1,8)) + v[i^1]+F(1,8))/8 for i in range(14)]
        assert sum(a)==-F(9,8)
        assert [3*a[i]-a[i^1]+sum(a)/9 for i in range(14)]==v
        f = [sum(a)/9-a[i]-a[j] for i,j in pairs]
        assert all((8*x).denominator==1 for x in f)
        C = 7*sum(x*y for x,y in zip(v,a)); R = 26-C
        assert R==[F(69,4),F(31,2),F(55,4)][k]
        # All projections and real far fields have the true row sums.
        target=[-1-4*v[i]-v[i^1] for i in range(14)]
        assert [sum(x for x,ij in zip(f,pairs) if i in ij) for i in range(14)] == target
        for n,r0 in [(8,20),(4,20),(2,20),(5,19),(2,19)]:
            err=sum(min((n*x)%1,1-(n*x)%1)**2 for x in f)
            cap=n*n*R-r0*n*(n-1)
            if (k,n,r0) in [(0,8,20),(1,4,20),(2,2,20),(2,2,19)]:
                assert err>cap
            if (k,n,r0)==(1,5,19):
                assert err==cap==F(15,2)
                for up in [False, True]:
                    nearest=[(5*x+F(1,2))//1-int(not up and (5*x)%1==F(1,2)) for x in f]
                    assert sum((5*x)%1==F(1,2) for x in f)==1
                    assert sum(w for w,ij in zip(nearest,pairs) if 0 in ij)==18!=5*target[0]
        if k==0:
            assert 7**2*R-20*7*6==F(21,4) and F(21,4)+C==14
            assert 10**2*R-19*10*9 + 4*C==50
            dual=[F(3,2) if i in Q else -F(1,2) for i in range(14)]
            row=sum(x*2*y for x,y in zip(dual,target))
            assert row==42 and row-2*comb(4,2)==30
            # det(20 I_7+6 J_7) and det(19 I_10+7 J_10), respectively
            assert pow(20,6,7)*(20+6*7)%7 and pow(19,9,7)*(19+7*10)%7
        print("k",k,"squared projection",C,"squared radius",R)
    counts=[99*comb(7,4)*16,99*7*comb(6,2)*4,99*comb(7,2)]
    assert counts==[55440,41580,2079]
    for caps,needed,distinct in [([7,3,1],175901,25129),([6,3,1],231341,33049),([9,4,1],23441,3349)]:
        z=5*138160-sum(x*y for x,y in zip(counts,caps))
        assert z==needed and (z+6)//7==distinct
        print("caps",caps,"flags",z,"unordered pairs of oriented fields",distinct)
    print("PASS")
if __name__=="__main__": main()
