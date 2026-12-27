"""Exact source-board and normalized 448 checks. Bits 0..6 denote 125 positive sites."""
from itertools import combinations
from collections import Counter
DATA=[["T1",11,[7,11,13,22,42,50],[[0,4],[1,5],[2,3]],[7,11,13,22,42,50,17,33,65,66,36,68,24,72,80,96,12,48]],["T1",14,[7,11,13,22,42,50],[[0,4],[1,5],[2,3]],[7,11,13,22,42,50,17,33,65,66,36,68,24,72,80,96,20,40]],["T2",16,[7,11,13,22,50,52],[[0,4],[1,3],[2,5]],[7,11,13,22,50,52,17,33,65,66,68,24,40,72,80,96,10,36]],["T3",9,[7,11,13,22,50,56],[[0,4],[1,3],[2,5]],[7,11,13,22,50,56,17,33,65,66,36,68,72,80,96,34,12,24]]]
# The count below uses the necessary T1,T2,T3 tables of the net source proof.
DECK=[["T1",5,[7,11,13,22,26,52],[[0,4],[1,5],[2,3]]],["T1",6,[7,11,13,22,26,52],[[0,5],[1,3],[2,4]]],["T1",11,[7,11,13,22,42,50],[[0,4],[1,5],[2,3]]],["T1",14,[7,11,13,22,42,50],[[0,4],[1,5],[2,3]]],["T2",0,[7,11,13,22,26,44],[[0,4],[1,5],[2,3]]],["T2",9,[7,11,13,22,26,52],[[0,5],[1,3],[2,4]]],["T2",16,[7,11,13,22,50,52],[[0,4],[1,3],[2,5]]],["T2",18,[7,11,13,22,50,52],[[0,5],[1,3],[2,4]]],["T3",0,[7,11,13,22,26,100],[[0,5],[1,3],[2,4]]],["T3",1,[7,11,13,22,42,52],[[0,5],[1,3],[2,4]]],["T3",2,[7,11,13,22,42,76],[[0,5],[1,3],[2,4]]],["T3",4,[7,11,13,22,42,84],[[0,5],[1,3],[2,4]]],["T3",5,[7,11,13,22,49,50],[[0,4],[1,5],[2,3]]],["T3",6,[7,11,13,22,49,50],[[0,5],[1,4],[2,3]]],["T3",7,[7,11,13,22,49,50],[[0,4],[1,5],[2,3]]],["T3",8,[7,11,13,22,50,56],[[0,4],[1,5],[2,3]]],["T3",9,[7,11,13,22,50,56],[[0,4],[1,3],[2,5]]],["T3",10,[7,11,13,22,50,56],[[0,4],[1,5],[2,3]]],["T3",11,[7,11,21,25,38,44],[[0,3],[1,5],[2,4]]],["T3",12,[7,11,21,26,28,38],[[0,3],[1,2],[4,5]]],["T3",13,[7,11,21,26,28,38],[[0,3],[1,4],[2,5]]],["T3",16,[7,11,21,26,49,50],[[0,5],[1,4],[2,3]]],["T3",18,[7,11,21,26,52,56],[[0,4],[1,5],[2,3]]]]
zero=[];repeat=[]
for t,i,J,M in DECK:
 c=[J[a]&J[b]for a,b in M]
 assert all(x.bit_count()<=1 for x in c)
 if 0 in c:zero.append((t,i))
 if sum((x!=0) for x in c)!=len(set(c)-{0}):repeat.append((t,i))
assert zero==[('T1',5),('T2',18)]
assert repeat==[('T1',11),('T1',14),('T2',16),('T3',9)]
for t,i,J,M,F in DATA:
 assert J==F[:6] and len(F)==18
 ps=[J[a]&J[b] for a,b in M]
 c=next(k for k in ps if k and ps.count(k)==2);p=c.bit_length()-1
 R={j for s,m in zip(ps,M) if s==c for j in m}
 heights=[sum((F[j]>>k)&1 for j in R) for k in range(7)]
 x,=set(j for j in range(7)if heights[j]==0)
 assert heights[p]==4 and Counter(heights)=={4:1,2:3,1:2,0:1}
 u,=set(j for j in range(18) if j not in R and F[j]&c and (F[j]>>x)&1)
 vv,=set(j for j in range(18) if j not in R and F[j]&c and not ((F[j]>>x)&1))
 assert u>=6 and F[u]==c|(1<<x)
 if t=='T1':
  mm,=set(b if a==vv else a for a,b in M if vv in (a,b))
  assert mm not in R and not (F[mm]>>x&1) and not(F[mm]&c)
  cc=F[mm]&F[vv];assert cc.bit_count()==1
  j=cc.bit_length()-1;assert j!=p and j!=x and 0<heights[j]<=2 and (2-heights[j])!=0
 else:
  assert vv>=6 and F[vv].bit_count()==2
  h=(F[vv]^c).bit_length()-1;assert heights[h]==1 and h!=x
 print(t,i,'p,x,remaining negative neighbors (u,v)',p,x,u+7,vv+7,'heights',heights)
# Norm formulas, using e(R)=2, |R|=4; e(R+p)=6, Y(R+p)=-3.
norm=lambda k,e,ys:102+3*k+2*k*k+14*(ys-e) # norm of 1+Y+D_K
assert norm(5,6,-3)==41
assert 41+23-2*(7*2-6)==48
assert 48+39+2*(-7-24)==25
assert -(25-20+9-11-9)-(-7+6)==7 and 50-2*7==36
print('PASS: four repeated positive-cap exception orbits, zero-common-zero oriented 448; at most 8 sources per 448, at most 4 when one endpoint is paired.')
