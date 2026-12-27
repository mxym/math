from fractions import Fraction as F
from itertools import permutations,combinations
def main():
    for d in range(3,7):
        assert 18+4*d+4*(6-d)==42
        for k,n,ind,w in [(3,2,1,1),(3,0,0,-1),(1,1,0,-1),(1,0,0,1),
                           (0,1,0,0),(0,0,0,2),(2,0,0,0)]:
            assert 2*(3*ind-n)+2-k==w
    proj=F(1,4)-F(3,4)
    dots=[28*(1-e-proj) for e in range(4)]
    assert dots==[42,14,-14,-42]
    assert (84+2*dots[2])/4==14 and (84-2*dots[1])/4==14
    n=0
    for t in permutations(range(3)):
        for u in permutations(range(3)):
            for used in combinations(range(3),2):
                missingT=[i for i in range(3) if t[i] not in used]
                missingU=[i for i in range(3) if u[i] not in used]
                assert len(missingT)==len(missingU)==1 and t[missingT[0]]==u[missingU[0]];n+=1
    assert n==108
    assert not [k for k in range(4) if k not in (2,3) and 3-k not in (2,3)]
    assert (42-14-14+14)//4==7
    print('PASS | four sizes | residual norm 42 | 108 pivot pairs | no doubled split | small-d triple 7')
if __name__=='__main__':main()
