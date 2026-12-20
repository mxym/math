# Standard-library integer replay: the corner matching of two separated six-grid roots.
from itertools import permutations,product,combinations
from collections import Counter
class Mat:
 def __init__(self,n):self.a=[[0]*n for _ in range(n)]
 def __len__(self):return len(self.a)
 def __getitem__(self,ij):return self.a[ij[0]][ij[1]]
 def __setitem__(self,ij,v):self.a[ij[0]][ij[1]]=v
def core23(p,overlay=True):
 V=[(t,a,b) for t,a,b in product(range(3),repeat=3) if t<2 or not(a*b)]
 vs={v:i for i,v in enumerate(V)}
 grids=[{i for i,(t,a,b) in enumerate(V) if a==0},{i for i,(t,a,b) in enumerate(V) if not b},{i for i,(t,a,b) in enumerate(V) if t==0},{i for i,(t,a,b) in enumerate(V) if t==1}]
 D=Mat(23)
 for _,g in enumerate(grids):
  for i,j in combinations(g,2):
   if sum(a!=b for a,b in zip(V[i],V[j]))==1:D[i,j]=D[j,i]=1
 corners=[(a,b) for a,b in product((1,2),repeat=2)]
 for (a,b),z in zip(corners,p):
  i,j=vs[0,a,b],vs[(1,*corners[z])];D[i,j]=D[j,i]=1
 if not overlay:return V,vs,grids,D
 I=[(a,b,h) for a,b,h in product((1,2),(1,2),(0,1))]
 iv={v:i+23 for i,v in enumerate(I)}
 T=Mat(31)
 for i,j in product(range(23),repeat=2):T[i,j]=D[i,j]
 for (a,b,h),k in iv.items():
  for x in (vs[0,a,0],vs[1,0,b]):T[k,x]=T[x,k]=1
 return V,vs,grids,T,I,iv
def portraits(p):
 V,vs,grids,D,I,iv=core23(p)
 orig=[sum(1<<g for g in range(4) if i in grids[g]) for i in range(23)]
 words=[]
 def recur(sel,bits):
  if bits==15:words.append(tuple(sorted(sel)));return
  g=next(g for g in range(4) if not(bits>>g&1))
  for i in grids[g]:
   if not (orig[i]&bits):recur(sel+[i],bits|orig[i])
 recur([],0)
 K=Mat(31)
 for i,j in product(range(31),repeat=2):
  K[i,j]=(14-sum(D[i,k] for k in range(31)) if i==j else 2-D[i,j]-sum(D[i,k]*D[k,j] for k in range(31)))
  assert K[i,j]>=0
 R=[vs[0,a,0] for a in range(3)]; S=[vs[1,0,b] for b in range(3)]
 Rmp={x:i for i,x in enumerate(R)};Smp={x:i for i,x in enumerate(S)}
 st=Counter();profiles=[]
 for w in words:
  if any(K[i,j]<=0 for i,j in combinations(w,2)):continue
  rh=next((Rmp[x] for x in w if x in Rmp),None)
  sh=next((Smp[x] for x in w if x in Smp),None)
  if rh is not None and sh is not None:continue
  if rh==0 or sh==0:
   extras=[(k,) for k in range(23,31)];label=('R' if rh==0 else 'S')+'center'
  elif rh or sh:
   side=0 if rh else 1
   ex=set()
   for (a,b,h),j in iv.items():
    k=iv[3-a,3-b,h^side];ex.add(tuple(sorted([j,k])))
   extras=list(ex);label='Rwing' if rh else 'Swing'
  else:
   extras=[()]+[(k,) for k in range(23,31)]+[(j,k) for (a,b,h),j in iv.items() for (c,d,f),k in iv.items() if k>j and ((a==c)^(b==d))]
   label='deep'
  for e in extras:
   if label=='deep':
    ay=set([vs[1,a,0] for a in (1,2)]);bx=set([vs[0,0,b] for b in (1,2)])
    wset=set(w)
    goal=2 if vs[2,0,0] in wset or (wset&ay and wset&bx) else 1 if (wset&ay or wset&bx) else 0
    if len(e)!=goal:continue
   v=tuple(sorted(w+e))
   if any(K[i,j]<=0 for i,j in combinations(v,2)):continue
   if any(sum(D[i,j] for j in v)>1 for i in v):continue
   if any(sum(D[i,j] for j in v) > 2-int(i in v) for i in range(len(D))):continue
   profiles.append(v);st[label]+=1
 return V,vs,grids,D,I,iv,K,sorted(profiles),st
def orbs23():
 pp=list(permutations(range(4)));corn=list(product(range(2),repeat=2));out=[]
 for p in pp:
  mods=[]
  for x,y in corn:
   f=[corn.index((a^x,b^y)) for a,b in corn]
   w=tuple(f[p[i]] for i in f);mods.append(w)
   tr=[corn.index((b,a)) for a,b in corn];wi=tuple(w.index(i) for i in range(4));mods.append(tuple(tr[wi[i]] for i in tr))
  if p==min(mods):out.append(p)
 return out
def extra23(p,ip=False,limit=10):
 V,vs,gr,D,I,iv,K,pp,st=portraits(p);b={('n',):68}
 for i in range(len(D)):
  if K[i,i]:b[i,i]=K[i,i]
  for j in range(i):
   if K[j,i]:b[j,i]=K[j,i]
 row=[];col=[];val=[]
 def add(key,j,target=1):
  b[key]=target;row.append(key);col.append(j);val.append(1)
 R=[vs[0,a,0] for a in range(3)];S=[vs[1,0,x] for x in range(3)]
 Irev={k:v for v,k in iv.items()}
 for j,v in enumerate(pp):
  for h in [('n',)]+[(x,x) for x in v]+list(combinations(v,2)):
   row.append(h);col.append(j);val.append(1)
  rr=next((u for u in range(3) if R[u] in v),None);ss=next((u for u in range(3) if S[u] in v),None)
  if rr is None and ss is None:
   by=set(v);ey=[q for q in v if q>=23]
   if len(ey)==1:
    aa=any(vs[1,h,0] in by for h in (1,2));add(('deep-single',int(aa),ey[0]),j)
   if not ey:
    for q in v:
     t,a0,b0=V[q]
     if a0 and b0:add(('deep-zero',q),j)
   continue
  s=int(ss is not None);r=ss if s else rr
  slots=[Irev[q] for q in v if q>=23]
  a,bb,h=slots[0];P=(int(a!=bb),h^((a-1)*s))
  if r==0:add(('single',s,slots[0]),j)
  else:add(('double',s,P,r),j)
  for x in v:
   if x>=23:continue
   t,i,k=V[x]
   if t==1-s and i and k:add(('corner',s,P,x),j)
   elif t==2 and (i if s else k):add(('third-cross',s,P,x),j)
 keys=sorted(b,key=repr);di={v:i for i,v in enumerate(keys)}
 A=[[] for _ in pp]
 for z,j in zip(row,col):A[j].append(di[z])
 assert all(len(c)==len(set(c)) for c in A)
 return A,[b[z] for z in keys],pp
CERT={"0":{"witness":[6,7,12,13,18,19,24,25,35,39,44,50,56,62,70,73,80,86,95,96,108,110,117,123,128,129,134,135,140,141,144,145,148,163,173,181,186,194,195,198,199,203,219,220,232,236,242,243,244,245,248,249,258,259,266,269,277,287,293,302,303,308,309,314,324,331,337,343]},"1":{"odd":[1,2,5,6,8,9,12,13,49,52,53,75,76,77,78,90,92,108,119,120,121,122,124,128,129,130,131,170,181,185,189,190,191,192,221,224,228,229,230,231,244],"face":[[170,1],[183,1],[209,1],[222,1],[281,1],[286,-1],[287,-1],[288,-1],[289,-1],[290,1],[291,-1],[292,-1],[293,-1],[294,-1],[341,-1],[352,-1],[372,-1],[396,-1],[407,-1],[428,-1]]},"2":{"odd":[1,4,6,7,9,12,14,15,73,75,77,79,89,92,93,96,105,107,330,333]},"3":{"odd":[1,5,9,12,14,15,76,78,89,91,93,96,107,330,333]},"4":{"odd":[2,6,8,12,52,53,75,76,77,78,90,92,108,119,121,122,124,128,129,130,131,170,182,185,189,190,191,192,221,224,228,229,230,231,244],"face":[[134,-1],[145,-1],[169,-1],[184,-1],[208,-1],[223,-1],[281,1],[286,-1],[287,-1],[288,-1],[289,-1],[290,1],[291,-1],[292,-1],[293,-1],[294,-1],[354,1],[375,1],[410,1],[431,1]]},"5":{"witness":[1,3,8,10,20,22,29,31,34,36,43,56,66,71,76,85,99,101,115,122,128,131,142,157,161,163,164,166,173,174,176,183,190,205,208,213,220,228,231,233,238,247,255,258,268,278,280,282,285,287,289,290,299,300,312,317,324,329,337,344,347,354,357,362,367,382,387,389]},"6":{"odd":[0,2,4,6,26,27,28,29,42,43,68,75,76,77,78,83,86,90,92,97,99,106,108,118,120,123,127,128,131,132,135,136,138,139,146,147,149,150,151,162,163,183,186,190,191,192,193,196,199,200,222,225,229,230,231,232,349,350,352,354,360,361,362,363,370,371,373,374,376,382,383,384,385],"face":[[170,-1],[185,-1],[209,-1],[224,-1],[244,1],[249,-1],[250,-1],[253,-1],[254,-1],[272,1],[275,-1],[276,-1],[279,-1],[280,-1],[283,1],[288,-1],[289,-1],[290,-1],[291,-1],[292,1],[293,-1],[294,-1],[295,-1],[296,-1],[356,-1],[378,-1],[414,-1],[436,-1]]},"7":{"odd":[2,6,10,12,13,15,56,58,60,63,76,78,108,330,333]},"8":{"witness":[1,2,8,11,21,22,28,31,32,36,43,57,65,69,77,85,96,103,114,122,133,135,142,156,163,166,169,172,177,180,184,190,197,202,205,218,238,242,247,251,253,259,265,270,288,300,304,309,314,319,320,325,329,335,345,363,366,372,379,387,390,394,396,403,425,432,440,442]}}
def check():
 ok=[]
 for i,p in enumerate(orbs23()):
  A,b,words=extra23(p);c=CERT[str(i)]
  if 'witness' in c:
   z=c['witness'];assert len(z)==len(set(z))==68
   v=[0]*len(b)
   for j in z:
    for k in A[j]:v[k]+=1
   assert v==b
   ok.append(p);print(i,p,len(A),len(b),'integer quota witness');continue
  odd=set(c['odd']);assert sum(b[k] for k in odd)%2==1
  face=dict(c.get('face',[]));assert sum(y*b[k] for k,y in face.items())==0
  for col in A:
   f=sum(face.get(k,0) for k in col);assert f>=0
   if not f:assert sum(k in odd for k in col)%2==0
  print(i,p,len(A),len(b),'contradiction',len(odd),'parity rows,',len(face),'face rows')
 active=[]
 for p in permutations(range(4)):
  # The excluded nine-representative orbits use common row/column flips and root-swap + transposition.
  corn=list(product(range(2),repeat=2));rel=[]
  for x,y in corn:
   f=[corn.index((a^x,b^y)) for a,b in corn]
   w=tuple(f[p[i]] for i in f);rel.append(w)
   tr=[0,2,1,3];wi=tuple(w.index(i) for i in range(4));rel.append(tuple(tr[wi[i]] for i in tr))
  if min(rel) in ok:active.append(p)
 assert active==[tuple(i^h for i in range(4)) for h in range(4)]
 print('out of all 24 labelled maps, surviving:',active)
if __name__=='__main__':check()
