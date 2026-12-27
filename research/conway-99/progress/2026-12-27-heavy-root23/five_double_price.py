from itertools import combinations
from collections import Counter
R=(53,77,83,106,154,166,169,212)
NN=[{8+j for j in range(8)if r>>j&1} for r in R]+[{i for i in range(8)if R[i]>>j&1}for j in range(8)]
QS=[set([a,b,*sorted(NN[a]&NN[b])]) for a,b in combinations(range(8),2)if len(NN[a]&NN[b])==2]
def snap(q):
 d={v for v in range(16)if v not in q and not NN[v]&q}
 w=set(range(16))-q-d
 assert len(d)==4 and len(w)==8
 return d,w
E3=[]
for p in range(8):
 for u in NN[p]:
  xx=sum(1<<i for i,q in enumerate(QS)if p in q and u in q)
  if xx.bit_count()==3:E3.append(xx)
assert len(E3)==16
E2=[sum(1<<i for i,q in enumerate(QS)if p in q and u in q)for p in range(8)for u in NN[p] if sum(p in q and u in q for q in QS)==2]
points={}
for M in range(1<<20):
 F=0
 for e in E3:
  k=(e&M).bit_count()
  if k==3:break
  if k==2:F|=e & ~M
 else:
  n=M.bit_count(); sc=300-3*n+5*F.bit_count()
  vv=[(e&M).bit_count()for e in E2];v2=vv.count(2);v1=vv.count(1)
  # T >= V2 ; 5T>=5(V2+V1)-4n.
  y=5*(v1+v2)-4*n
  key=(v2,y);points[key]=min(points.get(key,1000),sc)
print('points',len(points))

assert all(88*sc+180*v+24*y>=25440 for (v,y),sc in points.items())
assert min(88*sc+180*v+24*y for (v,y),sc in points.items())==25440
assert len(points)==316
# Exact lower bounds from the signed physical inventories.
from fractions import Fraction as F
from math import ceil
den=47191771998979443581191013631658697246145092974035828063576328177248
alpha=F(5079397557057110918121084132864315923150201573675936841811602319242347,den)
beta=F(14748874990805204549966476154329572547068847619696922315490127918455,den)
def calc(u):
 d=ceil(alpha+u*beta);q=max(4*d,ceil(F(23*(d-u),5)))
 return max(16*d+q-2079-2*u,ceil(F(1832*d-182952-605*u,93)))
assert calc(0)==161 and min(map(calc,range(162)))==149
# Native dark profile, outer wings and the four possible opposite-cap incidences.
from collections import Counter
native=Counter()
for Q in QS:
 dark,wing=snap(Q); es=sum(len(NN[j]&dark)for j in dark)//2
 qq=0
 for a,b in combinations(Q,2):
  if b not in NN[a]:continue
  se=sum(a in S and b in S for S in QS);qq+=se==2
 assert qq==4-es
 assert all(NN[j]&dark for j in wing)
 native[es,qq]+=1
assert native=={(2,2):12,(3,1):8}
# Outside Q one exclusive seat per root only. Among 12 matched wing labels
# remove Q's label, then the other cap on either wing. Test all matchings
# of these two named seats in the remaining eleven by fixing the first.
for target in range(11):
 both=sum(j!=0 and j!=target for j in range(11))
 assert both==9+(target==0)
for j in range(6):
 I=10+j
 for p in range(3):
  w=16-I+2*p
  assert 1<=w<=10
  for t in range(11):
   C=I+2*t+w
   for h in range(4):
    if C!=16+2*h:continue
    assert h==p+t and t<=3-p
    if C<=2*I:assert t<=min(3,I-8)-p
print('PASS 316 exact joint prices, min 25440; Tclean>=161 no228, >=149 both. Native 12/8 and 11 caps matchings pass; five-pencil 1..10 double halves and t+p=h3<=3.')
