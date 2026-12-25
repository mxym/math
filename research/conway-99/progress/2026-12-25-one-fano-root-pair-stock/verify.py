"""Exact supplementary checks; no external dependencies."""
from itertools import combinations, product
from math import comb
def integer_census():
    # counts indexed (j,h)=(0,0),(1,0),(2,0),(0,1),(1,1),(0,2).
    total=comb(70,2)-70*9//2
    j=15*(comb(14,2)-7); h=14*(comb(10,2)-3)
    xx=comb(15,2); xy=15*14; yy=7*7-28
    n2,n11,m2=xx,xy,yy
    n1=j-2*n2-n11; m1=h-2*m2-n11
    ans=(total-n2-n11-m2-n1-m1,n1,n2,m1,n11,m2)
    assert ans==(588,840,105,336,210,21)
    pairs=((0,0),(1,0),(2,0),(0,1),(1,1),(0,2))
    assert [sum(f(x,y)*t for (x,y),t in zip(pairs,ans)) for f in (
        lambda x,y:1,lambda x,y:x,lambda x,y:y,lambda x,y:comb(x,2),lambda x,y:x*y,lambda x,y:comb(y,2)
    )]==[total,j,h,xx,xy,yy]
    assert sum(ans[:3])==1533 and 4158-sum(ans[:3])==2625
    return ans
def plane():
    matrix=[[int((a&b).bit_count()%2)for b in range(1,8)]for a in range(1,8)]
    assert all(sum(r)==4 for r in matrix) and sum(map(sum,matrix))==28 and 49-sum(map(sum,matrix))==21
    assert all(sum(x*y for x,y in zip(a,b))==2 for a,b in combinations(matrix,2))
def wing():
    for fixed in combinations(range(6),4):
        for signs in product(range(2),repeat=4):
            words=[w for w in product(range(2),repeat=6) if tuple(w[i]for i in fixed)==signs]
            for w,v in combinations(words,2):
                distance=sum(x!=y for x,y in zip(w,v))
                if min(distance,6-distance)>=2:
                    assert distance==2 and sum(w)%2==sum(v)%2
def rect(n):
    table=[0]*(n+1)
    for i in range(1,n+1):
        table[i]=max(comb(m,2)+table[i-m] for m in range(1,min(6,i)+1))
    return table[-1]
if __name__=='__main__':
    plane();wing();print('physical (j,h) census',integer_census())
    for s,c,ns,no,ans in [(0,684,17441,1989,(342,855,17099,1647)),(1,570,18052,3558,(285,708,17767,3273))]:
        e=c//2;actual=e,rect(e),ns-e,no-e;assert actual==ans;print('S',s,actual)
    assert min((383033,73372))==73372
    print('PASS physical one-Fano inventory, common-neighbor census and rectangle packing')
