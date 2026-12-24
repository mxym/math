from itertools import product
from collections import Counter
def match(t):
 if not t:yield ();return
 for j in range(1,len(t)):
  for z in match(t[1:j]+t[j+1:]):yield ((t[0],t[j]),)+z
S=tuple(range(6));M=list(match(S));assert len(M)==15
def cover(f,m,sign):
 return {tuple(sorted((2*a+int(f[a]!=sign),2*b+int(f[b]!=sign)))) for a,b in m}
X=(1,)*6
P=((0,1),(2,3),(4,5))
controls=(P,((0,1),(2,4),(3,5)),((0,2),(1,4),(3,5)))
C=Counter()
for N in controls:
 A=cover(X,P,1);B=cover(X,N,-1)
 for z in product((-1,1),repeat=6):
  d=z.count(-1)
  for n1,n2 in product(M,repeat=2):
   a=cover(z,n1,1);b=cover(z,n2,-1)
   eq=len(A&a)+len(B&b);opp=len(A&b)+len(B&a);r=3-d+eq-opp
   assert eq<=2*((6-d)//2) and opp<=2*(d//2)
   if d==2 and eq==4:assert opp==2
   if r in (4,5):assert opp==0
   if r==3 and opp:assert d==2 and (eq,opp) in ((3,1),(4,2))
   C[r,d,eq,opp]+=1
assert sum(C.values())==43200
for r in (3,4,5):print(r,sorted((d,i,j,n)for (t,d,i,j),n in C.items()if t==r))
unit=lambda p:min((p*p-10*p+33)//5,p//2)
assert [unit(p)for p in range(6,12)]==[1,2,3,4,5,5]
t=[]
for s in (27,29,31,33):
 p=(s-11)//2
 t.append((((p-3)//2)*(s-9)//2,((p-1)//2)*(s-23)//2))
assert t==[(18,6),(30,12),(33,16),(48,25)],t
print("PASS 43,200 sign/matching boards, unit isolated-edge and nonunit tagged receipt coefficients",t)
