"""Two short integral separation certificates for named path-centred three-island precharts. No optimizer."""
from itertools import combinations, product, permutations
from collections import Counter
P=list(permutations(range(7)));H=((1,4),(1,5),(2,3),(2,6),(3,5),(4,6),(5,6))
def check(c,coeff):
    p,q,edge_count,*degree=c
    centre=next(i for i in range(7) if degree[i].bit_count()==2)
    assert edge_count==2
    de=[i for i in range(7) if degree[centre]>>i&1];g=[set() for _ in range(32)]
    def ed(i,j):g[i].add(j);g[j].add(i)
    for z in range(3):
        for i,j in [(0,1),(0,2),(0,3),(0,4),(1,2),(3,4),(5,6),(1,5),(3,5),(2,6),(4,6)]:ed(7*z+i,7*z+j)
    for i,j in combinations((0,7,14),2):ed(i,j)
    for i in range(7):
        for z,h in enumerate([i,P[p][i],P[q][i]]):
            for k in H[h]:ed(21+i,7*z+k)
        for j in range(i):
            if degree[i]>>j&1:ed(21+i,21+j)
    for j in range(28,32):ed(21+centre,j)
    ed(21+de[0],28);ed(21+de[1],29);ed(30,31)
    # Each term is the exact count of single sites containing this mark or both these marks.
    rhs=0
    for coef,I in coeff:
        if len(I)==1:
            a,=I;assert a<21
            rhs+=coef*(14-len(g[a]))
        else:
            a,b=I;assert a<21
            rhs+=coef*(2-int(b in g[a])-len(g[a]&g[b]))
    assert rhs==-1
    third=next(j for j,h in enumerate([centre,P[p][centre],P[q][centre]]) if H[h] in (H[0],H[2]))
    out=Counter()
    for t in product(range(7),range(7,14),range(14,21)):
        nh=sum(i%7==0 for i in t)
        if nh>1:continue
        for nd in range(3):
            for ds in combinations(range(21,28),nd):
                if 21+centre in ds and (nd!=1 or nh!=1 or t[third] not in g[21+centre]):continue
                for nz in range(min(4,1+nh+nd)+1):
                    for zs in combinations(range(28,32),nz):
                        R=set((*t,*ds,*zs))
                        if any(len(R&g[i])+(i in R)>2 for i in range(32)):continue
                        if any(len(g[i]&g[j])+(j in g[i])>=2 for i,j in combinations(sorted(R),2)):continue
                        v=sum(a for a,aa in coeff if set(aa)<=R);out[v]+=1
    assert out and min(out)>=0
    print(p,q,centre,'rhs',rhs,'eligible rows',sum(out.values()),'minimum',min(out),'histogram',sorted(out.items()))
if __name__=="__main__":
    check((127, 4488, 2, 8, 0, 0, 17, 8, 0, 0), [(1, (0,)), (1, (14,)), (1, (12, 27)), (1, (13, 21)), (-1, (0, 12)), (-1, (0, 13)), (-1, (0, 24)), (-1, (0, 25)), (-1, (0, 26)), (-1, (0, 27)), (-1, (6, 14)), (-1, (12, 14)), (-1, (13, 14)), (-1, (14, 21)), (-1, (14, 26)), (-1, (14, 27))])
    check((127, 4488, 2, 16, 0, 0, 16, 9, 0, 0), [(1, (7,)), (1, (14,)), (1, (5, 26)), (1, (6, 21)), (-1, (2, 25)), (-1, (5, 7)), (-1, (5, 14)), (-1, (6, 7)), (-1, (6, 14)), (-1, (7, 24)), (-1, (7, 26)), (-1, (7, 27)), (-1, (13, 14)), (-1, (14, 21)), (-1, (14, 26)), (-1, (14, 27))])
