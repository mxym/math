from itertools import combinations, permutations, product
from math import comb
def move(cost,q,value,sign):
    return cost+23+2*sign*(7*value+2*q)
assert move(36,2,2,-1)==23 and move(23,1,-1,1)==36
assert move(23,1,-2,1)==22 and -2+3==1
assert move(23,1,2,-1)==14 and move(23,1,3,-1)==0
assert move(23,1,4,-1)<0
assert move(14,0,2,-1)==9 and move(14,0,-2,1)==9
assert move(36,2,-2,1)==39 and move(39,3,1,-1)==36
assert [e for e in range(22) if 42+8*e<=42-e]==[0]
assert 17-(7+7-1)==4
for U,E in product(range(9),repeat=2):
    if E<=U:assert 2*4*E+4*(9*U-5*E)==36*U-12*E

P=set(range(6));bits=list(map(set,combinations(P,3)))
pos_edge={0,1};ntypes=0
for x,y in product(bits,repeat=2):
    if len(x&y)>1:continue  # adjacent negative endpoints in R
    if any(pos_edge<=v for v in (x,y)) and pos_edge<=x&y:continue
    assert sum(not(bool(z&pos_edge)) for z in (x,y))<=1
    ntypes+=1
assert ntypes>0
# Every labelled three-site sign / graph pattern. Each distinguished H-positive t
# on which the other two are a Y-positive edge has exactly the claimed source.
edgepairs=((0,1),(0,2),(1,2))
ns=0
for color in product(range(-4,5),repeat=3):
  for mask in range(8):
    G=[[0]*3 for _ in range(3)]
    for k,(i,j) in enumerate(edgepairs):
        G[i][j]=G[j][i]=(mask>>k)&1
    AA=AB=BB=0
    for t in range(3):
        i,j=sorted({0,1,2}-{t})
        if color[t]!=1 or G[i][j]!=1:continue
        if color[i]+G[t][i]!=1 or color[j]+G[t][j]!=1:continue
        s=G[t][i]+G[t][j]
        AA+=(s==2); AB+=(s==1); BB+=(s==0)
    C=(sum(x==1 for x in color)==1 and color.count(0)==2 and mask==7)
    V=(sum(x==1 for x in color)==2 and color.count(0)==1 and
       all(G[i][j]==(color[i]!=color[j]) for i,j in edgepairs))
    K=(color==(1,1,1) and mask.bit_count()==1)
    assert (AA,AB,BB)==(int(C),2*V,int(K)); ns+=1

# All graphs on up to six positive singles of an edge-bearing, path-bearing
# nonunit Y (one -2, no +2). Its components are vertices, edges and whole P3s.
# For every B of size <=2 with A its matching complement verify the two bills.
frames=0
for n in range(1,7):
    pairs=list(combinations(range(n),2)); V0=set(range(n))
    for mask in range(1<<len(pairs)):
        G=[set() for _ in range(n)]
        for k,(i,j) in enumerate(pairs):
            if mask>>k&1:G[i].add(j);G[j].add(i)
        if any(len(g)>2 for g in G):continue
        if any((G[i]&G[j]) or len(G[i])+len(G[j])>3 for i,j in pairs if j in G[i]):continue
        p=sum(len(v)==2 for v in G)
        for b in range(1+min(n,2)):
            for B0 in combinations(range(n),b):
                B=set(B0);A=V0-B
                if any(len(G[i]&A)>1 for i in A):continue
                ab=sum(len(G[i]&B) for i in A)
                assert p<=ab and p<=len(B);frames+=1
assert ns==9**3*8
print('negative pairs',ntypes,'signed triple cases',ns,'path/partition frames',frames,'both eliminations and overlap bounds PASS')

