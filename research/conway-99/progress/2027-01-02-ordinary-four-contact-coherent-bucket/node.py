from itertools import combinations,product
import itertools as it
allv=65535
n=int.bit_count
def bits(m): return tuple(j for j in range(m.bit_length())if m>>j&1)
def bm(s):return sum(1<<e for e in s)
D=[43,86,89,101,149,172,178,202]
G=[u<<8 for u in D]+[bm(i for i,v in enumerate(D)if v>>j&1)for j in range(8)]
def model(c,m):
 f=[(k&m,k&(allv^m))for k in c];n0=len(f);hs=list(map(int.__or__,[0]*16,G));mm=range(16)
 pairs=list(it.combinations(range(n0),2));eq={};ds=[];cs=[]
 def add(k,tar):eq[k]=len(ds);ds.append(tar)
 add(('vol',),83)
 for i in mm:
  add(('deg',i),10)
  for j in range(i):add(('co',j,i),2-(G[i]>>j&1)-n(G[i]&G[j]))
 for j,(p,q) in enumerate(f):
  for sg in [0,1]:
   add(('sz',j,sg),6)
  for i in mm:add(('f',j,i),-4*((p>>i&1)-(q>>i&1))-n(p&G[i])+n(q&G[i]))
 for i,j in pairs:
  for sg in (0,1):add(('pair',i,j,sg),1-n(f[i][sg]&f[j][sg]))
 D8=lambda i,j:n(G[i]&G[j])==1
 EX=[0]+[1<<x|1<<y for x in range(8)for y in range(8,16)]+[1<<i|1<<j|1<<x|1<<y for i,j in it.combinations(range(8),2)if D8(i,j)for x,y in it.combinations(range(8,16),2)if D8(x,y)and all(n(G[v]&(1<<i|1<<j|1<<x|1<<y))<=1 for v in (i,j,x,y))]
 # exact ordinary core footprint for each signed 2K2 trace
 full={}
 for r,t in it.product(range(8),range(8,16)):
  if not G[r]>>t&1:continue
  for s,v in it.product(range(8),range(8,16)):
   if r==s or v==t or not(G[s]>>v&1) or G[r]>>v&1 or G[s]>>t&1:continue
   O=(r,t,s,v)
   for w in range(16):
    if w not in O:full[(int(w>=8),bm(i for i,u in enumerate(O)if G[w]>>u&1))]=True
 potential=[]
 for j,k in enumerate(c):
  p,q=f[j];u,v=bits(p);ss=bits(q)
  t=next(x for x in ss if G[u]>>x&1);s=next(x for x in ss if x!=t)
  potential.append((u,t,v,s))
 for w in EX:
  base={eq[('vol',)]:1}
  for i in bits(w):base[eq['deg',i]]=1
  for i,j in it.combinations(bits(w),2):base[eq['co',i,j]]=1
  cs.append(base)
  for sg in(0,1):
   opts=[j for j in range(n0)if (sg,bm(i for i,u in enumerate(potential[j])if w>>u&1))in full]
   for z in range(1,min(4,len(opts))+1):
    for V in it.combinations(opts,z):
     pp=list(it.combinations(V,2))
     if any((f[i][sg]&f[j][sg]) or (f[i][1-sg]&f[j][1-sg]&~w) for i,j in pp):continue
     d=base.copy()
     for j in V:
      d[eq['sz',j,sg]]=1
      for i in bits(w):d[eq['f',j,i]]=1-2*sg
     for i,j in pp:d[eq['pair',i,j,sg]]=1
     cs.append(d)
 return ds,cs
