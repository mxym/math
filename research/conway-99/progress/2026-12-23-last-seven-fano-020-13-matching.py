"""Unique 24-site signed-support union for orthogonal Fano lines."""
from itertools import product, combinations
V=range(24)
blocks=[set(range(i,i+5)) for i in (4,9,14,19)]
sides=[a|b for a,b in zip(({0,1},{2,3},{0,2},{1,3}),blocks)]
def labeled(mask):
    N=[set() for _ in V]
    def add(i,j):
        N[i].add(j);N[j].add(i)
    ns=(2,1,3,4,5,6,7)
    for a,b in ((0,1),(2,3)):
        for t,x in enumerate(sorted(sides[a]),1):
            for n,y in zip(ns,sorted(sides[b])):
                if (t&n).bit_count()%2:add(x,y)
    for k,(a,b) in enumerate(product((0,1),(2,3))):
        aa=[x for x in sorted(blocks[a]) if not N[x]&sides[b]]
        bb=[y for y in sorted(blocks[b]) if not N[y]&sides[a]]
        assert len(aa)==len(bb)==2
        for x,y in zip(aa,bb[::-1] if mask>>k&1 else bb):add(x,y)
    return N
def check():
    allowed=[]
    for mask in range(16):
        N=labeled(mask)
        if any(len(N[i]&N[j])>2-(j in N[i]) for i,j in combinations(V,2)):continue
        allowed.append(mask)
    assert allowed==[15]
    N=labeled(15)
    def safe(x,j):
        if x in sides[j]|sides[j+1]:return True
        p,=N[x]&sides[j]
        n,=N[x]&sides[j+1]
        return n in N[p]
    good=[x for x in V if safe(x,0) and safe(x,2)]
    assert good==[0,1,2,3,5,10,15,20]
    for i,j in ((0,3),(1,2)):assert j in N[i] and not N[i]&N[j]
    print("16 signed charts; unique survivor 15; 8 jointly safe in core, 2 distinct forced safe caps outside.")

check()
N=labeled(15);vs=[sides[0]|sides[1],sides[2]|sides[3]];O=vs[0]&vs[1]
def split(a,j):
 x=a&sides[j];y=a&sides[j+1];n=len(x)
 if n!=len(y) or n not in(3,4):return False
 if n==3:x=sides[j]-x;y=sides[j+1]-y
 return sum(len(N[i]&y)for i in x)==7
LL=[]
for j in(0,2):
 v=vs[j//2];other=sides[2-j];Q=O&other;S=sorted(v-O);L=[]
 for x in range(1<<10):
  a={s for k,s in enumerate(S)if x>>k&1}
  if split(a|Q,j) and split(a|(O-Q),j):L.append(a)
 print(j,len(L),L[:3]);LL.append(L)
from collections import Counter
ct=Counter();valid=[]
for c,d in product(*LL):
 ct[0]+=1
 u=c|d
 F=[[(e*(int(i in sides[0])-int(i in sides[1]))+b*(int(i in sides[2])-int(i in sides[3]))+(0 if i in O else (1 if i in u else -1)))//2 for i in V]for e,b in product((1,-1),repeat=2)]
 if any(any(g[i] and any(g[j]==g[i]for j in N[i])for i in V)for g in F):continue
 ct[1]+=1
 if any(any(g[i] and sum(g[i]*g[j]<0 for j in N[i])>4 for i in V)for g in F):continue
 ct[2]+=1;valid.append(F)
print(ct)

for i,(c,d) in enumerate(product(*LL)):
 u=c|d;C=[]
 for e,b in product((1,-1),repeat=2):
  g=[(e*(int(i in sides[0])-int(i in sides[1]))+b*(int(i in sides[2])-int(i in sides[3]))+(0 if i in O else (1 if i in u else -1)))//2 for i in V]
  bad=[('same',x,y)for x in V for y in N[x]if x<y and g[x]*g[y]==1]
  bad +=[('degree',x,len({j for j in N[x] if g[j]*g[x]==-1})) for x in V if g[x] and sum(g[x]*g[j]==-1 for j in N[x])>4]
  if bad:C.append((e,b,bad[:2]))
 print(i,C)
assert [len(a) for a in LL]==[2,2] and [ct[i] for i in range(3)]==[4,2,0]
print('PASS two independent Fano directions cannot share an actual 020 line at absolute product 13.')
