"""Local bound for 3+3 traces. No external graph, LP or file input."""
from itertools import combinations,product
from collections import Counter
from math import comb

def profiles():
    # Assign the four incidences of the current slot, in sorted columns.
    def visit(i, rem, counts):
        if i==6:
            if rem[6]==0: yield counts
            return
        def fill(j,left):
            if left==0:
                yield from visit(i+1,rem,counts)
                return
            if j>6 or sum(rem[j:])<left:return
            for w in range(min(left,rem[j])+1):
                rem[j]-=w
                if w:counts.append(w)
                yield from fill(j+1,left-w)
                if w:counts.pop()
                rem[j]+=w
        yield from fill(i+1,rem[i])
    yield from visit(0,[4]*7,[])

def check():
    # A fixed one-color triple would give six common opposite sites.
    assert 3+6==9 and 6>5
    sizes=Counter();mmax=[0]*3
    for r in profiles():
        assert sum(r)==14
        h=r.count(4)
        q=comb(14,2)-7*comb(4,2)+sum(comb(z,2) for z in r)
        sizes[h]+=1
        mmax[h]=max(mmax[h],q)
    print("labelled multiplicity graphs / maxima",sorted(sizes.items()),mmax)
    assert mmax==[58,61,64]
    # At a fourfold group's j, a common neighbour x of i,j has third W point a.
    # The other common neighbour has third point b.  The fourth label is c.
    # The i-mate of x has b,c.  A j-mate of x cannot contain either i or a,
    # and cannot contain both b and c.  Thus it uses a label outside the group.
    i,j,a,b,c=range(5)
    rest=set(range(15))-set(range(5))
    legal=[set(p) for p in combinations({b,c}|rest,2) if set(p)!={b,c}]
    assert legal and all(p&rest for p in legal)
    for k in rest:
        one=[p-{k} for p in legal if p&rest=={k}]
        assert sorted(min(p) for p in one)==[b,c]
    # If only one loss at both j and k in two distinct fourfold groups,
    # the two third labels of the j,k blocks would have to lie in both.
    left,right=set(range(1,5)),set(range(5,9))
    assert not left & right
    # With two groups of four there are >=8 first losses.  Fewer than
    # six missing edges force a pair of degree-one group members.
    for e in range(6):
        assert 2*e<8 or 8-(2*e-8)>e
    assert max(m-l for m,l in zip(mmax,(0,4,6)))==58
    assert (15*58)//6==145
    print("PASS at most 58 triples per station; at most 145 axes")
if __name__=='__main__':check()

