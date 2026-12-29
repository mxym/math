from mothers import *
def embed(source,j,row):
 t,pm,h,n,d,U=source;nr=board(t,pm);zp=list(product(*labels(nr,n,d,U,h)))[j];zbit=bit(x for zs,_ in zp for x in zs)
 a=nr+row
 for vv in range(28,43):
  for w in pts(a[vv]&((1<<28)-1)):a[w]|=1<<vv
 co=bit(x for x in range(28,36)if (a[x]&zbit).bit_count()==2 and x//4==7+(1-h))
 bs=neg0|bit(range(28,36));cs=n|co|bit(range(36,43));assert (bs&~cs).bit_count()==(cs&~bs).bit_count()==11
 return a,bs,cs
def columns(a,bs,cs):
 X=bs&~cs;Y=cs&~bs;R=cs&bs;J=range(43);allp=list(C(J,2))
 ss=[]
 for p in P:
  seen={a[i]&a[p]for i in J if i!=p and not (a[p]>>i&1)}
  ss.append([bit(e)for e in C(pts(a[p]),2)if not a[e[0]]>>e[1]&1 and bit(e)not in seen])
 assert list(map(len,ss))==[56,56]
 def c2(x):return x*(x-1)//2
 K=[(z&X).bit_count() for z in a]
 d0=2-sum(c2(K[i]-(2 if Pl>>i&1 else 0 if R>>i&1 else 1))for i in J if not(X|Y)>>i&1)
 if d0<0:return None
 N=[14-a[i].bit_count()for i in J]
 P2=[2-int(a[i]>>j&1)-(a[i]&a[j]).bit_count()for i,j in allp]
 Q=[22+12*int(X>>i&1)-K[i]-sum(K[j]for j in pts(a[i])) for i in J]
 H=[1]*112+N+P2+[154-sum(K),d0]+Q
 far=[]
 v0=(1<<28)-1;bb=bs&~v0;cc=cs&~v0;bys={}
 for z in range(1<<15):
  f=z<<28;k=(f&bb).bit_count(),(f&cc).bit_count()
  if max(k)<=4:bys.setdefault(k,[]).append(f)
 ban=[bit(j for j in J if j!=i and (a[i]&a[j]).bit_count()==2-(a[i]>>j&1))for i in J]
 def legal(m):return not any(ban[i]&m for i in pts(m)) and all((v&m).bit_count()<=2-int(m>>i&1)for i,v in enumerate(a))
 ids={p:i+155 for i,p in enumerate(allp)}
 # The 15 outside color vertices are named; make their by-count subsets smaller by
 # checking zero pair capacity and the adjacency/common-neighbor inequalities on this subset.
 bys={key:[f for f in fs if legal(f)] for key,fs in bys.items()}
 for i,l in enumerate(ss[0]):
  for j,r in enumerate(ss[1]):
   if (l^r)&3:continue
   cr=l|r;deg=4-(cr&bs).bit_count(),4-(cr&cs).bit_count()
   if not legal(cr):continue
   for f in bys.get(deg,[]):
    w=f|cr;k=(w&X).bit_count();cost=c2(k-1)
    if k>3 or cost>d0 or not legal(w):continue
    pp=pts(w);far.append(([(i,1),(56+j,1)]+[(112+t,1) for t in pp]+[(ids[z],1)for z in C(pp,2)]+[(1058,k),(1059,cost)]+[(1060+t,k)for t in pp],w))
 return H,far
