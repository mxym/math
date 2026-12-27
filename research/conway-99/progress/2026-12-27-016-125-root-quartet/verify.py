from itertools import product, combinations, permutations
from collections import Counter
from fractions import Fraction

S=(-4,-2,-1,0,1,2,4)
def mats(T,rows,cols):
    return [(a,b,c,d) for a,b,c,d in product(T,repeat=4)
            if (a+b,c+d)==rows and (a+c,b+d)==cols]
def main():
    # Removing only the angle-three obstruction in the nonedge calculation
    # leaves its unique proposed matrix.
    assert mats(tuple(range(-4,5)),(8,1),(8,1))==[(4,4,4,-3)]
    assert mats(S,(8,1),(8,1))==[]
    assert set(mats(S,(1,1),(1,1)))=={(-1,2,2,-1),(2,-1,-1,2),(0,1,1,0),(1,0,0,1)}
    # These g are antialigned with f through the common edge w,t.
    assert set(mats(tuple(x for x in S if x!=2),(1,1),(1,1)))=={(0,1,1,0),(1,0,0,1)}
    aligned=(-1,0,1,2,4)
    assert {tuple(sorted(p)) for p in product(aligned,repeat=3) if sum(p)==-2}=={(-1,-1,0)}
    assert {tuple(sorted(p)) for p in product(aligned,repeat=4) if sum(p)==14}=={(2,4,4,4)}
    assert (99-2-1-12-12,4*(4+4)//2)==(72,16)
    assert 72//16==4 and 99*14//2==693
    assert 4*4*693==11088
    # Each 016 has sixteen edges of each square multiplicity.
    M=[53,77,83,106,154,166,169,212]
    sq=Counter()
    for i,j in product(range(8),repeat=2):
        if M[i]>>j&1:
            sq[sum(1 for k,h in product(range(8),repeat=2)
             if i!=k and j!=h and M[k]>>j&1 and (M[k]&M[i])>>h&1)]+=1
    assert sq=={2:16,3:16}
    print('PASS: unique missing-angle-three nonedge matrix; two clean edge cross tables; quartet cycle and external (2,4,4,4); 16 of 72 remote sites; 16+16 rich/poor ordinary edges')
if __name__=='__main__':main()
