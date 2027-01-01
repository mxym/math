from itertools import combinations,product
from math import comb
from collections import defaultdict
K=[(i,j) for i in range(5) for j in range(5-i)]
def vals(i,j):return i,j,i*(i-1)//2,i*j,j*(j-1)//2
def choices(total,parts):
    if parts==1:
        yield(total,);return
    for k in range(total+1):
        for z in choices(total-k,parts-1):yield(k,)+z
def census(cost):
    nm=cost//2
    col=[(i,j) for i,j in K if (i-j)%3==1]
    assert len(col)==5
    bins=defaultdict(list)
    for x in choices(nm,5):
        h=tuple(sum(a*b for a,b in zip(x,n)) for n in zip(*(vals(i,j) for i,j in col)))
        used=[c for c,k in zip(col,x) if k]
        cap=tuple(max(r) for r in zip(*[(i,j,4-i-j) for i,j in used]))
        bins[h[:2]].append((h,cap))
    profiles=[]
    for p in range(23):
        for m in range(p+1):
            o=22-p-m
            if o<0 or (p-m)%3 or (cost//3+p+m)%3:continue
            key=(p,m,o);base=(14*p,14*m,p*(p-1),2*p*m,m*(m-1))
            cnt=0
            for (i,j),pp in bins.items():
                for h,cap in pp:
                    if any(x>y for x,y in zip(cap,key)):continue
                    for k,cap2 in bins.get((j,i),()):
                        if any(x>y for x,y in zip(cap2,(m,p,o))):continue
                        I,J,II,IJ,JJ=(a-b-c for a,b,c in zip(base,h,(k[1],k[0],k[4],k[3],k[2])))
                        U=I-II
                        if U!=J-JJ or (IJ-U)%3:continue
                        w=(IJ-U)//3;v=U-w
                        if (II-w)%3 or (JJ-w)%3:continue
                        A=(II-w)//3;B=(JJ-w)//3
                        z=77-cost-v-w-A-B
                        counts=(z,v,w,A,B)
                        if min(counts)<0:continue
                        if any(n and (a>p or b>m or 4-a-b>o) for n,(a,b) in zip(counts,((0,0),(1,1),(2,2),(3,0),(0,3)))):continue
                        cnt+=1
            if cnt:profiles.append((p,m,cnt))
    return profiles
if __name__=="__main__":
    expected={18:[(6,6,476),(9,6,179),(9,9,16),(12,9,1)],24:[(5,5,79),(8,5,380),(8,8,146),(11,5,50),(14,2,5)]}
    for n,rows in expected.items():
        assert census(n)==rows
        seeds=[]
        for p,m,k in rows:
            sig=p-m
            assert sig%3==0 and (n+21*(p+m)+2*sig**2)%9==0
            seeds.append((p,m,-sig//3,(n+21*(p+m)+2*sig**2)//9))
        print(n,sum(x[2]for x in rows),seeds)
    print("PASS signed populations, transform and inverse.")
