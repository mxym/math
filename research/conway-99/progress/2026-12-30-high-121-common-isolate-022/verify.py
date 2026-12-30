"""Independent finite arithmetic for the two 022 exclusions. Standard library."""
from itertools import product, permutations, combinations
from collections import Counter

def excess(h): return (h-1)*(h-2)//2

def check_height():
    for s in (1,2):
        u=5-s
        # One primary of each mother lies in O. Neither private set includes a root edge.
        for e in range(3):
            for E in range(s*s+1):
                H=23-6*s-e+E
                admissible=[z for z in product(range(9),repeat=u)
                    if sum(z)==H and sum(map(excess,z))<=11-5*e]
                if s==1 or e==2:
                    assert not admissible
                if s!=2 or not admissible:continue
                total=9+e-E
                for two in range(4,8):
                    one=total-2*two
                    zero=7-one-two
                    if min(one,zero)<0 or zero>=2:continue
                    assert (e,E,two,one,zero)==(1,0,4,2,1)
    for ki,kj in product((0,1),repeat=2):
        for I,J in product(combinations(range(2),2-ki),combinations(range(2),2-kj)):
            assert 1+len(set(I)&set(J))+ki+kj>=3

def disjoint():
    # A-private 0,1,2,3 and B-private 4,5,6,7 in the order inner/root/isol/isol;
    # common isolate z=8. 9..14 common negatives touching z; 15..17 remaining ones.
    near=(0,0,1,1,2,3)
    orders={tuple(sorted(zip(near,p))) for p in set(permutations(near))}
    tri=((1,2),(1,3),(2,3))
    rem=list(permutations(tri))
    attempted=passed=0
    for nb,x in product(sorted(orders),rem):
        edges=[(0,1),(4,5),(1,6),(1,7),(5,2),(5,3)]
        for idx,(a,b) in enumerate(nb,9):
            edges.extend(((idx,8),(idx,a),(idx,4+b)))
        for idx,(a,b) in enumerate(zip(tri,x),15):
            edges.extend((idx,t) for t in a);edges.extend((idx,4+t)for t in b)
        X=[set()for _ in range(18)]
        for i,j in edges:X[i].add(j);X[j].add(i)
        attempted+=1
        if all(len(X[i]&X[j])<=2-int(j in X[i])for i,j in combinations(range(18),2)):passed+=1
    assert (len(orders),len(rem),attempted,passed)==(58,6,348,0)
    print('disjoint-trace common-negative gluings:',len(orders),'x',len(rem),'=',attempted,'->',passed)

if __name__=='__main__':
    check_height();disjoint();print('PASS: all integer height rows and residual codegrees')
