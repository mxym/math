from itertools import combinations,product
from collections import Counter,defaultdict
S=[("S",i,0) for i in range(3)]
X=[("X",i,j) for i in range(3) for j in (1,2)]
Y=[("Y",i,j) for i in range(3) for j in (1,2)]
U=S+X+Y;N={v:set() for v in U}
for grid in (S+X,S+Y):
    for a,b in combinations(grid,2):
        if a[1]==b[1] or a[2]==b[2]:
            N[a].add(b);N[b].add(a)
cells=list(product(range(3),repeat=2))
sig={u:(u[1],u[1]) for u in U}
outer=[]
for s in S:outer.append((sig[s],(s,),14-len(N[s])))
for x,y in product(X,Y):
    outer.append(((x[1],y[1]),(x,y),2-(y in N[x])-len(N[x]&N[y])))
pops=Counter(sig.values())
for a,an,n in outer:pops[a]+=n
assert len(U)==15 and sum(pops.values())==99
assert all(pops[a]==(17 if a[0]==a[1] else 8) for a in cells)

# Difference of six diagonal second moments and six mixed second moments.
terms=[]
for j,k in cells:
    if j==k:continue
    a=(j,k);i=3-j-k
    terms.extend([(a,a,1),((i,i),a,-1)])
def price(u,N):
    return sum(c*(2*N[a]*N[b]+(u==a)*N[b]+(u==b)*N[a]) for a,b,c in terms)
target=sum(c*(4*pops[a]*pops[b]+24*(a==b)*pops[a]) for a,b,c in terms)
total=0;summary=Counter()
for x in U:
    nbr=Counter(sig[y] for y in N[x])
    for a,an,n in outer:
        if x in an:nbr[a]+=n
    assert sum(nbr.values())==14
    t=price(sig[x],nbr);summary[(x[0],t)]+=1;total+=t
for u,anchor,n in outer:
    same=[a for a in anchor if sig[a]==u]
    z=len(same)-sum(b in N[a] for a,b in combinations(same,2))
    outcomes=[]
    for q in range(3+z+1):
        desc=(2*z,2-z,2-z,q,3+z-q)
        nbr={}
        for v in cells:
            dx,dy=((v[k]-u[k])%3 for k in range(2))
            d=0 if dx==dy==0 else 1 if dx==0 else 2 if dy==0 else 3 if dx==dy else 4
            nbr[v]=desc[d]
        assert sum(nbr.values())==14
        outcomes.append(price(u,nbr))
    t=min(outcomes);summary[(z,t)]+=n;total+=n*t
assert target==-576 and total==-528
assert dict(summary)=={("S",0):3,("X",48):6,("Y",48):6,(1,-24):24,(2,-20):12,(0,-6):48}
assert all(9*(12-(4+2*a)-(4+2*b)+2*(a+b))==36 for a,b in product(range(2),repeat=2))
assert all(1089+6*n-9*G<36 for G in (122,123) for n in range((924-6*G)//28+1))
print("PASS: 15 named + 84 exterior; 6 nine-colour classes; forbidden target -576 versus lower -528; double marking costs >=36 excess, excluded for 122 and 123.")