"""Exact test of tuple spans, their sequential projections and collision counts."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, prod

S = ((0, 0), (1, 0), (0, 1))


@lru_cache(None)
def rank(vectors):
    if not vectors:
        return 0
    a = [list(map(Q, row)) for row in vectors]
    r = 0
    for j in range(len(a[0])):
        i = next((i for i in range(r, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[i], a[r] = a[r], a[i]
        for i in range(r+1, len(a)):
            z = a[i][j] / a[r][j]
            a[i] = [a0-z*b0 for a0,b0 in zip(a[i],a[r])]
        r += 1
        if r == len(a):
            break
    return r


def diff(a,b):
    return tuple(y-x for x,y in zip(a,b))


def ce(pairs):
    # exp(n H(first coordinate | second coordinate)).
    joint = Counter(pairs)
    base = Counter(b for a,b in pairs)
    return Q(prod(t**t for t in base.values()),prod(t**t for t in joint.values()))


def fixture(k):
    x = (S[0], S[1], S[2], S[0])
    words = sorted(set(permutations(x)))
    n = len(x)
    spans = labels = atoms = 0
    for ys in product(words,repeat=k):
        z = [sum((diff(xi,yi) for yi in his), ()) for xi,*his in zip(x,*ys)]
        count = Counter(v for v in z if any(v))
        for b in (1,2):
            W=tuple(sorted(v for v,num in count.items() if num >= b))
            r=rank(W)
            good=[rank(W+(v,)) == r for v in z]
            bad = good.count(False)
            assert bad <= len(count)*b
            dim_prev=0
            deficiency=0
            for j in range(k):
                P=tuple(v[:2*(j+1)] for v in W)
                dim_new=rank(P)
                kdim=dim_new-dim_prev
                deficiency += kdim
                dim_prev=dim_new

                def equal(a,b):
                    return rank(P+((0,)*(2*j)+diff(a,b),))==dim_new
                K=tuple(diff(a,b) for a,b in combinations(S,2) if equal(a,b))
                assert rank(K)<=kdim
                assert all(equal(a,b)==(rank(K+(diff(a,b),))==rank(K))
                           for a in S for b in S)
                tag={a:min(i for i,b in enumerate(S) if equal(a,b)) for a in S}
                condition=list(zip(x,*ys[:j]))
                labels_seen={}
                for ok,c,a in zip(good,condition,ys[j]):
                    if ok:
                        assert labels_seen.setdefault(c,tag[a])==tag[a]
                hcond=ce(list(zip(ys[j], condition)))
                hclass=ce([(a,tag[a]) for a in ys[j]])
                eps = Q(n**n,bad**bad*(n-bad)**(n-bad))*len(S)**bad
                assert ce(list(zip(map(tag.get,ys[j]),condition))) <= eps
                assert hcond<=hclass*eps
                labels+=1
            assert deficiency==r
            spans+=1
            for aa,den in ((1,2),(1,3),(6,7)):
                q=0
                for row in product((0,1),repeat=n):
                    if not any(sum(i*zi for i,zi in zip(row,col)) for col in zip(*z)):
                        rr=sum(row)
                        q+=aa**rr*(den-aa)**(n-rr)
                atom=max(comb(b,i)*aa**i*(den-aa)**(b-i) for i in range(b+1))
                assert Q(q,den**n)<=Q(atom,den**b)**r
                atoms+=1
    return spans,labels,atoms


if __name__ == "__main__":
    out = list(map(fixture,(1,2,3)))
    print("joint spans / sequential cosets and entropy / exact simultaneous atoms:",
          *(sum(c) for c in zip(*out)))
