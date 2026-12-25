from itertools import product,combinations
from collections import Counter,defaultdict
T=list(combinations(range(7),2));E={}
for i,w in enumerate(((1,0),(0,1),(-1,-1)),2):E[0,i]=w;E[1,i]=tuple(-x for x in w)
def dot(w,z):return w[0]*z[0]+w[1]*z[1]
def prepare(B,us,sels):
 # sels is a tuple of actual subsets {(tileID,cornerID), ...}, not an equivalence class assumed realizable
 C0=sorted(set(z for q in B for z in q if z!=(0,0)))
 nz=len(C0);nc=nz+len(sels)
 def mt(i,j):return tuple(int((i,j)in s)for s in sels)
 marks=[[tuple(int(z==c)for c in C0)+mt(i,j) for j,z in enumerate(t)]for i,t in enumerate(B)]
 code=[[sum(x<<(4*k)for k,x in enumerate(y))for y in t]for t in marks]
 def deg(t,p,z):
  if t==28:return 2 if 21<=p<28 else 0
  if p==28:return int(21<=t<28)
  if t>=21:return int(t==p)if p>=21 else 2*int((t-21)in T[p])
  if p>=21:return int((p-21)in T[t])
  if p==t:return 2-dot(z,E.get(T[t],(0,0)))
  return int(not set(T[p])&set(T[t]))-dot(z,E.get(T[p],(0,0)))
 from collections import defaultdict
 groups=defaultdict(list)
 for i,C in enumerate(B):
  for j,z in enumerate(C):groups[i,z,marks[i][j]].append(j)
 for i in range(21,29):groups[i,(0,0),(0,)*nc]=[None]*(2 if i<28 else 1)
 bh={}
 for (t,z,sv),J in groups.items():
  i=J[0];P={0};L=[]
  for p,c in enumerate(B):
   d=deg(t,p,z)
   if not d:continue
   av=[k for k,w in enumerate(c)if not(p==t and k==i) and deg(p,t,w)]
   if len(av)<d:return
   L.append({sum(code[p][k]for k in kk)for kk in combinations(av,d)})
  for r in sorted(L,key=len):P={a+b for a in P for b in r}
  H=[]
  for h in sorted(P):
   a=tuple((h>>(4*k))&15 for k in range(nc))
   if any(sum(w[co]*n for w,n in zip(C0,a))!=-4*z[co]for co in range(2)):continue
   ok=True
   for w,u in zip(((1,0),(0,1),(-1,-1)),us):
    if u!=1:continue
    P1=sum(k for k,c in zip(a,C0)if dot(w,c)==1)
    N1=sum(k for k,c in zip(a,C0)if dot(w,c)==-1);x=dot(w,z)
    if (P1,N1) not in ([(0,4)]if x==1 else [(4,0)]if x==-1 else [(1,1)]if 21<=t<28 else [(0,0),(1,1)]):ok=False
   if ok:H.append(a)
  if not H:return
  bh[t,z,sv]=len(J),H
 return C0,deg,bh
def build(B,us,sels):
 pr=prepare(B,us,sels)
 if pr is None:return None
 C0,deg,bins=pr;nz=len(C0);nd=nz+len(sels);types=[];allh=[]
 for (t,z,v),(n,hs)in bins.items():
  D=defaultdict(list)
  for h in hs:D[h[nz:]].append(h)
  for b,hi in D.items():types.append((t,z,v,b));allh.append(hi)
 # Feature bases are exact site-field colours plus named subsets, possibly overlapping
 capacity=Counter()
 for (t,z,v),(n,hs)in bins.items():
  for k,c in enumerate(v):capacity[k]+=n*c
 ri=[];ci=[];data=[];br=[];rid={};nv=0
 def put(key,x,w=0):
  if key not in rid:rid[key]=len(br);br.append(w)
  if x:ri.append(rid[key]);ci.append(nv);data.append(x)
 for i,(t,z,sv,b)in enumerate(types):
  size=bins[t,z,sv][0]
  for h in allh[i]:
   put(('p',t,z,sv),1,size)
   for p in range(29):
    dc=deg(t,p,z)
    if dc:put(('t',i,p),-dc)
   for k,x in enumerate(h):
    if x:put(('c',i,k),-x)
   for l,x in enumerate(b):
    j=nz+l;put(('m',i,l),-(2*capacity[j]+12*sv[j]-x))
   nv+=1
 for i,(t,z,v,b)in enumerate(types):
  for j in range(i,len(types)):
   p,w,s,c=types[j]
   if not(deg(t,p,z)and deg(p,t,w)):continue
   if i==j and bins[t,z,v][0]<2:continue
   if any(ff and all(y[k]==0 for y in allh[i])for k,ff in enumerate(s))or any(ff and all(y[k]==0 for y in allh[j])for k,ff in enumerate(v)):continue
   for ii,pp,ss,cc in [(i,p,s,c),(j,t,v,b)]:
    put(('t',ii,pp),1)
    for k,ind in enumerate(ss):
     if ind:put(('c',ii,k),1)
    for k,x in enumerate(cc):
     if x:put(('m',ii,k),x)
   nv+=1
 return nv,br,ri,ci,data,rid
