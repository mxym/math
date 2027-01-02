"""Exact local involution counts and the complete published F=0,1, N=751,752 boundary table."""
from itertools import combinations,product
from math import comb
from collections import Counter

def matchings(v):
    if not v:
        yield frozenset()
        return
    a,*rem=v
    yield from matchings(rem)
    for j,b in enumerate(rem):
        for M in matchings(rem[:j]+rem[j+1:]):
            yield M|{(a,b)}

def check():
    assert 21*4-14*2+2*4**2==88
    assert 4*(7+2*2)==44 and 88-2*44+36==36
    assert 52==4*(14-1) and 2+4*2<52//2
    assert all(comb(k,2)>=k//2 for k in range(0,5,2))
    hist=Counter()
    for n in range(8):
        shapes=list(matchings(list(range(n))))
        for b in range(n):
            for a,c in combinations((t for t in range(n)if t!=b),2):
                shapes.append(frozenset([tuple(sorted((a,b))),tuple(sorted((b,c)))]))
        assert len(set(shapes))==len(shapes)
        for M in shapes:
            pairs=[];path=any(set(e)&set(f)for e,f in combinations(M,2))
            for e,f in combinations(M,2):
                if set(e)&set(f):continue
                if not any(tuple(sorted((a,b)))in M for a in e for b in f):pairs.append((e,f))
            assert len(pairs)%2==(len(M)>=2 and not path)
            for e in M:
                assert sum(e in h for h in pairs)%2==(len(M)==2 and not path)
            hist[len(M),path]+=1
    return hist
# After all 70 signs, as reconstructed in the complement-congruence census.
cells={(0,751):[],(1,751):[(304,94,30,1,425,5,5326)],
       (0,752):[(303,96,28,4,424,0,5329),(303,98,30,2,422,0,5329),(303,100,32,0,420,0,5329)],
       (1,752):[(303,91,25,5,441,2,5315),(303,93,27,3,439,2,5315),(303,95,29,1,437,2,5315),
                (303,93,30,1,433,2,5314),(305,96,31,1,409,9,5329)]}
if __name__=='__main__':
    hist=check();print('PASS positive graph shapes',dict(sorted(hist.items())),sum(hist.values()))
    cuts=set()
    for (f,n),rows in sorted(cells.items()):
        for u,d,i,q,k,z,l in rows:
            m=3*i+2*q;slack=d-3*(i+q);need=2*((k+m)%2)
            assert slack>=0
            if slack<need:cuts.add((f,n,i,q,k,k+m,slack))
        print('PASS',f,n,'cells',len(rows),'after involution',len(rows)-sum(row[:2]==(f,n)for row in cuts))
    assert cuts=={(1,751,30,1,425,517,1),(1,752,30,1,433,525,0)}
    print('Excluded:',sorted(cuts))
