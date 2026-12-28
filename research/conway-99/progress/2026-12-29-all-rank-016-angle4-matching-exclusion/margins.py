import runpy
from pathlib import Path
from itertools import combinations
from collections import Counter
from functools import lru_cache
p=runpy.run_path(str(Path(__file__).with_name('extension.py')));bt=p['bt'];init=p['init']
h234=runpy.run_path(str(Path(__file__).with_name("charge.py")))
@lru_cache(None)
def ffs(k,id):
 u,v=p["p"]["elig"](k)[id]; Q=p["p"]["Q"];r=Q["root"](k);ff=[]
 for j,x in enumerate((u,v)):
  sel=r[x];b=[0]*28;c=4+12*j
  for i in range(16):
   if i in sel:b[sel.index(i)]=1 if i<8 else -1
   else:b[c]=1 if i<8 else -1;c+=1
  ff.append(b)
 return ff
def material(k,id,G,N0=None,strong=False):
 y0,hi,ss,pm0,can=init(k,id);L=len(G)
 shifts=[(a,b)for a in (0,1)for b in (2,3)if not(G[a]>>b&1)]
 def signed(m):return [0]+[(m>>b&1)-(m>>a&1)for a,b in shifts]
 y=[v0+[signed(m)[i]for m in G[28:]] for i,v0 in enumerate(y0)]
 pm=[[sum(1<<j for j,z in enumerate(v)if z==sg)for sg in (1,-1)]for v in y]
 sat=[sum(1<<j for j in range(L)if j!=i and (G[i]&G[j]).bit_count()==2-(G[i]>>j&1))for i in range(L)]
 ins=[[sum((G[z]&S).bit_count()for z in bt(S))//2 for S in P]for P in pm]
 Bs=h234["extra"](k,id,G,pm,ffs(k,id))
 if Bs is None:return None
 vk=[];co=[]
 for m,ys in (N0 if N0 is not None else can):
  for mm in (m,m|(1<<(L-1)))if N0 is not None else(m,):
   B=list(bt(mm)); 
   if any(mm&sat[j]for j in B)or any((mm&G[j]).bit_count()>2-(mm>>j&1)for j in range(L)):continue
   if any((max((mm&S).bit_count()for S in pm[h])>2*ss[h]//5 if not yy else (ins[h][int(yy<0)]+(mm&pm[h][int(yy<0)]).bit_count()>hi[h]or(mm&pm[h][int(yy>0)]).bit_count()>hi[h]+4))for h,yy in enumerate(ys)):continue
   if not h234["word"](Bs,mm,G):continue
   vk.append((mm,ys));co.append(B)
 rhs={};cut={};rhs[(0,)]=99-L
 for i in range(L):rhs[(1,i)]=14-G[i].bit_count()
 for i,j in combinations(range(L),2):
  c=2-(G[i]>>j&1)-(G[i]&G[j]).bit_count()
  if c:rhs[2,i,j]=c
 for h,Y in enumerate(y):
  for t in range(2):
   sh=pm[h][t];rhs[3,h,t]=ss[h]-sh.bit_count();cut[4,h,t]=hi[h]-ins[h][t]
  for i,si in enumerate(Y):
   for t in range(2):
    if si and si!=(1-2*t):continue
    mx=hi[h] if si else 2*ss[h]//5;cut[5,h,i,t]=mx-(G[i]&pm[h][t]).bit_count()
 # For a true 234 all six positive sites are already named. Require names of negative sites and the exact squared positive-incidence deficit across the exterior.
 for j,(a,b,P,N,re,Y) in enumerate(Bs if strong else []):
  rhs[7,j]=28-N.bit_count()
  rhs[8,j]=re
  for i,yi in enumerate(Y):rhs[9,j,i]=(G[i]&P).bit_count()+4*(1+yi)-(G[i]&N).bit_count()
 trip=Counter(t for B in co for t in combinations(B,3))
 for t,n in trip.items():
  if n<2:continue
  # each named triple has at most one common neighbor in the entire graph. Ones in H have already filtered all candidate rows.
  cut[6,*t]=1
 rows={key:j for j,key in enumerate([*rhs,*cut])};ia=[];ic=[];iv=[];pairsup={k:[]for k in rhs if k[0]==2}
 for j,((m,ys),B) in enumerate(zip(vk,co)):
  col={(0,):1}
  for i in B:col[1,i]=1
  for i,z in combinations(B,2):
   col[2,i,z]=1;pairsup[2,i,z].append(j)
  for tr in combinations(B,3):
   if trip[tr]>=2:col[6,*tr]=1
  for h,yy in enumerate(ys):
   if yy:
    t=int(yy<0);col[3,h,t]=1;col[4,h,t]=(m&pm[h][t]).bit_count()
    for i in B:
     if y[h][i] in (0,yy):col[5,h,i,t]=1
  for h,(a,b,P,N,re,Y) in enumerate(Bs if strong else []):
   isneg=int(bool((m>>a&1)or(m>>b&1)))
   l=(m&P).bit_count()-isneg
   col[7,h]=isneg;col[8,h]=l*(l-1)//2
   if isneg:
    for i in B:col[9,h,i]=1
  for row,w in col.items():
   if w:ia.append(rows[row]);ic.append(j);iv.append(w)
 cols=[[]for _ in vk];matrix=[[]for _ in rows]
 for i,j,x in zip(ia,ic,iv):
  assert x>0
  cols[j].append((i,x));matrix[i].append((j,x))
 return vk,min(pairsup.values(),key=len),matrix,cols,list(rhs.values())+list(cut.values()),len(rhs)
def add(g,m):return [v|(((m>>i)&1)<<len(g)) for i,v in enumerate(g)]+[m]
