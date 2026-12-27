from itertools import combinations, product
from collections import Counter
from math import comb

# Positive labels 0..6; the masks of the 18 negative blocks and the three
# matching edges are sufficient to reconstruct the entire colored support.
BOARDS=[["T1",5,[7,11,13,22,26,52,17,33,65,34,66,68,40,72,80,96,12,48],[[2,3],[0,4],[1,5]]],["T1",6,[7,11,13,22,26,52,17,33,65,34,66,68,40,72,80,96,12,48],[[1,3],[2,4],[0,5]]],["T1",11,[7,11,13,22,42,50,17,33,65,66,36,68,24,72,80,96,12,48],[[2,3],[0,4],[1,5]]],["T1",14,[7,11,13,22,42,50,17,33,65,66,36,68,24,72,80,96,20,40],[[2,3],[0,4],[1,5]]],["T2",0,[7,11,13,22,26,44,17,33,65,34,66,68,72,48,80,96,20,40],[[2,3],[0,4],[1,5]]],["T2",9,[7,11,13,22,26,52,17,33,65,34,66,68,40,72,80,96,36,24],[[1,3],[2,4],[0,5]]],["T2",16,[7,11,13,22,50,52,17,33,65,66,68,24,40,72,80,96,10,36],[[1,3],[0,4],[2,5]]],["T2",18,[7,11,13,22,50,52,17,33,65,66,68,24,40,72,80,96,10,36],[[1,3],[2,4],[0,5]]],["T3",0,[7,11,13,22,26,100,17,33,65,34,66,40,72,48,80,36,68,24],[[1,3],[2,4],[0,5]]],["T3",1,[7,11,13,22,42,52,17,33,65,66,68,24,72,80,96,18,36,40],[[1,3],[2,4],[0,5]]],["T3",2,[7,11,13,22,42,76,17,33,65,66,36,24,48,80,96,18,68,40],[[1,3],[2,4],[0,5]]],["T3",4,[7,11,13,22,42,84,17,33,65,66,36,24,72,48,96,18,68,40],[[1,3],[2,4],[0,5]]],["T3",5,[7,11,13,22,49,50,65,66,36,68,24,40,72,80,96,17,34,12],[[2,3],[0,4],[1,5]]],["T3",6,[7,11,13,22,49,50,65,66,36,68,24,40,72,80,96,17,34,12],[[2,3],[1,4],[0,5]]],["T3",7,[7,11,13,22,49,50,65,66,36,68,24,40,72,80,96,33,10,20],[[2,3],[0,4],[1,5]]],["T3",8,[7,11,13,22,50,56,17,33,65,66,36,68,72,80,96,10,20,40],[[2,3],[0,4],[1,5]]],["T3",9,[7,11,13,22,50,56,17,33,65,66,36,68,72,80,96,34,12,24],[[1,3],[0,4],[2,5]]],["T3",10,[7,11,13,22,50,56,17,33,65,66,36,68,72,80,96,34,12,24],[[2,3],[0,4],[1,5]]],["T3",11,[7,11,21,25,38,44,33,65,18,66,68,72,48,80,96,10,20,40],[[0,3],[2,4],[1,5]]],["T3",12,[7,11,21,26,28,38,33,65,66,68,40,72,48,80,96,9,18,36],[[1,2],[0,3],[4,5]]],["T3",13,[7,11,21,26,28,38,33,65,66,68,40,72,48,80,96,9,18,36],[[0,3],[1,4],[2,5]]],["T3",16,[7,11,21,26,49,50,65,66,12,36,68,40,72,80,96,9,34,20],[[2,3],[1,4],[0,5]]],["T3",18,[7,11,21,26,52,56,33,65,34,66,12,68,72,80,96,9,18,36],[[2,3],[0,4],[1,5]]]]
expect={'T1':{5:10,6:9,11:10,14:10},'T2':{0:10,9:9,16:10,18:10},
        'T3':{0:9,1:9,2:10,4:9,5:9,6:9,7:9,8:8,9:9,10:8,11:9,12:9,13:9,16:10,18:8}}
assert len(BOARDS)==23 and len({(t,j) for t,j,*_ in BOARDS})==23
hist=Counter()
for t,j,bl,edges in BOARDS:
 assert len(bl)==18 and len(edges)==3
 adj=[set() for _ in range(25)]
 for l,b in enumerate(bl):
  for p in range(7):
   if b>>p&1: adj[p].add(7+l);adj[7+l].add(p)
 for u,v in edges: adj[7+u].add(7+v);adj[7+v].add(7+u)
 assert len({u for e in edges for u in e})==6
 assert all(len(adj[p])==6 for p in range(7))
 assert all(len(adj[v]&set(range(7)))==2+len(adj[v]-set(range(7))) for v in range(7,25))
 assert all(len(adj[i]&adj[k])<=2-(k in adj[i]) for i,k in combinations(range(25),2))
 dirty={7+y for e in edges for y in e};d=[0]*7;B=rho=0
 for p,q in combinations(range(7),2):
  C=adj[p]&adj[q]; assert len(C) in (1,2)
  if len(C)==1: d[p]+=1;d[q]+=1
  elif C-dirty:
   B+=1
   rho+=sum(len(adj[u]&adj[i]&dirty) for u in C for i in (p,q))
 assert (B,rho)=={'T1':(2,1),'T2':(2,2),'T3':(3,3)}[t] and sum(d)==24
 cap=[sum({7+u,7+v}<=adj[p] for u,v in edges) for p in range(7)]
 K=sum(max(0,di-2-2*ci) for di,ci in zip(d,cap));assert K==expect[t][j]
 hist[t,K]+=1
# Source transfer: D_R^2 and dot products on the four source stencils,
# and the one-large-coordinate shift in the indicated equality shells.
def norm(r,e,sum_y):return 21*r+2*r*r-14*e+25-2*(7*sum_y+2*r)
assert [norm(r,e,s) for r,e,s in ((4,3,3),(3,2,2),(4,4,2),(5,6,2))]==[41,38,41,48]
assert norm(5,4,4)==48 < 44+8
assert 41+23+2*(-14+6)==48
assert 30+23-2*(14+4)==17 and 30+23+2*(-14+4)==33
assert (41-33)//2==4 and (48-44)//2==2 and (38-22)//2==8
assert 3*10+9==39 and (6,27,4)==(6,39-2*6,37-6-(39-2*6))
# Maximum b1 occupancy as a directed simple graph on W's isolated positives.
# At most one orientation per pair, and under no230 at most one arrow per payer.
for a in range(2,5):
 es=list(combinations(range(a),2));mx=0;mxmix=0
 for cfg in product((0,1,2),repeat=len(es)):
  arr=[e if c==1 else e[::-1] for e,c in zip(es,cfg) if c]
  if len({u for u,v in arr})!=len(arr): continue
  mx=max(mx,len(arr))
  if a==4 and all(u==3 and v<3 for u,v in arr):mxmix=max(mxmix,len(arr))
 assert mx=={2:1,3:3,4:4}[a]
 if a==4:assert mxmix==1 and 3+mxmix==4 and 6+mxmix==7
assert 6*21-14*4==70 and 70+14>50+2*14
assert 100-70==30
print('PASS: 23 boards, exact twelve and weighted 8..10; K histogram',sorted(hist.items()))
print('PASS: four output stencils 341,238,341,448; mixed inverse caps 4 and 7 on independent 341; no230 distance-70 separator.')
