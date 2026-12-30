from itertools import combinations,permutations
from math import gcd
from functools import reduce
from collections import Counter
def profiles():
 T={}
 T['B']={0:17,15:3,240:3,**{1<<i|1<<j:5 if i//4==j//4 else 1 for i,j in combinations(range(8),2)}}
 T['C']={0:31,**{1<<i|16<<j:3 for i in range(4)for j in range(4)},**{i:3 for i in [85,90,165,170]},**{i:1 for i in [53,83,92,106,154,166,169,197]}}
 for t in [0,1]:
  q={0:17 if t else 14};q.update({1<<i|16<<j:(1 if i==j else 6)if t else 7 for i in range(4)for j in range(4)if t or i!=j})
  if t:q.update({a|16*(15^a):1 for a in range(16)if a.bit_count()==2})
  else:q[255]=1
  T['K'+str(t)]=q
 return T
def permask(m,p):return sum(1<<p[i]for i in range(8)if m>>i&1)
def classes(q):
 aut=[p for p in permutations(range(8)) if all(q.get(permask(b,p))==v for b,v in q.items())];seen=set()
 for b in range(256):
  if b not in seen:
   o={permask(b,p)for p in aut};assert not(o&seen);seen|=o;yield b,o
 assert len(seen)==256
def psd(H):
 while H:
  a=H[0][0]
  if a<0 or (a==0 and any(H[0])):return False
  if a:
   H=[[a*H[i][j]-H[i][0]*H[j][0]for j in range(1,len(H))]for i in range(1,len(H))];g=reduce(gcd,(n for r in H for n in r),0)
   if g>1:H=[[n//g for n in row]for row in H]
  else:H=[row[1:]for row in H[1:]]
 return True
def prim(row,h):
 g=reduce(gcd,row,abs(h)) or 1
 return [a//g for a in row],h//g
class Model:
 def __init__(self,q,s):
  self.q=q;m=self.m=sorted(q);self.s=s;self.u=u=[[sum(q[b]for b in m if b>>i&b>>j&1)if i<8 and j<8 else 22 if i==j else 1 if s>>min(i,j)&1 else 8 for j in range(9)]for i in range(9)]
  self.H=H=[[(9*c-44)//7 for c in z]for z in u];self.phase='gram'
  if not psd(H):return
  self.lo=lo=[];self.hi=hi=[]
  for b in m:
   good=[]
   for x in [0,1]:
    y=[9*((b>>i)&1)-2 for i in range(8)]+[9*x-2];good.append(psd([r+[t]for r,t in zip(H,y)]+[y+[28]]))
   lo.append(0 if good[0] else q[b]);hi.append(q[b]if good[1]else 0)
  self.phase='station'
  if any(a>b for a,b in zip(lo,hi)):return
  self.phase='model';A=self.A=[]
  def eq(row,h):A.extend([(row,h),([-a for a in row],-h)])
  eq([1]*len(m),22)
  for i in range(8):eq([b>>i&1 for b in m],u[8][i])
  for i,j in combinations(range(8),2):
   v=[b>>i&b>>j&1 for b in m];t=min(u[8][i],u[8][j],u[i][j]);l,h=(3,4)if t==8 else(0,1);A.extend([(v,h),([-a for a in v],-l)])
 def cut(self,a,d):
  assert 0<=a<9 and len(d)==8 and all(type(z)==int for z in d)
  ix=[i for i in range(9)if i!=a];u=self.u;H=self.H;m=self.m;q=self.q
  # 27 H - 81 n + h h^t +18(u 1^t +1 u^t)-88J
  h=sum(d[i]*d[j]*(27*H[ii][jj]+H[a][ii]*H[a][jj]+18*(u[a][ii]+u[a][jj])-88)for i,ii in enumerate(ix)for j,jj in enumerate(ix))
  if a==8:
   r=[81*sum(d[i]*(b>>i&1)for i in range(8))**2 for b in m]
  else:
   # subtract the contribution to n from the known core, and keep the cross term linear; X diagonal is fixed.
   vals=[sum(d[i]*(b>>ii&1)for i,ii in enumerate(ix)if ii!=8)for b in m]
   h-=81*sum(q[b]*(b>>a&1)*x*x for b,x in zip(m,vals))+81*d[-1]**2*u[a][8]
   r=[162*d[-1]*(b>>a&1)*x for b,x in zip(m,vals)]
  return prim(r,h)

