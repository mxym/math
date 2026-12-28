from math import comb
from functools import cache
@cache
def enough(t,a,b):
 # Put at most 2*binom(a,2) common-neighbour uses among t-2b negative singleton sites and b negative double sites.
 # DP maximizes weighted hits at exact used pair capacity. No realization is assumed.
 p={0:0};cap=2*comb(a,2)
 for w in [2]*b+[1]*(t-2*b):
  q={}
  for k in range(min(a,4)+1):
   for r,s in p.items():
    j=r+comb(k,2)
    if j<=cap:q[j]=max(q.get(j,-1),s+w*k)
  p=q
 return max(p.values())>=8*a
rows=[]
for t in range(1,14):
 opts=[(a,b) for a in range(6) for b in range(a+1) if 2*a<=t and enough(t,a,b) and enough(t,b,a)]
 for a,b in opts:rows.append((2*(t+a+b),t,a,b))
assert max(rows)==(34,13,2,2)
assert [z for z in rows if z[0]>32]==[(34,13,2,2)]
assert max(r[0]for r in rows if r[1]<=12)==32
# b,d the lone missing opposite edge in the 3-edge diagram (a,b,c,d).
sg=(2,2,-2,-2);P=((0,0,1,1),(0,0,1,0),(1,1,0,0),(1,0,0,0))
sub=lambda i,x:3*int(i==x)-P[i][x]
g=tuple(sg[i]-sub(i,1)+sub(i,3)for i in range(4))
assert g==(1,-1,-1,1)
assert sum(P[i][j]for i in (0,3)for j in (1,2))==1
assert 34+42-56==20 and 46+2*2+34-2*(14+14)==28
assert 4*23+2*(2*2+4*(-5))==60 and (60-2*28)//2==2
for e in range(4):
 E=130-4*e;M=70-9*e
 assert 77-E+M==17-5*e
print("PASS distance <=34; sole >32",max(rows),"P4->one marked e=1 neutral020; C4->two marked independent-positive 228s; 17-5e-W blind identity.")
