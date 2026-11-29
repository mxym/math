import itertools
import random
from fractions import Fraction
from functools import lru_cache

P=65521
def rank_mod(rows):
    basis={}
    for row in rows:
        row=list(x%P for x in row)
        for i in range(len(row)):
            t=row[i]
            if not t:
                continue
            if i not in basis:
                u=pow(t,-1,P)
                basis[i]=[u*x%P for x in row]
                break
            v=basis[i]
            row[i:]=[(a-t*b)%P for a,b in zip(row[i:],v[i:])]
    return len(basis)

def ranks(n,e):
    r=[]
    for s in range(1<<len(e)):
        c=list(range(n))
        for j,(u,v) in enumerate(e):
            if s>>j&1:
                a,b=c[u],c[v]
                c=[a if x==b else x for x in c]
        r.append(n-len(set(c)))
    return r

def parallel_rows(n,e,d,x):
    rows=[]
    for u,v in e:
        xuv=[(a-b)%P for a,b in zip(x[u],x[v])]
        for i,j in itertools.combinations(range(d),2):
            z=[0]*(d*n)
            z[d*u+i],z[d*v+i]=xuv[j],-xuv[j]
            z[d*u+j],z[d*v+j]=-xuv[i],xuv[i]
            rows.append(z)
    return rows

def dim_after_linearization(n,e,d,rng,expected):
    best=0
    for _ in range(8):
        x=[[rng.randrange(P) for _ in range(d)] for _ in range(n)]
        best=max(best,rank_mod(parallel_rows(n,e,d,x)))
        if best==expected:
            return best
    return best

def main():
    rng=random.Random(91013)
    families=[
        (3,[(0,1),(1,2)]),
        (3,list(itertools.combinations(range(3),2))),
        (4,[(0,1),(1,2),(2,3),(0,3)]),
        (5,[(0,1),(1,2),(0,2),(0,3),(0,4),(3,4)]),
        (5,[(i,j) for i in range(2) for j in range(2,5)]),
        (4,list(itertools.combinations(range(4),2))),
        (6,[(0,1),(0,2),(1,2),(1,3),(2,3),(0,4),(4,5)]),
    ]
    panels=reduced=0
    for n,e in families:
        ar=ranks(n,e)
        for d in range(2,5):
            @lru_cache(None)
            def val(S):
                if not S:
                    return 0
                ans=d*ar[S]-1
                A=S
                while A:
                    if (A&-A)==(S&-S):
                        ans=min(ans,d*ar[A]-1+val(S^A))
                    A=(A-1)&S
                return ans
            sparse=all((d-1)*s.bit_count()<d*ar[s] for s in range(1,len(ar)))
            for s in range(1,len(ar)):
                ss=[uv for j,uv in enumerate(e) if s>>j&1]
                assert dim_after_linearization(n,ss,d,rng,val(s))==val(s)
                if sparse:
                    assert val(s)==(d-1)*s.bit_count()
                    assert (val(s)==d*ar[s]-1)==((d-1)*s.bit_count()==d*ar[s]-1)
                    reduced+=1
                panels+=1
    cycles=0
    for d in range(2,9):
        for ell in range(3,21):
            # One-block partition versus every proper partition; all proper edge sets are forests.
            v=min(d*(ell-1)-1,(d-1)*ell)
            assert (v==d*(ell-1)-1)==(ell<=d+1)
            lct=Fraction(d*(ell-1),ell)
            assert lct<d
            if ell>d+1:
                assert (d-1)*ell<d*(ell-1)-1
                assert all(Fraction(d*(k-1),k-1)>lct for k in range(2,ell))
            cycles+=1
    print(f"parallel matrix vs Dilworth: {panels} exact ranks; {reduced} sparse tight-flat classifications")
    print(f"cyclic wall controls: {cycles} (dimension, length) pairs")
if __name__=="__main__":
    main()
