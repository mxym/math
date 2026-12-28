import itertools as it,collections,math,os,sys
from itertools import combinations,product
from collections import Counter
def makemat(g):
 n=10;a=[set() for _ in range(n)]
 def edge(i,j):a[i].add(j);a[j].add(i)
 for i in range(5):
  for s in (0,1):edge(2*i+s,2*((i+1)%5)+s)
  k=(i+2)%5;v=g[i]
  for s,t in product(range(2),repeat=2):
   if v>>(2*s+t)&1:edge(2*i+s,2*k+t)
 return tuple(sum(1<<q for q in s) for s in a)
def phi(x,i):return (1 if x//2==i else -1 if x//2==(i-1)%5 else 0)*(1-2*(x%2))
ff=[tuple(phi(x,i) for i in range(5)) for x in range(10)]
def Fscan(a):
 adj=lambda x,y:(a[x]>>y)&1
 for i,j in combinations(range(10),2):
  if (a[i]&a[j]).bit_count()>2-adj(i,j):return None
 F=[]
 for x in range(10):
  f=ff[x];F.append(tuple(3*((x==2*i)-(x==2*i+1))-adj(x,2*i)+adj(x,2*i+1)-f[i]+f[(i+1)%5] for i in range(5)))
 if max(abs(w) for v in F for w in v)>1:return None
 FF=tuple(tuple(row)for row in F)
 for i in range(5):
  for x in range(10):
   yp=[j for j in range(10)if adj(x,j)and F[j][i]>0]
   ym=[j for j in range(10)if adj(x,j)and F[j][i]<0]
   if F[x][i]>0 and yp or F[x][i]<0 and ym:return None
   if not F[x][i] and max(len(yp),len(ym))>1:return None
  for j in range(i):
   s=-1 if (i-j)%5 in (1,4) else 1
   shared=[x for x in range(10)if F[x][i] and F[x][j]]
   if any(F[x][i]*F[x][j]!=s for x in shared):return None
   if len(shared)>2 or len(shared)==2 and (not adj(*shared) or F[shared[0]][i]==F[shared[1]][i]):return None
 return FF
states=(0,3,5,10,12,15)
def boards():
 seen=set()
 for g in it.product(states,repeat=5):
  a=makemat(g);k=tuple(a)
  if k in seen:continue
  # relabel simultaneous sign swap, dihedral source relabelings of the two pentagons
  for sgn,rot,swap in product((-1,1),range(5),range(2)):
   p=[2*((sgn*(i//2)+rot)%5)+(i%2^swap) for i in range(10)]
   kh=[sum((a[x]>>y&1)<<p[y]for y in range(10)) for x in range(10)]
   seen.add(tuple(kh[p.index(i)] for i in range(10)))
  F=Fscan(a)
  if F:yield g,a,F
from collections import Counter
from itertools import chain
def units(mb):return [i for i in range(5)if not mb>>i&1]
def Hbank(a,edge):
 adj=lambda x,y:(a[x]>>y)&1
 ff0=lambda x,i:ff[x][i]
 bank=[]
 for i in range(5):
  fd=[ff[x][i]-ff[x][(i+1)%5]for x in range(10)]
  if edge>>i&1:
   bank.extend([('Y',i,1,[3*(x==2*i)-adj(x,2*i)-fd[x]for x in range(10)]),('Y',i,-1,[3*(x==2*i+1)-adj(x,2*i+1)+fd[x]for x in range(10)])])
  else:
   bank.append(('F',i,1,[3*((x==2*i)-(x==2*i+1))-adj(x,2*i)+adj(x,2*i+1)-fd[x]for x in range(10)]))
 return bank
def cons(a,mb):
 adj=lambda x,y:(a[x]>>y)&1
 if any((a[x]&a[y]).bit_count()>2-adj(x,y)for x,y in combinations(range(10),2)):return
 H=Hbank(a,mb)
 if any(max(map(abs,f))>1 for t,i,s,f in H):return
 F=[f for t,i,s,f in H if t=='F'];fi=units(mb)
 for t,i,s,f in H:
  for x,u in enumerate(f):
   src=[f[y]for y in range(10)if adj(x,y)];p=src.count(1);n=src.count(-1)
   if t=='F':
    if u>0 and p or u<0 and n or u==0 and max(p,n)>1:return
   if t=='Y':
    if u>0 and p>int(x//2==i):return
    if u<0 and n>2:return
 for j,i in combinations(range(len(fi)),2):
  z1,z2=F[j],F[i];sg=-1 if (fi[i]-fi[j])%5 in (1,4)else 1
  share=[x for x in range(10)if z1[x] and z2[x]]
  if len(share)>2 or any(z1[x]*z2[x]!=sg for x in share) or len(share)==2 and (not adj(*share)or z1[share[0]]==z1[share[1]]):return
 return H
def canon2(a,mb):
 tabs=[tuple(2*((sg*i//2+rt)%5)+(i%2^sw) if sg==1 else 2*((-(i//2)+rt)%5)+(i%2^sw) for i in range(10))for sg,rt,sw in product((-1,1),range(5),range(2)) if all(((mb>>i)&1)==((mb>>((sg*i+rt)%5))&1)for i in range(5))]
 def rel(p):
  v=[0]*10
  for x in range(10):
   v[p[x]]=sum(1<<p[y]for y in range(10)if a[x]>>y&1)
  return tuple(v)
 return min(rel(p)for p in tabs)
def boards2(mb):
 assert not any((mb>>i)&(mb>>((i+1)%5))&1 for i in range(5)),mb
 dom=[states if not(mb>>i&1 or mb>>((i+2)%5)&1) else range(16)for i in range(5)]
 can=set()
 for g in product(*dom):
  a=list(makemat(g))
  for i in range(5):
   if mb>>i&1:a[2*i]|=1<<(2*i+1);a[2*i+1]|=1<<(2*i)
  a=tuple(a);H=cons(a,mb)
  if H:
   ca=canon2(a,mb)
   if ca not in can:can.add(ca);yield g,a,H
from collections import defaultdict
def multibank(mb,a):
 adj=lambda x,y:a[x]>>y&1
 h=Hbank(a,mb)
 cf=[([((1 if k==2*i else -1 if k==2*i+1 else 0) if t=='F' else int(k==2*i+(s<0)))for k in range(10)],[-s*int(k==i)+s*int(k==(i+1)%5) for k in range(5)]) for t,i,s,H in h]
 G=lambda i,j:16 if i==j else 2 if(i-j)%5 in(1,4)else 4
 fk=lambda i,j:7*sum(c*ff[k][j]for k,c in enumerate(cf[i][0]))+sum(c*G(k,j)for k,c in enumerate(cf[i][1]))
 def hh(i,j):
  # d_x pairs with charge-one Y to give 7Y(x)+2 (AY=−4Y−2).
  return sum(c*(7*h[j][3][k]+2*(h[j][0]=='Y'))for k,c in enumerate(cf[i][0]))+sum(c*fk(j,k)for k,c in enumerate(cf[i][1]))
 assert all(hh(i,j)==hh(j,i)for i,j in combinations(range(len(h)),2))
 ffmask=[sum(1<<r for r in range(10)if ff[r][i]==sg)for i in range(5)for sg in (1,-1)]
 hmask=[sum(1<<r for r in range(10)if H[r]==sg)for t,i,s,H in h for sg in (1,-1)]
 cols={}
 for typ in ['p','n','cap','far']+[(i,sg)for i in range(5)for sg in (-1,1)]:
  fv=tuple((1 if typ=='p' else -1 if typ=='n'else 0)for i in range(5))if isinstance(typ,str)else tuple(typ[1]*int(i==typ[0])for i in range(5))
  rs=(int(typ=='cap' or not isinstance(typ,str) and typ[1]==-1),int(typ=='cap'or not isinstance(typ,str)and typ[1]==1))
  for m in ((0,)if typ in('p','n')else range(1024)):
   kval=[m>>k&1 for k in range(10)]
   if any((m&a[i]).bit_count()>2-kval[i]for i in range(10)):continue
   hv=[-sum(c*v for c,v in zip(cd,kval))+sum(c*v for c,v in zip(cb,fv))for cd,cb in cf]
   if max(map(abs,hv))>1:continue
   ok=True
   for i,v in enumerate(fv):
    pp=(m&ffmask[2*i]).bit_count()+rs[0];nn=(m&ffmask[2*i+1]).bit_count()+rs[1]
    if v>0 and (pp>0 or nn>4)or v<0 and(nn>0 or pp>4)or not v and max(pp,nn)>2:ok=False;break
   if not ok:continue
   for i,v in enumerate(hv):
    pp=(m&hmask[2*i]).bit_count();nn=(m&hmask[2*i+1]).bit_count();t=h[i][0]
    if v>0 and pp or t=='F'and(v<0 and nn or not v and max(pp,nn)>1)or t=='Y'and v<0 and nn>2:ok=False;break
    for j in range(i):
     if t!='F' or h[j][0]!='F' or not(v and hv[j]):continue
     sg=hh(i,j)//2
     if v*hv[j]!=sg or any(h[i][3][x] and h[j][3][x] and (h[i][3][x]==v or not kval[x])for x in range(10)):ok=False;break
    if not ok:break
   if not ok:continue
   cols[typ,m]=(fv,hv,m)
 named=[(ff[x],[H[x]for t,i,s,H in h],a[x])for x in range(10)];vr=[];gr=[]
 def row(key,cb,tgt,ine=False):
  (gr if ine else vr).append((key,[cb(*v)for v in cols.values()],tgt-sum(cb(*v)for v in named)))
 for typ in ['p','n','cap','far']+[(i,sg)for i in range(5)for sg in(-1,1)]:
  vr.append((('typ',typ),[int(k[0]==typ)for k in cols],2 if typ in('p','n')else 41 if typ=='far'else 4))
 for i in range(10):
  row(('deg',i),lambda f,H,m:m>>i&1,14)
  for j in range(i):row(('cod',i,j),lambda f,H,m:(m>>i)&(m>>j)&1,2-adj(i,j))
  for j in range(5):row(('fy',i,j),lambda f,H,m:f[j]*(m>>i&1),-4*ff[i][j])
  for j,(t,g,s,v) in enumerate(h):row(('Hy',i,j),lambda f,H,m:H[j]*(m>>i&1),-4*v[i]-2*(t=='Y'))
 for i,(t,g,s,v) in enumerate(h):
  for sgn in (-1,1):row(('pop',i,sgn),lambda f,H,m:int(H[i]==sgn),7 if t=='F'else 6 if sgn>0 else 17)
  for j in range(5):
   row(('Hf',i,j),lambda f,H,m:H[i]*f[j],fk(i,j))
   if t=='F'and abs(fk(i,j))==2:
    sgn=fk(i,j)//2
    # left side is negative of actual opposed sites in the acute alignment; it must be <= −1.
    row(('forbid026',i,j),lambda f,H,m:-int(H[i]*f[j]==-sgn),-1,True)
  for j in range(i):
   row(('HH',i,j),lambda f,H,m:H[i]*H[j],hh(i,j))
   if t=='F'and h[j][0]=='F':
    for sgn in(1,-1):row(('sign',i,j,sgn),lambda f,H,m:int(H[i]==sgn and H[j]==sgn*hh(i,j)//2),1)
 return list(cols),vr,gr
import json
prices={tuple(g):(n,dict(v))for g,n,v in json.loads("[[[0,0,0,0,0],942,[[106,1],[125,1],[209,1],[219,-1],[227,-1],[251,1],[253,1]]],[[0,0,0,0,15],592,[[104,1],[123,1],[249,1],[253,1]]],[[0,0,0,1,0],749,[[146,1],[151,1],[165,1],[172,-1],[221,1],[252,1],[255,1]]],[[0,0,0,5,0],668,[[112,-1],[131,1],[146,1],[165,1],[236,-1],[252,1],[255,1]]],[[0,0,0,9,0],614,[[104,1],[123,1],[249,1],[253,1]]],[[0,0,15,0,0],563,[[107,1],[111,1],[124,1],[130,-1],[208,1],[251,1],[253,1]]],[[1,0,0,8,0],599,[[93,1],[107,1],[121,1],[123,1],[143,1],[160,1],[166,1],[171,-1],[191,1],[220,-1],[251,1],[253,1],[255,1]]]]")};seen=set()
for g,a,H in boards2(1):
 cols,eq,le=multibank(1,a);rr=eq+le;K,w=prices[g]
 assert g not in seen and K==len(cols) and len(eq)==248 and len(le)==8
 assert all(q>=0 for j,q in w.items()if j>=len(eq))
 val=sum(rr[j][2]*q for j,q in w.items())
 assert val<0 and min(sum(rr[j][1][i]*q for j,q in w.items())for i in range(K))>=0
 seen.add(g)
 print('PASS',g,len(cols),'columns',len(w),'payment terms',val)
assert seen==set(prices)
print('PASS 55,296 diagrams -> 7 representatives -> zero; every mixed pentagon needs at least two adjacent-opposition receipts')

