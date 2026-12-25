"""Exact arithmetic of the two-axis short-field proof; no board search or dependencies."""
from itertools import product
# Blocks D_B,D_Pq,D_Pw: station-sum product 2|C||D|+21|C intersect D|-7E(C,D).
sz=[6,11,11]
intr=[[6,0,0],[0,11,3],[0,3,11]]
edges=[[0,24,24],[24,4,17],[24,17,4]]
G=[[0]*5 for _ in range(5)];G[0][:2]=[22,9];G[1][:2]=[9,22]
for i,row in enumerate([[-6,11,3],[-6,3,11]]):
    for j,t in enumerate(row):G[i][j+2]=G[j+2][i]=7*t
for i,j in product(range(3),repeat=2):G[i+2][j+2]=2*sz[i]*sz[j]+21*intr[i][j]-7*edges[i][j]
for z in ([4,5,1,-1,-1],[5,4,1,-1,-1]):
    a0=sum(sz[i]*z[i+2]for i in range(3));sh=(a0+4)//9
    assert (a0,sh,a0-9*sh)==(-16,-2,2)
    assert sum(G[i][j]*z[i]*z[j]for i,j in product(range(5),repeat=2))-22*a0*sh+99*sh**2==38
assert 38+23-2*(7*2+4)==25 and 38+23+2*(7*(-3)+4)<33
# t,t',epsilonY,epsilonV,d_A in the notation of the note.
initial=[];final=[]
for t,u,ey,ev,d in product(range(4),range(4),range(2),range(2),range(2)):
    def possible_end(t,d):return max(0,t-2)<=d<=t//2  # 3 A sites among a 2K2 and isolates
    if not possible_end(t,d)or not possible_end(u,d):continue
    ex=2-t+d;eu=2-u+d
    if 0<=ex+ev==eu+ey<=1:
        initial.append((t,u,ey,ev,d))
        if t-ev>=2:final.append((t,u,ey,ev,d))
assert len(initial)==10 and final==[(2,2,0,0,0),(2,2,0,0,1),(2,3,1,0,1),(3,2,0,1,1),(3,3,0,0,1),(3,3,1,1,1)]
for k,l,b in product((1,2),(1,2),range(3)):
    if b>min(k,l):continue
    v=k+l-b-2
    assert v>=-1
    if (k,l,b)==(2,2,0):assert v==2
# N(x) has no support point; H_x=-2 and A H=-4H-4, so it needs four units.
assert -4*(-2)-4==4
print('PASS exact shell 238 twice; exterior positive inventory 4..5; geometries 10 -> 6.',final)
