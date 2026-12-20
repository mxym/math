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

def chart(p):
 V,vs,G,H,I,iv,K,words,_=portraits(p);gcols,b,ww=extra23(p);assert words==ww
 R=[vs[0,a,0] for a in range(3)];S=[vs[1,0,b] for b in range(3)]
 rev={v:k for k,v in iv.items()}
 bank=[];Hcaps=set(range(23,31))|{vs[2,0,0]}|{vs[t,a,0] for t in (1,2) for a in (1,2)}|{vs[t,0,b] for t in (0,2) for b in (1,2)}
 def box(i,s):
  a,b,h=rev[i];return 2*int(a!=b)+(h ^ ((a-1)*s))
 def role(w):
  h=[u for u in w if u>=23];sets=tuple({box(u,s) for u in h} for s in (0,1))
  sr=next(((s,k) for s,B in enumerate([R,S]) for k in range(3) if B[k] in w),None)
  if sr is None:
   if len(h)==2:addr=("ij",tuple(h))
   elif len(h)==1:addr=("i",any(vs[1,i,0] in w for i in (1,2)),h[0])
   else:addr=("f",next(i for i in w if V[i][0]==0 and V[i][1] and V[i][2]))
   return -1,-1,-1,-1,addr,sets
  s,k=sr;P=box(h[0],s)
  if k==0:addr=('ctr',s,h[0]);face=rev[h[0]][s]-1
  else:addr=('leg',s,P,k);face=2-k
  return s,P,k,face,addr,sets
 def mask(w):return sum(1<<i for i in w)
 roles=list(map(role,words));ms=list(map(mask,words))
 n=len(words);by={w:i for i,w in enumerate(words)}
 c=[[2-int(k in w)-sum(H[j,k] for j in w) for k in range(31)] for w in words]
 no=[mask(i for i,q in enumerate(row) if q==0) for row in c]
 forbidden=~mask(Hcaps)
 def admissible(i,j):
  if ms[j]&no[i] or ms[i]&no[j]:return False
  sh=ms[i]&ms[j];x,X,rx,fx,ax,px=roles[i];y,Y,ry,fy,ay,py=roles[j]
  if sh&(sh-1) or ax==ay:return False
  if x==y==-1:return not(sh&forbidden)
  if x==-1:return Y not in px[y]
  if y==-1:return X not in py[x]
  if x==y:return X==Y and (rx==ry or fx==fy)
  if X//2!=Y//2:return True
  return rx==ry==0 and Y not in px[y] and X not in py[x]
 def fx(i,g):return 1+((i-1)^g) if i else 0
 group=[]
 for a,bj,d,e in product(range(2),repeat=4):
  perm=[vs[t,fx(i,a),fx(j,bj)] for t,i,j in V]+[iv[fx(i,a),fx(j,bj),h^(e if i!=j else d)] for i,j,h in I]
  group.append([by[tuple(sorted(perm[q] for q in w))] for w in words])
 rep=[min(x) for x in zip(*group)];N=list(range(n))
 # Occupancy and edge keys live in one integer address space.
 def edge(i,j):return n+n*min(i,j)+max(i,j)
 E={};Eby=[{} for i in N]
 for i in N:
  for j in range(i):
   v=edge(i,j)
   if v in E:continue
   if not admissible(i,j):continue
   orbit={edge(h[i],h[j]) for h in group};r=min(orbit)
   for t in orbit:
    u,y=divmod(t-n,n);assert admissible(u,y);E[t]=r;Eby[u][y]=Eby[y][u]=r
 rows={}
 for j in range(len(b)):rows[(0,j)]=Counter()
 for j,col in enumerate(gcols):
  for i in col:rows[0,i][rep[j]]+=1
 rhs={(0,j):x for j,x in enumerate(b)}
 for j in sorted(set(rep)):
  for k in range(31):
   w=Counter({rep[j]:-c[j][k]})
   for v,r in Eby[j].items():
    if ms[v]>>k&1:w[r]+=1
   rows[1,j,k]=w
 return rows,rhs,rep,set(E.values()),len(E)

CERT={0:[((0, 1), -24), ((0, 17), -24), ((0, 105), 1), ((0, 125), 40), ((0, 127), -32), ((0, 158), 72), ((0, 168), -32), ((0, 169), 20), ((0, 170), 8), ((0, 171), -4), ((0, 172), 64), ((0, 174), -8), ((0, 176), 40), ((0, 178), -32), ((0, 233), 2), ((0, 247), -24), ((0, 284), -24), ((0, 343), 24), ((0, 348), -12), ((0, 349), -16), ((0, 350), 36), ((0, 351), 48), ((0, 353), 24), ((0, 355), -24), ((0, 357), -48), ((0, 439), 3), ((1, 0, 14), 24), ((1, 2, 6), -48), ((1, 2, 14), 24), ((1, 4, 3), 24), ((1, 4, 7), 24), ((1, 4, 11), -24), ((1, 6, 3), -24), ((1, 32, 6), -16), ((1, 32, 13), 16), ((1, 32, 19), 16), ((1, 36, 4), 16), ((1, 36, 11), -16), ((1, 36, 21), 16), ((1, 128, 0), -24), ((1, 128, 13), 48), ((1, 130, 0), 24), ((1, 130, 4), -16), ((1, 130, 5), -16), ((1, 130, 7), 8), ((1, 130, 8), 8), ((1, 130, 9), 8), ((1, 130, 12), -16), ((1, 130, 15), 8), ((1, 130, 21), -8), ((1, 130, 22), 16), ((1, 130, 23), -32), ((1, 130, 26), -16), ((1, 130, 28), 8), ((1, 130, 29), 16), ((1, 136, 7), 24), ((1, 138, 6), -24), ((1, 138, 10), 24), ((1, 138, 14), 24), ((1, 140, 7), 24), ((1, 140, 11), -48), ((1, 142, 10), -24), ((1, 144, 0), 8), ((1, 144, 1), 8), ((1, 144, 2), -16), ((1, 144, 9), 24), ((1, 144, 13), 8), ((1, 144, 14), -16), ((1, 144, 16), 8), ((1, 144, 17), -16), ((1, 144, 19), 16), ((1, 144, 20), -8), ((1, 144, 24), 8), ((1, 144, 25), -32), ((1, 144, 27), 16), ((1, 144, 29), -16), ((1, 146, 5), 48), ((1, 146, 9), -24), ((1, 156, 6), -16), ((1, 156, 19), 16), ((1, 186, 2), 4), ((1, 186, 4), 6), ((1, 186, 5), 6), ((1, 186, 6), -26), ((1, 186, 7), -6), ((1, 186, 8), 18), ((1, 186, 10), -26), ((1, 186, 12), 4), ((1, 186, 13), 18), ((1, 186, 14), 6), ((1, 186, 16), -6), ((1, 186, 17), 6), ((1, 186, 19), 8), ((1, 186, 20), 8), ((1, 186, 21), 8), ((1, 186, 22), 8), ((1, 186, 23), -12), ((1, 186, 25), 12), ((1, 186, 27), -12), ((1, 186, 29), -12)],1:[((0, 16), 16), ((0, 17), -32), ((0, 72), 3), ((0, 121), 12), ((0, 127), -24), ((0, 170), -40), ((0, 171), 8), ((0, 173), 12), ((0, 174), -24), ((0, 176), -24), ((0, 235), 2), ((0, 247), 16), ((0, 249), -32), ((0, 288), -24), ((0, 304), -24), ((0, 350), 24), ((0, 352), 24), ((0, 354), -48), ((0, 355), 12), ((0, 362), -48), ((0, 364), 4), ((1, 0, 6), -24), ((1, 0, 14), 24), ((1, 2, 6), -24), ((1, 2, 14), 24), ((1, 4, 14), 24), ((1, 6, 14), 24), ((1, 194, 6), -72), ((1, 194, 13), 72), ((1, 220, 11), -12), ((1, 220, 17), -12), ((1, 220, 21), 12), ((1, 220, 22), 12)]}
def replay():
 for h in (0,1):
  rows,rhs,rep,edges,raw=chart(tuple(i^h for i in range(4)))
  co=Counter();r=0
  for k,w in CERT[h]:
   r+=w*rhs.get(k,0)
   for j,x in rows[k].items():co[j]+=w*x
  lo=min(co[c] for c in set(rep)|edges)
  print('motion',h,'raw edges',raw,'orbit variables',len(set(rep))+len(edges),'dual support',len(CERT[h]),'minimum',lo,'rhs',r)
  assert lo>=0 and r<0
if __name__=='__main__':replay()
