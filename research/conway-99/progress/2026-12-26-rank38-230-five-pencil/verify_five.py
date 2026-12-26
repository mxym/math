"""Pure Python exact five-source common-square group test. No third-party imports."""
from collections import Counter
from itertools import combinations, permutations
R=(53,77,83,106,154,166,169,212)
V=range(8)
def bits(t):return tuple(i for i in V if t>>i&1)
def mk(S):return sum(1<<i for i in S)
def darkcheck():
    hist=Counter();neg=[mk(i for i in V if R[i]>>j&1)for j in V]
    for p,q in combinations(V,2):
        cap=R[p]&R[q]
        if cap.bit_count()!=2:continue
        a,b=bits(cap);dn=255^(R[p]|R[q]);dp=255^(neg[a]|neg[b])
        rs=sorted((R[i]&dn).bit_count()for i in bits(dp))
        cs=sorted((neg[i]&dp).bit_count()for i in bits(dn))
        assert (rs,cs) in (([1,1],[1,1]),([1,2],[1,2]))
        hist[sum(rs)]+=1
    assert hist=={2:12,3:8}
    return hist
def groups():
    for piv in permutations(V,2):
        left=tuple(i for i in V if i not in piv)
        for dp in combinations(left,2):
            rest=tuple(i for i in left if i not in dp)
            for dd in combinations(rest,2):
                e=tuple(i for i in rest if i not in dd)
                yield 1<<piv[0],1<<piv[1],mk(dp),mk(dd),mk(e)
def main():
    print('square dark-edge census',darkcheck())
    neg=list(groups());pos=[r for r in neg if r[0]<r[1]and min(bits(r[2]))<min(bits(r[3]))<min(bits(r[4]))]
    assert(len(pos),len(neg))==(420,5040)
    M=[mk(t)for l in (1,2)for t in combinations(V,l)]
    C={(p,n):sum((R[i]&n).bit_count()for i in bits(p))for p in M for n in M}
    def good(p,n):
        a,b=bits(p);x,y=bits(n)
        if C[p,n]==3:return True
        return C[p,n]==2 and all((R[i]&n).bit_count()==1 for i in (a,b)) and all(((R[a]>>i)&1)+((R[b]>>i)&1)==1 for i in (x,y))
    g={(p,n) for p in M if p.bit_count()==2 for n in M if n.bit_count()==2 and good(p,n)}
    hist=Counter()
    ij=[(i,j)for i,j in combinations(range(5),2)if (i,j)!=(0,1)]
    for a in pos:
        for b in neg:
            if not all((a[i],b[i])in g for i in (2,3,4)):continue
            marks=[max(C[a[i],b[j]],C[a[j],b[i]])for i,j in ij]
            if max(marks)>2:continue
            hist[sum(m==2 for m in marks)]+=1
    assert hist=={2:520,3:6920,4:16272,5:20356,6:12856,7:3380,8:456,9:16}
    print('ordered representatives',len(pos)*len(neg),'surviving local partitions',sum(hist.values()),'histogram',sorted(hist.items()))
    assert min(hist)>=2
    print('PASS: nine angle-four pairs require at least two e=2.')
if __name__=='__main__':main()
