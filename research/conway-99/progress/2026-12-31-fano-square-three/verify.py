"""Exact station moment certificate for four Fanos on one common square."""
from itertools import combinations,product,permutations
from pathlib import Path
import json
C=tuple(combinations(range(4),2))
def adj(m,i,j):return int(i!=j and bool(m>>C.index(tuple(sorted((i,j))))&1))
def canonical(m):return min(sum(adj(m,p[i],p[j])<<s for s,(i,j) in enumerate(C)) for p in permutations(range(4)))
def first():
 viable=set()
 for b in range(64):
  bs=[sum(adj(b,i,j)for j in range(4))for i in range(4)]
  q=[5*adj(b,i,j)-2*sum(adj(b,i,k)*adj(b,j,k)for k in range(4))for i,j in C]
  if min(q)<0 or sum(15-2*d for d in bs)-sum(q)>43:continue
  viable.add(canonical(b))
 assert viable=={canonical(b)for b in [11,12,63]}
 return viable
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
if __name__=='__main__':
 first()
 prices=json.loads(Path(__file__).with_name('prices.json').read_text())
 for b,n,t,gap in [(11,621,103,8920),(12,689,111,182),(63,236,73,8616)]:
  labels,rhs,cols=get(b);ww=[(int(j),a)for j,a in prices[str(b)].items()];room=sum(rhs[j]*a for j,a in ww)
  assert (len(labels),len(cols),len(ww),room)==(637,n,t,gap)
  assert max(sum(calc(labels[j],w,v,i)*a for j,a in ww)for w,v,i in cols)==0
  print(b,len(cols),len(ww),room)
 print('PASS: every cluster graph checked; no shared four-Fano square')
