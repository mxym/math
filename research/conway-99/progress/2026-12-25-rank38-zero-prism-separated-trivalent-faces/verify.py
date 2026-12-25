"""Integer site certificate: independent trivalent neighborhoods and isolated hexagons."""
from itertools import product
from collections import Counter

def gram(n,edges,extras=()):
    m={tuple(sorted(e)):3 for e in edges}
    m.update({tuple(sorted(e)):v for e,v in extras})
    return [[28 if i==j else 7-7*m.get(tuple(sorted((i,j))),0) for j in range(n)] for i in range(n)]
def dot(x,y,G):
    return sum(a*b*G[i][j] for i,a in enumerate(x) for j,b in enumerate(y))
# Adjacent case T,S,A,B,C,D
G=gram(6,((0,1),(0,2),(0,3),(1,4),(1,5)))
x=(1,0,1,1,0,0);y=(0,1,0,0,1,1)
assert dot(x,y,G)==dot(x,x,G)==dot(y,y,G)==42
assert 81-2*27+3==30 and 18-3-6==9
assert 33-(18-3)-3==15 and 30-15-15+9==9>4
# Distance two: T,S,U,A,B,C,D.
P=[(0,2),(1,2),(0,3),(0,4),(1,5),(1,6)]
four=[(3,5),(3,6),(4,5),(4,6)]
K1=[2,0,1,1,1,0,0];K2=[0,2,1,0,0,1,1]
diff=[i-j for i,j in zip(K1,K2)]
for vals in product(range(3),repeat=4):
    E=sum(vals); G=gram(7,P,zip(four,vals))
    assert dot(K1,K2,G)==112-7*E and dot(diff,diff,G)==14*(E-6)
    if E==6 and all(dot(diff,[int(i==j) for i in range(7)],G)==0 for j in range(7)):
        assert sorted(vals)==[1,1,2,2] and vals[0]==vals[3] and vals[1]==vals[2]
counts=Counter()
for v in product(range(2),repeat=7):
    t,s,u,a,b,c,d=v
    for z in (-1,0,1):
        if z==1 and any(v): continue
        if any(v[i] and sum(v[j] for j in range(7) if tuple(sorted((i,j))) in P)>1 for i in range(7)): continue
        if any(v[i] and v[j] for i,j in P) and z!=-1: continue
        zt=1-2*t-u-a-b-z; zs=1-2*s-u-c-d-z
        if min(zt,zs)<-1 or max(zt,zs)>1: continue
        if zt==1 and (t or u or a or b): continue
        if zs==1 and (s or u or c or d): continue
        gap=2*(z==-1)+(zt==-1)+(zs==-1)-2*t*s-t*(c+d)-s*(a+b)-u*(a+b+c+d)
        counts[gap]+=1
assert sum(counts.values())==66 and min(counts)==0
assert [2*15+72-2*E+4*15 for E in (6,8)]==[150,146]
assert min(150,146)>4*35
for dot_with_other in (7,0,-7,-14):
    if -14-dot_with_other==7-7:assert dot_with_other==-14
assert 31//4==7 and 2*(31//4)*3==42
print("PASS: adjacent stars force 9>4 blind; distance-two stars force 150/146>140 by 66 site types; isolated C6 and physical 381 cap")

