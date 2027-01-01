from itertools import combinations,product
from collections import Counter
from pathlib import Path
import json
pc=int.bit_count
def loc(s):return [j for j in range(s.bit_length())if s>>j&1]
def sm(L):return sum(1<<j for j in L)
N=18
def test(B,pos,good,ch,price):
 nm=[14,13,11,5,6,1,2,8,0]
 # core U4 + B private5 + negative9 (all bishores)
 A=[0]*N
 for i,X in enumerate(nm):
  for j in loc(X):A[j]|=1<<(9+i);A[9+i]|=1<<j
 for j,r in enumerate(B,4):
  for i in loc(r):A[j]|=1<<(9+i);A[9+i]|=1<<j
 U=15;Dbit=3 # original unselected double contains0&1
 P=[U|1<<(4+pos[h]) for h in good];M=7<<9
 F=[[1 if p>>j&1 else -1 if M>>j&1 else 0 for j in range(N)]for p in P]
 prs=[(i,j,12*int(i==j)+2-(A[i]>>j&1)-pc(A[i]&A[j]))for i in range(N)for j in range(i+1)]
 pr={ (i,j):r for i,j,r in prs}
 def typ(H,p):# each f trace
  t=pc(H&p);s=pc(H&M)
  # exceptional outside core cannot have q>=3 on P due integer residual: n(y)=0 and z(y) in {0,-1}
  out=[]
  if t==0 and s<=4:out.append(1)
  if t in (1,2)and s==0:out.append(-1)
  if t<=1 and s<=3:out.append(0)
  return out
 allcol=[]
 possets=[[sm(co)for co in combinations(range(9),q)]for q in range(4)]
 for h,vs in enumerate(possets):
  for x,y in product(vs,vs):
   H=x|(y<<9);Q=H&U;wq=pc(Q)
   if wq>2 or wq==2 and Q!=Dbit:continue
   if any(pr[max(i,j),min(i,j)]<=0 for i,j in combinations(loc(H),2)):continue
   if any(pc(H&a)>2-int(bool(H>>j&1))for j,a in enumerate(A)):continue
   sig=list(product(*(typ(H,p)for p in P)))
   for f,g in sig:
    if f*g<0:continue
    if wq==2 and (f,g)!=(-1,-1):continue
    if ch==8 and f*g and not wq==2:continue
    allcol.append((H,f,g,h))
 idx={}
 rhs=[]
 def rr(k,b):idx[k]=len(rhs);rhs.append(b)
 rr('one',81)
 for i,j,need in prs:
  if need:rr((i,j),need)
 for k in range(2):
  rr(('npos',k),4);rr(('nneg',k),6)
  for j in range(N):rr(('Af',k,j),-4*F[k][j]-sum(F[k][v]for v in loc(A[j])))
 rr('extra',1);rr('PP',ch==10);rr('NN',1+(ch==10));nn=len(rhs)
 for i in range(3):rr(('3',i),1)
 price=dict(price)
 assert all(isinstance(v,int) and 0<=i<len(rhs) and (i<nn or v>=0)for i,v in price.items())
 target=sum(rhs[i]*v for i,v in price.items());assert target<0
 for j,(H,f,g,h)in enumerate(allcol):
  vals={'one':1, 'extra':int(pc(H&U)==2),'PP':int(f==g==1),'NN':int(f==g==-1),('3',0):int(h==3)}
  L=loc(H)
  for i in L:
   for k in L:
    if i>=k:vals[(i,k)]=1
  for k,x in enumerate((f,g)):
   vals['npos',k]=int(x==1);vals['nneg',k]=int(x==-1)
   vals['3',k+1]=int(x==0 and max(pc(H&P[k]),pc(H&M))>=3)
   for i in L:vals['Af',k,i]=x
  assert sum(price.get(idx[key],0)*v for key,v in vals.items() if v)>=0
 return len(allcol),len(price),-target

def make():
 # Local labels of the 9 negative sites: three triples, two doubles, three singles, one omitted-pin neighbour of none.
 nm=[14,13,11,5,6,1,2,8,0]; pos=[[j for j,t in enumerate(nm)if t>>i&1]for i in range(4)]
 neg=[sum(1<<x for x in u)for u in pos]
 def ok(x,y):return pc(x&y)<=2
 base=[sum(1<<i for i in u)for u in combinations(range(9),4)]
 base=[s for s in base if all(ok(s,t)for t in neg)]
 def walk(a,blk,sz):
  if len(blk)==5:
   if all(i==4 for i in sz):yield blk
   return
  for j in range(a,len(base)):
   s=base[j];ind=loc(s)
   if not all(ok(s,t) for t in blk):continue
   if not all(4-(4-len(blk))<=sz[k]+((s>>k)&1)<=4 for k in range(9)):continue
   if any(sum((p>>i)&(p>>j)&1 for p in (*neg,*blk))>=2 for i,j in combinations(ind,2)):continue
   yield from walk(j+1,blk+(s,),[x+((s>>k)&1)for k,x in enumerate(sz)])
 yield from walk(0,(),[pc(t)for t in nm])


def main():
 prices=iter(json.loads(Path(__file__).with_name('prices.json').read_text()))
 stats=Counter();cols=terms=0;gap=None
 for B in make():
  stats['full']+=1
  pos=[next(j for j,e in enumerate(B)if e>>h&1)for h in range(3)]
  if len(set(pos))!=3:continue
  good=[h for h,k in enumerate(pos)if not B[k]&24 and B[k]>>8&1]
  stats[len(good)]+=1
  for pair in combinations(good,2):
   for ch in (8,10):
    c,t,g=test(B,pos,pair,ch,next(prices));cols+=c;terms+=t;gap=g if gap is None else min(gap,g)
 assert next(prices,None) is None
 assert stats=={'full':128,0:14,1:74,2:40}
 assert cols>0 and terms>0 and gap>0
 print('PASS',dict(stats),'80 integer prices, columns / terms / smallest gap:',cols,terms,gap)
if __name__=='__main__':main()
