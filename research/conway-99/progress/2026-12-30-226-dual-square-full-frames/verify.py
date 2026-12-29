from itertools import product
from math import ceil
# Square C and four hats, one isolated vertex attached at each place for sign checks.
n=8
edges={(0,1),(1,2),(2,3),(0,3)}
for j in range(4):
    edges.add((j,4+j));edges.add(((j+1)%4,4+j))
def adj(i,j):return (min(i,j),max(i,j)) in edges
def station(i,v):return 3*(i==v)-adj(i,v)
def rot(v,j):return (v+j)%4+(4 if v>=4 else 0)
def reflect(v):return (-v)%4 if v<4 else 4+(-(v-4)-1)%4
def field(sign):
    return [sign[k] for k in range(8)]
b=field([0,-1,-1,1,1,0,0,-1])
# Reflection fixing side 01 as an unoriented side.
c=[b[rot(reflect(i),1)] for i in range(8)]
assert c==[-1,0,1,-1,1,-1,0,0]
rows=set()
for j in range(4):
    for d in (b,c):
        x=tuple(d[rot(i,j)] for i in range(8));rows.add(x)
        u=tuple(sum(x[i] for i in range(8) if adj(i,k))+4+4*x[k] for k in range(4))
        assert sorted(u)==[0,0,4,6] and x.count(-1)+sum(u)+11==24
assert len(rows)==8 and all(sum(x[i] for x in rows)==(-2 if i<4 else 0) for i in range(8))
f=[u-v for u,v in zip(b,c)]
W=[station(0,v)+station(3,v)-f[v] for v in range(8)]
V=[station(1,v)+station(2,v)+f[v] for v in range(8)]
assert W==[1,0,1,0]+[-1]*4 and V==[0,1,0,1]+[-1]*4
assert sum(x*y for x,y in zip(b,c))==-1 and 2*23-10-2*7*(f[0]+f[3])==-6
for s in range(16,26):
    n=2*s-6
    assert (n-22)//2==2+s-16 and 27-s>=2
for mask in range(256):
    a=[(mask>>i)&1 for i in range(8)]
    k=sum(a);two=sum(a[2*i]*a[2*i+1] for i in range(4))
    assert two>=k-4 and (two==4)==(k==8)
for B in range(2080):
    # degree budget and necessary internal defect edge for each defective vertex
    cut=min(3*B,4*(2079-B))
    assert 2*(2079-B)-cut>=4158-5*B
H=8316-7944
assert (2*7944-8316,2079-2*H,4158-7*H,ceil((4158-10*H)/2))==(7572,1335,1554,219)
print('PASS 8 common sign rows, two actual-square fields and ten costs, 256 local masks, 2080 budgets, 7572/1335/1554/219.')
