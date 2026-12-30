"""Complete sparse seven-sign charts, and integer exceptional-pair tariffs."""
from itertools import combinations,product
from collections import Counter
from math import comb
from pathlib import Path
import runpy
sm=runpy.run_path(str(Path(__file__).with_name('small.py')))
def beta(n,k):
    q,r=divmod(n,k)
    return k*comb(q,2)+r*q

def charts():
    cnt=Counter()
    for A,edges in sm['small'](7,6):
        b=len(edges);v=range(7)
        has4=any(all(not((A[i]>>j)&1)for i,j in combinations(S,2))for S in combinations(v,4))
        if b>=2 and has4:continue
        part=list(v);cyc=[]
        for i,j in edges:
            if part[i]==part[j]:cyc.append((i,j))
            else:
                x,y=part[i],part[j];part=[x if t==y else t for t in part]
        M=[[4*int(i==j)for j in v]for i in v]
        for i,j in edges:M[i][j]=M[j][i]=1
        for signs in product((1,-1),repeat=len(cyc)):
            for (i,j),t in zip(cyc,signs):M[i][j]=M[j][i]=t
            cnt[b]+=1
            if sm['det'](M):continue
            ds=[sm['det']([[M[i][j]for j in v if j!=p]for i in v if i!=p])for p in v]
            assert any(x in (3,5,6)for x in ds)
    print('sparse seven signed charts, B-count:',sorted(cnt.items()))
    assert sorted(cnt)==[0,1,5,6]

def test(m,o,b,d,unit):
    if unit:
        assert o<=14+8*d and o<=3+3*b+3*d and o<=m+2*b+2*d
    else:
        assert o<=19+9*d and o<=15+2*b+9*d and 2*o<=2*m+18+3*b+16*d
def ledgers():
    for unit in (True,False):
        count=0
        for m in range(29):
            c=comb(m,2)
            for d in range(beta(m,7),c+1):
                b0=max(0,beta(m,3 if unit else 6)-d)
                if m==7 and not d:b0=max(b0,7 if unit else 2)
                if b0+d>c:continue
                o=c-d-b0
                test(m,o,b0,d,unit);count+=1
        print('checked finite pairs:',unit,count)
    # For m>=28, C(m,2)<=9D, D>=m(m-7)/14. Therefore O<=8D.
    # The unit m+2B+2D and 3+3B+3D bounds instead follow from K4-free Turan,
    # valid at *all* m: O<=m+2(B+D), O<=3+3(B+D).
    for r in range(3):
        for q in (0,1,2,3):
            n=3*q+r;t=beta(n,3);assert comb(n,2)-t<=3+3*t
    # O-3-3*beta = C(n,2)-4*beta-3; advancing n by 3 changes it by 3-n.
    for m in range(12):assert (comb(m+3,2)-4*beta(m+3,3))-(comb(m,2)-4*beta(m,3))==3-m
if __name__=='__main__':
    charts();ledgers();print('PASS native 028 full-palette seven-split angular tariff')
