from itertools import combinations,product
from collections import Counter
from math import comb
def templates():
 # p0, z1,v2, b0=3 (on v), b1=4 (on z), U1,U2=5,6,R7, q8, other s-positive9,10. C1,C2=11,12,F1,F2=13,14.
 P={1,2,5,6,9,10};H=list(range(11));O=list(range(11,15));mko=list(range(15))
 C=[{0,5,7},{0,6,7}];F=[{1,2,3},{1,2,4}]
 SG={0:-1,1:1,2:1,3:0,4:0,5:1,6:1,8:-1,9:1,10:1,11:0,12:0,13:-1,14:-1}
 for rr,qt0 in product([1,2],[1,2]):
  sr=-1;Lp={5,6,9}
  loc=Lp|{3,4,8};sg={**SG,7:sr};us=int(sr==-1);row=2-us
  for qt in combinations(P,3):
   qt=set(qt)
   if qt!={qt0,9,10}:continue
   if len(qt&loc)>1 or qt&{5,6}or {1,2}<=qt:continue
   if 9 not in Lp and 9 not in qt and 10 in qt:continue # interchangeable unnamed remote positives 9,10
   for di,cc,dj in product(range(2),repeat=3):
    M=[(di,cc),(cc,dj)]
    if di+cc>1 or cc+dj>1:continue
    if row==2 and(any(sum(k)!=1 for k in M)):continue
    Y=[0]*15;N=[0]*15;err=[]
    def ed(i,j,t):
     if i==j:return
     G=Y if t else N
     G[i]|=1<<j;G[j]|=1<<i
    for i in H[1:]:ed(0,i,int(i in loc))
    for i in P:ed(8,i,int(i in qt))
    for i in P:ed(7,i,int(i in(rr,10)))
    ed(7,8,0)
    for i,j in combinations(H,2):
     if i in P and j in P or sg[i]==sg[j]==-1 and {i,j}!={0,8}:ed(i,j,0)
     if i in loc and j in loc and({i,j}&{5,6}or i==8 and j in P-qt or j==8 and i in P-qt):ed(i,j,0)
    for i in range(2):
     for x in H:ed(11+i,x,int(x in C[i]));ed(13+i,x,int(x in F[i]))
     for j in range(2):ed(11+i,13+j,M[i][j])
     for a,b in combinations(C[i],2):ed(a,b,int(a==0 and b in(5,6)or b==0 and a in(5,6)))
     for a,b in combinations(F[i],2):ed(a,b,int({a,b}==({2,3}if i==0 else {1,4})))
    ed(11,12,0);ed(13,14,0);ed(3,4,0)
    # The R p-slot is exactly C1,C2. T positive triple p,b1,b2; V positive triple U1,U2,R are both independent.
    for x in loc:ed(7,x,0)
    ed(3,4,0)
    for i,j in combinations((5,6,7),2):ed(i,j,0)
    # close common-neighbor upper bounds on known compulsory edges
    if any(a&b for a,b in zip(Y,N)):continue
    bad=False
    for i,j in combinations(mko,2):
     nc=(Y[i]&Y[j]).bit_count();adj=Y[i]>>j&1
     if nc>2-adj:bad=True;break
     if nc==2:ed(i,j,0)
     if nc==2-adj:
      for k in mko:
       if k in(i,j):continue
       if Y[i]>>k&1 and not Y[j]>>k&1:ed(j,k,0)
       if Y[j]>>k&1 and not Y[i]>>k&1:ed(i,k,0)
    if bad or any(a&b for a,b in zip(Y,N)):continue
    yield (sr,tuple(sorted(loc)),tuple(sorted(qt)),di,cc,dj,rr),(sg,Y,N)
