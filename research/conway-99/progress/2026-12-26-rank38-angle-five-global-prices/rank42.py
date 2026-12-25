"""Diagonal test for a fully occupied orthogonal pair of rank-42 residue buckets."""
from fractions import Fraction
def check():
    dirs = {min((x,y),((-x)%7,(-y)%7)) for x in range(7) for y in range(7) if (x*x+y*y)%7==1}
    pairs = {tuple(sorted((a,b))) for a in dirs for b in dirs if a!=b and sum(x*y for x,y in zip(a,b))%7==0}
    assert len(dirs)==4 and len(pairs)==2 and len(set.union(*(set(p) for p in pairs)))==4
    remain={}
    for m in range(23):
        n=44-m
        hits=[]
        for s in range(m+1):
            for t in range(n+1):
                h=Fraction(56,9)+Fraction(s*s,m+7)+Fraction(t*t,n+7)
                if h.denominator==1 and s+t<=h<=44 and (h.numerator-s-t)%2==0:
                    hits.append((s,t,int(h)))
        if hits: remain[m,n]=hits
    assert remain=={(15,29):[(0,8,8),(0,28,28)]}
    assert 15*(14+2*15)==660 and all(s==0 for s,t,h in remain[15,29])
    print('rank 42: the only vertex-level equality shapes for 44 axes force every entry of a 660-norm vector to vanish; D<=86.')
if __name__=='__main__': check()
