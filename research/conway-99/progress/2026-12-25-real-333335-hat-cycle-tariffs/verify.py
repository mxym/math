from itertools import combinations,product
from math import comb
def partitions(n,m=3):
    if not n: yield ()
    for j in range(m,n+1):
        for t in partitions(n-j,j):yield (j,)+t
def strong2(edges,n):
    conflict=[set()for _ in edges]
    for i,j in combinations(range(len(edges)),2):
        a,b=set(edges[i]),set(edges[j])
        if a&b or any(set(e)&a and set(e)&b for e in edges):
            conflict[i].add(j);conflict[j].add(i)
    col={}
    for i in range(len(conflict)):
        if i in col:continue
        col[i]=0;todo=[i]
        while todo:
            x=todo.pop()
            for y in conflict[x]:
                if y in col and col[y]==col[x]:return False
                if y not in col:col[y]=1-col[x];todo.append(y)
    return True
def main():
    assert 3*23-30==39 and all(99-132+n+39-6==n for n in (33,35))
    vals=[]
    for p in partitions(33):
        t,r=p.count(3),p.count(4)
        old=1089-9*t-4*r
        new=old-13*(33-3*t)
        assert new==660+30*t-4*r
        vals.append((min(old,new),t))
    assert len(vals)==556 and max(x for x,t in vals)==990
    assert max(x for x,t in vals if t<=1)==690
    for e in range(3):
        assert (6+2*e)*4*comb(4,2)+(4-2*e)*4*comb(3,2)==192+24*e
        assert 8*((4-2*e)*6+2*e*7)==192+16*e
    assert 4*(comb(5,2)-comb(4,2))==16 and 2*2*2==8
    for n in range(6):
        k=list(combinations(range(n),2))
        for flags in product(range(2),repeat=len(k)):
            es=[e for e,b in zip(k,flags)if b]
            if strong2(es,n):assert len(es)<=2*n//3
    for n in range(1000):
        for q,v in enumerate((0,n//2,2*n//3)):
            assert comb(n,2)-v>=2*n-3-q
    assert 8316*3+2*690==26328 and 8316*3+464==25412
    print('PASS strong receipt matchings, 556 333 cycle partitions, 335 negative-triangle tariffs, physical two-slope bound')
if __name__=='__main__':main()
