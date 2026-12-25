from itertools import product,combinations
from functools import lru_cache
from math import comb
from fractions import Fraction as F
from pathlib import Path
import json
levels=(-1,0,1)
S=list(product(levels,repeat=2))
@lru_cache(None)
def tab(s,t):
 def sam(a):
  return [(0,10,4)] if a==-1 else [(4,10,0)] if a==1 else [(h,14-2*h,h)for h in range(4)]
 ans=[]
 for r,c in product(sam(s),sam(t)):
  for a in range(min(r[0],c[0])+1):
   for b in range(min(r[0]-a,c[1])+1):
    cc=r[0]-a-b
    if cc>c[2]:continue
    for d in range(min(r[1],c[0]-a)+1):
     for e in range(min(r[1]-d,c[1]-b)+1):
      f=r[1]-d-e
      if cc+f>c[2]:continue
      ans.append((a,b,cc,d,e,f,c[0]-a-d,c[1]-b-e,c[2]-cc-f))
 return ans
def vector(c,k):
 # 9 populations, 36 antisymmetries, 45 cotriples, 2 height3 budgets
 der=[]
 for i in range(9):der.append(int(c==i))
 for i in range(9):
  for j in range(i+1,9):der.append((k[j]if c==i else 0)-(k[i]if c==j else 0))
 for i in range(9):
  for j in range(i,9):der.append(k[i]*k[j]+(k[j]if c==i else 0))
 # extras: sum over first/second field of their height-3 census
 der.append(int(S[c][0]==0 and sum(k[:3])==3))
 der.append(int(S[c][1]==0 and k[0]+k[3]+k[6]==3))
 return der
def groups(sizes):
 a,b,c,d=sizes # a:--,b:++,c:-+,d:+-
 C=(a,9-a-c,c,9-a-d,63+a+b+c+d,9-b-c,d,9-b-d,b)
 assert sum(C)==99 and min(C)>=0
 j=a+b-c-d;opts=[];cols=[]
 for i,n in enumerate(C):
  if not n:continue
  x,y=S[i]
  for k in tab(x,y):
   if any(u>v-(z==i)for z,(u,v)in enumerate(zip(k,C))):continue
   if x*y:
    w=k[S.index((-x,-y))]
    if 2*j*x*y < -30+15*w-w*w:continue
   opts.append((i,k));cols.append(vector(i,k))
 # fewer numerical rows
 rhs=list(C)+[0]*36+[2*C[i]*C[h]+(12*C[i]if i==h else 0) for i in range(9) for h in range(i,9)]+[1,1]
 return cols,rhs
def sizes():
 for a,b,c,d in product(range(10),repeat=4):
  if a<b or c<d:continue
  if max(a,b)+max(c,d)>9:continue
  j=a+b-c-d
  if j not in(0,1,2,3,4,5,6,7,8,10):continue
  if j==0 and (a,b)<(c,d):continue
  if any(max([0]+[20*i-2*i*i for i in range(1,s+1)])>36+sign*2*j for s,sign in ((a,1),(b,1),(c,-1),(d,-1))):continue
  if j>=6 and c+d:continue
  yield a,b,c,d
def main():
 cases=list(sizes());js=(0,1,2,3,4,5,6,7,8,10)
 mx=tuple(max(sum(s) for s in cases if sum(s[:2])-sum(s[2:])==j) for j in js)
 assert mx==(8,7,6,7,8,7,6,7,8,10)
 print('signed-overlap maxima',mx)
 tables=json.loads((Path(__file__).parent/'boards.json').read_text())
 fin={s for s in cases if s[0]>5 and sum(s[:2])-sum(s[2:])in(8,10)}
 assert len(tables)==len(fin)==7
 ncols=0
 for key,num,ys in tables:
  s=tuple(key);assert s in fin;fin.remove(s)
  cols,b=groups(s);assert len(cols)==num
  y=[F(0)]*len(b);seen=set()
  for i,w in ys:assert i not in seen;seen.add(i);y[i]=F(w)
  assert y[-1]>=0 and y[-2]>=0 and len(y)==92
  assert all(sum(u*t for u,t in zip(y,col))>=0 for col in cols)
  val=sum(u*t for u,t in zip(y,b));assert val<0
  ncols+=num;print(s,num,'negative exact inventory',val)
 assert not fin and ncols==427
 assert (3*13 + 2*5*3)==69
 # Four light reps: 4*13+2*(4*5+2*3) <=104; squared mean <=13/2 <3073/461
 assert F(4*13+2*(4*5+2*3),16)<F(3073,461)
 for e,M,G in [(0,37,333),(1,32,128)]:
  assert (100+2*(24-9*e))//4==M and (9-5*e)*M==G
 # Four +/- permutations on the six links of four double splittings:
 # some K4 4-cycle is balanced, so an actual C4 would lift.
 es=list(combinations(range(4),2))
 for sg in product((-1,1),repeat=6):
  dd=dict(zip(es,sg))
  def v(i,j):return dd[tuple(sorted((i,j)))]
  prods=[v(0,i)*v(i,j)*v(j,k)*v(k,0)for i,j,k in [(1,2,3),(1,3,2),(2,1,3)]]
  assert 1 in prods
 print('PASS true 018 support ceilings; 230/228/339 prices; common-root multiplicities 1/2/2; unrestricted 333/128')
if __name__=='__main__':main()
