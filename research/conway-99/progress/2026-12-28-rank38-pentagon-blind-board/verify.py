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

from collections import defaultdict
def model(g,aa,FF):
 na=10
 named=list(zip(ff,FF));dax=lambda i,j:aa[i]>>j&1
 def row(f,F,m):
  return (1,tuple(f),tuple(F),m)
 cc=Counter();seen={}
 for typ in ['root+','root-','far','cap']+[(i,sg)for i in range(5)for sg in (-1,1)]:
  f=tuple([1 if typ=='root+'else -1 if typ=='root-'else 0]*5) if isinstance(typ,str) else tuple(typ[1]*int(i==typ[0])for i in range(5))
  if typ in ('root+','root-'):rng=(0,)
  else:rng=range(1024)
  for m in rng:
   F=tuple(((m>>(2*i+1))&1)-((m>>(2*i))&1)-f[i]+f[(i+1)%5] for i in range(5))
   if max(abs(v)for v in F)>1:continue
   if any((m&aa[x]).bit_count()>2-(m>>x&1)for x in range(10)):continue
   def compat(field,tbl,rs,cap):
    for i,sg in enumerate(field):
     ps=sum(bool(m>>j&1) and tbl[j][i]>0 for j in range(10))+rs[0]
     ns=sum(bool(m>>j&1) and tbl[j][i]<0 for j in range(10))+rs[1]
     if sg>0 and (ps or ns>4) or sg<0 and (ns or ps>4) or not sg and max(ps,ns)>cap:return False
    return True
   rs=(int(typ== 'cap' or (not isinstance(typ,str) and typ[1]<0)),int(typ=='cap' or (not isinstance(typ,str) and typ[1]>0)))
   if not compat(f,ff,rs,2) or not compat(F,FF,(0,0),1):continue
   valid=True
   for i,j in combinations(range(5),2):
    s=-1 if (j-i)%5 in (1,4) else 1
    if F[i] and F[j]:
     if F[i]*F[j]!=s:valid=False;break
     if any(xi[i] and xi[j] and (xi[i]==F[i] or not(m>>x&1)) for x,xi in enumerate(FF)):valid=False;break
   if not valid:continue
   seen[(typ,m)]=(f,F,m)
 views=[]
 def eq(key,call,total):
  val=total-sum(call(f,F,m) for (f,F),m in zip(named,aa))
  views.append((key,[call(*v)for v in seen.values()],val))
 for typ in ['root+','root-','far','cap']+[(i,sg)for i in range(5)for sg in (-1,1)]:
  val=(2 if isinstance(typ,str)and typ.startswith('root')else 41 if typ=='far' else 4)
  views.append((('typ',typ),[int(k[0]==typ)for k in seen],val))
 for x in range(10):
  eq(('d',x),lambda f,F,m:(m>>x)&1,14)
  for y in range(x):eq(('dd',x,y),lambda f,F,m:(m>>x)&(m>>y)&1,2-dax(x,y))
  for i in range(5):
   eq(('fy',x,i),lambda f,F,m: ((m>>x)&1)*f[i],-4*ff[x][i])
   eq(('Fy',x,i),lambda f,F,m: ((m>>x)&1)*F[i],-4*FF[x][i])
 S=lambda i,j:-1 if(i-j)%5 in(1,4) else 1
 G=lambda i,j:16 if i==j else 2 if S(i,j)==-1 else 4
 for i in range(5):
  for sign in (1,-1):eq(('F',i,sign),lambda f,F,m: int(F[i]==sign),7)
  for j in range(5):eq(('Ff',i,j),lambda f,F,m:F[i]*f[j],7*(ff[2*i][j]-ff[2*i+1][j])-G(i,j)+G((i+1)%5,j))
  for j in range(i):
   for sign in (-1,1):eq(('FF',i,j,sign),lambda f,F,m:int(F[i]==sign and F[j]==sign*S(i,j)),1)
 return list(seen),views
vis=list(boards())
assert sorted(sum(x.bit_count() for x in a)//2 for g,a,F in vis)==[10,14]
for g,a,F in vis:
 se,vr=model(g,a,F)
 nr=sum(x.bit_count()for x in a)//2
 if nr==10:
  assert len(se)==844
 else:
  w={132:1,139:-1,150:1,159:1,171:-1}
  assert len(se)==474 and len(vr)==224
  assert min(sum(s*vr[j][1][col] for j,s in w.items())for col in range(len(se)))==0
  assert sum(vr[j][2]*s for j,s in w.items())==-2
  print('14-edge board excluded',[(vr[j][0],s)for j,s in w.items()])
print('PASS 6^5 graphs; Fano tests leave two orbits, 14-edge eliminated; 10-edge not decided')

