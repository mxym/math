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

def replay():
 p=(3,2,1,0);A,b,words=extra23(p);V,vs,gr,H,I,iv=core23(p);lk={w:i for i,w in enumerate(words)}
 # General inequality is v M x >= 3 F_far, after averaging over chart relabelings.
 v={1:-16,72:1,118:-1,119:-2,170:-4,171:4,172:8,180:-16,247:4,249:-12,351:4}
 assert sum(b[j]*x for j,x in v.items())==8
 Q=[]
 for w in words:
  a=[(i,j) for k in w if k<23 for t,i,j in [V[k]] if i and j]
  Q.append(int(len(w)==4 and max(w)<23 and len(a)==2 and a[0]==a[1]))
 def fx(i,s):return 1+((i-1)^s) if i else 0
 def act(p):
  assert all(H[i,j]==H[p[i],p[j]] for i,j in combinations(range(31),2))
  return tuple(lk[tuple(sorted(p[q] for q in w))] for w in words)
 group=[]
 for a,bb,d,e in product(range(2),repeat=4):
  perm=[vs[t,fx(i,a),fx(j,bb)] for t,i,j in V]+[iv[fx(i,a),fx(j,bb),h^(e if i!=j else d)] for i,j,h in I]
  group.append(act(perm))
 swap=act([vs[(1,0,2)[t],j,i] for t,i,j in V]+[iv[j,i,h^(i-1)] for i,j,h in I])
 group+= [tuple(P[j] for j in swap) for P in group]
 assert len(set(group))==32
 S=[set() for i in b]
 for i,col in enumerate(A):
  for j in col:S[j].add(i)
 rows={(b[j],frozenset(s)) for j,s in enumerate(S)}
 for P in group:
  assert all(Q[i]==Q[P[i]] for i in range(len(Q)))
  assert all((b[j],frozenset(P[k] for k in s)) in rows for j,s in enumerate(S))
 orbit={tuple(sorted({P[i] for P in group})) for i in range(len(words))}
 assert sum(map(len,orbit))==len(words)
 slack=[sum(sum(v.get(j,0) for j in A[i])-3*Q[i] for i in o) for o in orbit]
 assert min(slack)>=0
 # Each far slot asks for two common neighbors in the actual graph, no previous core hit.
 for k in range(4):
  a,c=divmod(k,2);x,y=vs[0,1+a,1+c],vs[1,1+a,1+c]
  assert not H[x,y] and all(not(H[i,x] and H[i,y]) for i in range(31))
 print('words',len(words),'word orbits',len(orbit),'weights',len(v),'minimum orbit slack',min(slack),'3 F_far <=',sum(b[j]*x for j,x in v.items()))
if __name__=='__main__':replay()
