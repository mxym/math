"""No dependencies: ordinary scalar identities and all four physical cap patterns."""
from itertools import product
from fractions import Fraction as Q
from math import comb
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
for ep,eq in product((0,1),repeat=2):
    A=[[0]*8 for _ in range(8)]
    def edge(i,j):
        A[i][j]=A[j][i]=1
    for p in range(2):
        for m in range(2):
            c=4+2*p+m
            edge(p,m+2);edge(p,c);edge(m+2,c)
    if ep:edge(4,7)
    if eq:edge(5,6)
    e=ep+eq
    for cap in [(-8,-2,1,8),(0,0,0,0),(-1,0,-2,0),(3,-4,6,-7)]:
        S=[8,8,-8,-8,*cap]
        for cut in [(),(4,), (4,6),(5,7),(4,5,6,7)]:
            b=[-2,-2,1,1,0,0,0,0]
            for c in cut:b[c]-=1
            U=[S[i]+1+3*b[i]-dot(A[i],b) for i in range(8)]
            # ||S+sum b_i d_i+1||² + L, using ||S||² + L = 1600.
            total=1600+99-176+sum(2*x*(7*S[i]+16-11) for i,x in enumerate(b))
            total+=sum(b[i]*b[j]*(23 if i==j else 2-7*A[i][j]) for i in range(8) for j in range(8))
            charge=8+sum(b)-9;usualsum=-11*charge
            if not cut:
                assert total==1161 and U==[1,1,0,0,*(s+2 for s in cap)] and usualsum==33
            elif len(cut)==1:
                s=cap[0]
                assert total==1168-14*s and usualsum==44 and U[0]==2 and U[4]==s-1
                assert total-44-2-(s-1)*(s-2)==1120-s*(s+11)
            elif len(cut)==2:
                c,d=cut;s,t=[S[j] for j in cut];m=2+c%2
                assert [U[j]for j in (0,1,m,c,d)]==[2,2,2,s-1,t-1]
                assert total==1179-14*(s+t) and usualsum==55
                assert total-55-6-(s-1)*(s-2)-(t-1)*(t-2)==1114-s*(s+11)-t*(t+11)
            else:
                k=[sum(r[4:]) for r in A[4:]]
                assert U==[3,3,2,2,*(s-1+j for s,j in zip(cap,k))]
                assert total==1213-14*(sum(cap)+e) and usualsum==77
                if not any(cap):
                    assert total-77-sum(x*(x-1)for x in U)==1112-10*e
assert 2-1+43==44 and 4+1+43==48
for n in range(8,45):
    assert Q(comb(n-1,7),comb(n,8))==Q(8,n)
    assert Q(comb(n-2,6),comb(n,8))==Q(56,n*(n-1))
    for a,s in ((0,0),(n,n),(n,-n),(4,0),(3,-1)):
        average=Q(8,n)*a+Q(56,n*(n-1))*(s*s-a)+Q(88,n)*s
        assert average/Q(56,n*(n-1))==s*s+Q(n-8,7)*a+Q(11*(n-1),7)*s
print("PASS: four cap layouts, shifted one/two/four-cap budgets, zero-cap distances, all-rank far equality and averaging.")
