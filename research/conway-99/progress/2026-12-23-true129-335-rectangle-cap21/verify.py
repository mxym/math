"""Conway 99: universal true335 three-by-two inverse exclusion. Python >=3.8."""
from itertools import product, combinations_with_replacement
from collections import Counter
PRICE=[100,0,0,0,100,100,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-100,-100,0,-100,100,-100,0,-100,0,-100,0,-100,-100,36,0,0,100,100,1,-100,92,-100,100,-100,100,0,0,32,-100,0,-62,-100,0,-100,0,-100,0,-100,-45,-100,-88,0,-100,-42,-100,0,-100,0,-100,0,-100,0,0,0,-100,0,-100,-56,0,0,-100,0,-100,22,-100,-7,-100,-44,0,-49,-41,0,0,0,100,-18,0,0,-100,0,0,-100,0,-100,0,-100,100,-100,0,-100,0,0,45,-100,0,-100,-37,0,0,-100,0,-100,-12,-100,100,0,58,-100,100,100,0,0,0,0,0,-100,-29,-100,-100,0,-100,100,-100,0,-100,-44,-100,0,0,0,-100,0,-100,2,0,0,-100,0,-100,32,0,0,0,0,100,0,0,-15,0,0,-100,0,0,-100,0,-100,0,-100,0,-100,-15,-100,0,100,11,0,0,19,100,0,0,-100,100,0,0,-100,-4,0,-100,-100,80,-100,11,45,0,0,-100,45,-100,0,-100,23,-100,-4,0,76,0,85,100,0,-100,49,0,-80,-100,-100,0,0,-100,0,0,-78,-100,-10,0,-81,-100,0,1,-9,100,0,-2,0,0,0,100,0,-5,100,0,100,15,-100,-42,100,0,-100,-100,-100,-25,0,-21,0,100,-1,-100,0,-92,-100,19,0,0,0,-100,-78,36,-7,100,0,0,-5,-100,0,0,100,0,0,0,9,100,-67,0,65,-85,0,0,0,-1,0,-86,100,0,13,100,0,-38,0,0,0,48,68,0,0,0,-58,-100,0,0,-20,0,0,-74,0,0,77,0,0,-100,-6,76,18,-100,52,100,0,100,0,29,6,0,0,0,-22,0,-100,0,30,12,0,28,-21,35,-31,0,0,0,33,-38,100,52,0,0,0,-100,0,-100,77,-100,0,0,13,-100,-24,20,0,-13,-34,0,0,0,100,0,-100,-100,0,0,-11,0,36,-50,0,-30,0,8,0,100,100,0,-100,0,-74,-100,100,25,0,0,0,-31,0,0,-3,82,-100,100,-100,-100,0,9,100,-9,45,0,37,-39,-100,0,100,0,100,0,-100,0,-20,100,0,-100,0,-100,-100,100,100,-100,100,0,-100,-62,100,-20,89,-94,-20,-100,-9,41,0,0,-15,0,-14,6]
# o,A_i(3),B_j(2),C,L_i near/far,M_j near negative/center/far,X,Y.
groups=[(0,-1,1)]+[(1,i,4) for i in range(3)]+[(2,j,4) for j in range(2)]+[(3,-1,4)]+[(4,i,2) for i in range(3)]+[(5,i,8) for i in range(3)]+[(6,j,2) for j in range(2)]+[(7,j,2) for j in range(2)]+[(8,j,6) for j in range(2)]+[(9,-1,16),(10,-1,8)]
ns=[size for k,i,size in groups]
coarse=[sum(n for k,i,n in groups if k==h) for h in range(11)]
near=[0,0,0,0,1,0,1,1,0,0,0]
a=[0,1,0,0,2,2,0,3,3,3,0]
b=[0,0,1,0,0,2,2,2,2,0,2]
def splits(t,mx):
    return (r for r in product(*(range(min(t,c)+1) for c in mx)) if sum(r)==t)
def cols():
    for g,(k,i,size) in enumerate(groups):
        ac=tuple((k==1 and i==j)+2*(k in (4,5) and i==j)+(k in (7,8,9)) for j in range(3))
        bc=tuple((k==2 and i==j)+2*(k in (6,7,8) and i==j)+(k in (5,10)) for j in range(2))
        assert sum(ac)==a[k] and sum(bc)==b[k]
        for u,v,s in product(range(5),repeat=3):
            if (k==0 and (u,v,s)!=(2,4,4)) or (k==1 and (u,v,s)!=(0,2,1)) or (k==2 and (u,v,s)!=(2,0,1)):continue
            if (k==3 and (s>2 or u+v!=2)) or (k in(4,6,7) and s>1):continue
            if k in(4,5) and (u<2 or u+v!=3+(k==5)):continue
            if k in(6,7,8) and (v<2 or u+v!=3+(k in(7,8))+(k==7)):continue
            if k in(9,10) and u+v!=4:continue
            dF=(0 if k==0 else 1 if k in(1,2) else s if k==3 else 2+s if k in(4,6) else 6+s if k==7 else 4+s)
            la=tuple(u+6*(k==1 and i==j)-ac[j] for j in range(3))
            mb=tuple(v+6*(k==2 and i==j)-bc[j] for j in range(2))
            if min(la+mb)<0:continue
            for af,bf in product(range(9),repeat=2):
                row=[near[k],a[k],b[k],dF-a[k]-b[k],sum(la)-af,af,sum(mb)-s-bf,s,bf,8-2*u-s-bf,8-2*v-af]
                if sum(row)!=14 or any(not 0<=r<=nn-(i0==k) for i0,(r,nn) in enumerate(zip(row,coarse))):continue
                if sum(v0*r for v0,r in zip(near,row))!=2-near[k]+12*(k==0):continue
                for l0 in splits(row[4],la):
                    for m0 in splits(row[6],mb):
                        rem=tuple(x-y for x,y in zip(mb,m0))
                        for sz in splits(s,rem):
                            if k==2 and sz[i]!=1 or k==0 and sz!=(2,2):continue
                            n0=(near[k],)+ac+bc+(row[3],)+l0+tuple(x-y for x,y in zip(la,l0))+m0+sz+tuple(x-y for x,y in zip(rem,sz))+tuple(row[9:])
                            if all(0<=r<=nn-(h==g) for h,(r,nn) in enumerate(zip(n0,ns))):
                                yield g,n0
def equations(g,x):
    for i in range(21):yield int(g==i)
    for i,j in combinations_with_replacement(range(21),2):
        if i==j:yield x[i]*(x[i]-1)+(g==i)*x[i]
        else:
            yield (g==i)*x[j]-(g==j)*x[i]
            yield x[i]*x[j]+(g==i)*x[j]
def rhs():
    yield from ns
    for i,j in combinations_with_replacement(range(21),2):
        if i==j:yield 2*ns[i]*(ns[i]-1)
        else:
            yield 0
            yield 2*ns[i]*ns[j]
cards=list(cols());assert len(set(cards))==len(cards)
sizes=[Counter(g for g,c in cards)[i] for i in range(21)]
assert sizes==[1,2,2,2,1,1,35,9,9,9,20,20,20,9,9,7,7,10,10,63,31]
def dot(q):
    q=list(q);assert len(PRICE)==len(q)==462
    return sum(a*b for a,b in zip(PRICE,q))
target=dot(rhs());bound=sum(ns[g]*max(0,dot(equations(g,c))) for g,c in cards)
assert (target,bound)==(2308,840) and target>bound
print('classes:',sizes,'patterns:',len(cards),'moments:',len(PRICE),'integer separation:',target,'>',bound,'PASS')
