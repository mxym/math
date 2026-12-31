"""Rank-free check of the empty three-pair type and of the square bank."""
from itertools import combinations,product
from pathlib import Path
import json
def get(b,n=4):
 # Physical roots coded plus=0, minus=1. Tags in an indexed refinement.
 def a(i,j):
  if i==j:return 0
  return (b >> tuple(combinations(range(n),2)).index(tuple(sorted((i,j)))) )&1
 cats=[]
 def add(ci,own,s,near,status,tag,count):
  W=[int(ci==t) for t in range(4)]+[int((own,s)==(i,k)) for i in range(n)for k in range(2)]+[int(h==0)for h in status]
  V=[int(t in near)for t in range(4)]
  for i,k in product(range(n),range(2)):
   raw={0:0,1:1,2:4*int(k!=s)}[status[i]]
   V.append(raw-sum(int((t//2)==k)for t in near))
  V.extend(3*int(h==1)for h in status);assert min(V)>=0
  cats.append((W,V,tag,count))
 for t in range(4):add(t,-1,t//2,tuple(u for u in range(4) if u//2!=t//2),[2]*n,('s',t),1)
 for i in range(n):
  for s in range(2):
   for t in range(2*(1-s),2*(1-s)+2):add(-1,i,s,(t,),[2 if j==i else 1 for j in range(n)],('tip',i,s,t),2)
   add(-1,i,s,(),[2 if j==i else 1-a(i,j)for j in range(n)],('lone',i,s),1)
 for t in range(4):add(-1,-1,-1,(t,),[1]*n,('ss',t),10-2*n)
 for t,u in product(range(2),range(2,4)):add(-1,-1,-1,(t,u),[1]*n,('cap',t,u),1)
 for pat in product(range(2),repeat=n):add(-1,-1,-1,(),pat,('bulk',*pat),None)
 priv=[i for i,(_,_,tag,_)in enumerate(cats) if tag[0]=='lone']
 sz=[1]*4+[5]*(2*n)+[15]*n+[1]*len(priv)
 cols=[]
 for i,(w,v,tag,_) in enumerate(cats):
  wm=w+[int(i==l)for l in priv];J=[j for j,l in enumerate(priv) if not(tag[0]=='s' or (i in priv and tag[1]==cats[l][2][1]))]
  for z in range(1<<len(J)):
   sel=[J[h] for h in range(len(J))if z>>h&1]
   if any(sum(cats[priv[t]][0][u]for t in sel)>v[u]for u in range(len(w))):continue
   cols.append((wm,v+[int(h in sel)for h in range(len(priv))],i))
 labels=[('total',0)];rhs=[99]
 for j in range(len(sz)):
  labels.append(('s',j));rhs.append(sz[j])
  for k in range(j,len(sz)):
   labels.append(('q',j,k));rhs.append(2*sz[j]*sz[k])
   if j!=k:labels.append(('a',j,k));rhs.append(0)
 for i,(_,_,_,v)in enumerate(cats):
  if v is not None:labels.append(('c',i));rhs.append(v)
 return labels,rhs,cols
def calc(l,w,v,i):
 a,b,*k=l
 if a=='total':return 1
 if a=='s':return w[b]
 if a=='c':return int(b==i)
 c,=k
 return (v[b]*v[c]+v[b]*w[c]-12*w[b]*w[c])if a=='q'else (v[b]*w[c]-w[b]*v[c])

def main():
 l,r,c=get(0,3); price={int(j):v for j,v in json.loads(Path(__file__).with_name('price.json').read_text()).items()}
 gap=sum(r[j]*v for j,v in price.items())
 assert (len(l),len(c),len(price),gap)==(411,357,74,295)
 assert max(sum(a*calc(l[j],*z)for j,a in price.items())for z in c)==0
 t=tuple(combinations(range(3),2)); good=[]
 for b in range(8):
  e=[p for h,p in enumerate(t)if b>>h&1]
  d=[sum(i in p for p in e)for i in range(3)]
  q=[5*int((i,j)in e)-2*sum(all(tuple(sorted((a,k)))in e for a in (i,j)) for k in set(range(3))-{i,j}) for i,j in t]
  if min(q)>=0 and b:good.append(len(e))
 assert sorted(good)==[1,1,1,3]
 print('PASS: exact 411 rows, 357 station columns, 74 multipliers, margin 295; three single-heavy labelings or the all-heavy labeling only.')
if __name__=='__main__':main()
