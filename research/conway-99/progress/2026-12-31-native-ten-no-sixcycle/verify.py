from pathlib import Path
from itertools import combinations as C,combinations_with_replacement as CR
from collections import Counter
from math import comb
import runpy,json
P=Path(__file__).resolve().parent;es=list(C(range(10),2))
def isedge(i,j):return (i<6 and j<6 and (i-j)%6 in (1,5))
def sizes(i,j):return 22 if i==j else 1 if isedge(i,j)else 8
def exact(A,cert):
 # Give the four isolates names in consecutive order on the high stations.
 marks=[];p=6
 for a in sorted(A):
  k=a.bit_count()-2;assert k>=0
  marks.append(a|(((1<<k)-1)<<p));p+=k
 assert p==10 and len(marks)==22
 tags=sorted(set(marks));h=len(tags);L=[marks.count(x)for x in tags]
 if 'gram'in cert:
  y=cert['gram'];assert len(y)==10 and all(type(x)==int for x in y)
  H=[[22 if i==j else -5 if isedge(i,j)else 4 for j in range(10)]for i in range(10)]
  T=[4]*6+[-5]*4
  score=27*sum(a*b*H[i][j]for i,a in enumerate(y)for j,b in enumerate(y))+(sum(a*b for a,b in zip(y,T)))**2
  score-=sum(sum(a*(9*(m>>i&1)-2)for i,a in enumerate(y))**2 for m in marks)
  assert score<0;return 'gram',-score
 def count(mask):return sum((m&mask)==mask for m in marks)
 E=[('b',0,77)]
 for i in range(10):E.append(('b',1<<i,22-count(1<<i)))
 for i,j in es:
  mask=1<<i|1<<j;E.append(('b',mask,sizes(i,j)-count(mask)))
 for t in range(h):
  E.append(('t',t,14*L[t]))
  for i in range(10):
   if tags[t]>>i&1==0:E.append(('f',(t,i),4*L[t]))
 for t,u in CR(range(h),2):
  if t!=u:E.append(('p',(t,u),2*L[t]*L[u]))
  elif L[t]>1:E.append(('p',(t,t),2*comb(L[t],2)))
 B=[]
 for tri in C(range(10),3):
  K=sum(1<<i for i in tri);e=any(isedge(i,j)for i,j in C(tri,2));z=count(K)
  B.append(('b',K,(1 if e else 4)-z))
  if not e:B.append(('-',K,z-3))
 R=[];tot=0
 for name,arr in [('eq',E),('bd',B)]:
  pairs=cert[name];assert len({i for i,a in pairs})==len(pairs)
  for i,a in pairs:
   assert type(i)==type(a)==int and 0<=i<len(arr)and a!=0 and(name=='eq'or a>0)
   k,t,r=arr[i];R.append((k,t,a));tot+=a*r
 assert tot<0
 masks=[m for m in range(1024)if (m&63).bit_count()==(m>>6).bit_count()]
 cols=0
 for S in CR(range(h),4):
  cnt=Counter(S)
  if any(v>L[k]for k,v in cnt.items()):continue
  ban=0
  for k in cnt:ban|=tags[k]
  base=0;bf=[]
  for k,t,a in R:
   if k=='b' or k=='-':bf.append((t,a if k=='b'else -a))
   elif k=='t':base+=a*cnt[t]
   elif k=='f':
    c,i=t
    if cnt[c]:bf.append((1<<i,a*cnt[c]))
   else:
    c,u=t;base+=a*(comb(cnt[c],2)if c==u else cnt[c]*cnt[u])
  for m in masks:
   if m&ban:continue
   price=base+sum(a for t,a in bf if m&t==t);assert price>=0
   cols+=1
 return 'price',cols,len(R),-tot
def main():
 a=runpy.run_path(str(P/'coverage.py'))['make']();Q=json.loads((P/'prices.json').read_bytes());assert set(Q)==set(map(str,range(41)))and len(a)==41
 out=[exact(A,Q[str(i)])for i,(_,A)in enumerate(a)]
 gram=[r for r in out if r[0]=='gram'];prices=[r for r in out if r[0]=='price']
 print('PASS 41 full anchor populations:',len(gram),'negative whole-22 Gram,',len(prices),'outside four-block prices;',sum(r[1]for r in prices),'columns,',sum(r[2]for r in prices),'terms; minimum strict deficits',min(r[1]for r in gram),min(r[3]for r in prices))
if __name__=='__main__':main()
