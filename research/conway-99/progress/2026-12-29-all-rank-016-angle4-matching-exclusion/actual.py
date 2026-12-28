import runpy
from pathlib import Path
from functools import lru_cache
from itertools import combinations,product
from collections import Counter
Q=runpy.run_path(str(Path(__file__).with_name('deck.py')));A,root,elig,bits,mov=[Q[z]for z in ('A','root','eligible','bits','mov')]
pairs=lambda q: combinations(q,2)
@lru_cache(None)
def outside():
 out=[]
 for k in range(3):
  for p,n in product(combinations(range(8),k),combinations(range(8,16),k)):
   m=sum(1<<i for i in p+n)
   if any((A[i]&m).bit_count()>2-(m>>i&1)for i in range(16)):continue
   if any((A[i]&A[j]).bit_count()>=2-(A[i]>>j&1)for i,j in pairs(p+n)):continue
   out.append(m)
 assert len(out)==113;return out
def setup(mode,u,v):
 maps=[];g=[0]*28; ff=[[0]*28 for _ in range(2)]
 for b,k in enumerate([u,v]):
  sel=root(mode)[k];x=4+12*b;mp=[-1]*16
  for i in range(16):
   if i in sel:mp[i]=sel.index(i)
   else:mp[i]=x;x+=1
  maps.append(mp)
  for i in range(16):
   x=mp[i];g[x]|=mov(A[i],mp);ff[b][x]=1 if i<8 else -1
 stamps=[list(map(lambda w:mov(w,mp),outside()))for mp in maps]
 cols=[]
 for i in range(28):
  if i<4:cols.append((i,g[i]));continue
  other=1 if i<16 else 0
  for z in stamps[other]:
   if (z&15)!=(g[i]&15):continue
   cols.append((i,g[i]|z))
 for x in stamps[0]:
  for y in stamps[1]:
   if x&15!=y&15:continue
   z=x|y
   if any((g[i]&z).bit_count()>2-(z>>i&1) for i in range(28)):continue
   if any((g[i]&g[j]).bit_count()>=2-(g[i]>>j&1)for i,j in pairs(bits(z))):continue
   cols.append((28,z))
 shifts=[(p,n)for p in (0,1)for n in (2,3)if not(g[p]>>n&1)]
 known=[[a-b for a,b in zip(*ff)]]
 for p,n in shifts:
  known.append([3*((i==p)-(i==n))-(g[i]>>p&1)+(g[i]>>n&1)-ff[0][i]-ff[1][i]for i in range(28)])
 assert all(max(map(abs,a))==1 for a in known)
 hi=[3]+[4]*len(shifts);ss=[12]+[13]*len(shifts);pm=[[sum(1<<i for i in range(28)if a[i]==s)for s in(1,-1)]for a in known]
 new=[];sg=[]
 for i,m in cols:
  ys=[a[i]for a in known]if i<28 else [0]+[(m>>n&1)-(m>>p&1)for p,n in shifts]
  if i==28 and any(max((m&b).bit_count()for b in pm[k])>2*ss[k]//5 if y==0 else max((m&pm[k][int(y<0)]).bit_count()-hi[k],(m&pm[k][int(y>0)]).bit_count()-4-hi[k])>0 for k,y in enumerate(ys)):continue
  if i<28 and any((m&b).bit_count()>2-(m>>j&1)for j,b in enumerate(g)if i!=j):continue
  new.append((i,m));sg.append(ys)
 return g,known,hi,ss,pm,new,sg
def matrix(*args):
 g,known,hi,ss,pm,cols,sg=setup(*args)
 ids={};gi={};Aeq=[];Ar=[];Ac=[];Beq={};Aineq=[];Br=[];Bc=[];Bineq={}
 def row(q,v):ids[q]=len(ids);Beq[q]=v
 def cut(q,v):gi[q]=len(gi);Bineq[q]=v
 def e(q,n): 
  if n:Ar.append(ids[q]);Ac.append(j);Aeq.append(n)
 def le(q,n):
  if n:Br.append(gi[q]);Bc.append(j);Aineq.append(n)
 for i in range(29):row(('n',i),1 if i<28 else 71)
 for i in range(28):row(('d',i),14)
 for i,k in pairs(range(28)):row(('c',i,k),2)
 for i in range(4,16):
  for k in range(16,28):row(('s',i,k),0)
 for k,a in enumerate(known):
  for t in (1,-1):row(('b',k,t),ss[k]);cut(('e',k,t),hi[k])
  for i in range(28):
   row(('h',k,i),-4*a[i])
   for t in ((a[i],)if a[i]else(1,-1)):cut(('m',k,i,t),hi[k]if a[i]else 2*ss[k]//5)
 for j,((i,m),ys) in enumerate(zip(cols,sg)):
  l=list(bits(m));e(('n',i),1)
  for x in l:e(('d',x),1)
  for a,b in pairs(l):e(('c',a,b),1)
  if i<28:
   for x in l:
    if x>i:e(('c',i,x),1)
    if 4<=i<16<=x:e(('s',i,x),1)
    if 4<=x<16<=i:e(('s',x,i),-1)
  for k,y in enumerate(ys):
   if y:
    e(('b',k,y),1)
    le(('e',k,y),sum(known[k][x]==y and x<i for x in l))
    for x in l:
     e(('h',k,x),y)
     if known[k][x] in (0,y):le(('m',k,x,y),1)
 return ((len(ids),len(cols)),Ar,Ac,Aeq,list(Beq.values())),((len(gi),len(cols)),Br,Bc,Aineq,list(Bineq.values())),cols
