import itertools as I
from functools import lru_cache
from collections import Counter
import json
def model(j,eo=None):
 F=[]
 def poss(d,sg):return [2] if sg else ([abs(d)] if d else [0,2])
 for x,y,z in I.product((-1,0,1),repeat=3):
  for s,t in I.product((-1,0,1),repeat=2):
   if s*t or (s and not x==y==-s) or (t and not x==z==-t): continue
   l=-x-y-4*s;m=-x-z-4*t
   for a,b in I.product(poss(l,s),poss(m,t)):
    F.append((x,y,z,s,t,l,m,a,b))
 R=[]
 for typ,i,k in I.product(range(2),(-1,1),(-1,1)):
  # type0 Y_i; type1 R_{pi i}; s-dark at Y i, t-dark at R k
  l=(k-i)//2 if typ==0 else (i-k)//2
  for a in ([1,3] if l else [0,2]):R.append((typ,i,k,l,a))
 # Retain numbered coordinates for reproducibility; unused structural-shell rows are zero.
 n=len(F)+len(R);eq=[([0]*n,0) for _ in range(49)];le=[([0]*n,0) for _ in range(2)]
 for ind,(ax,ss,tt) in enumerate(I.product(range(2),(-1,1),(-1,1)),10):
  row=[0]*len(F)+[int((h,i,k)==(ax,ss,tt)) for h,i,k,L,a in R]
  eq[ind]=(row,j if ss!=tt else 6-j)
 return F,R,eq,le
@lru_cache(None)
def choose(sgn,n):return list(I.combinations(tuple(sgn),n))
def degrees(s,l,a):return [((a+l)//2,(a-l)//2)]
@lru_cache(None)
def masks(l,a,d):
 return [tuple(p+n) for p in choose(tuple(range(d,d+3)),(a+l)//2) for n in choose(tuple(range(d+3,d+6)),(a-l)//2)]

def exact(E,j,t,dual):
 F,R,eq,le=model(j,t)
 small=[[0]*12 for _ in range(12)]
 def link(i,k):small[i][k]=small[k][i]=1
 for off in (0,6):
  for i,k in I.product(range(3),repeat=2):
   if i!=k:link(off+i,off+3+k)
 assert all(sum(a)==2 for a in small) and sum(u*v for u,v in zip(small[0],small[1]))==1
 for i,k in E:link(i,6+k)
 assert all(small[i][k]==small[k][i] for i,k in I.product(range(12),repeat=2))
 cp={(i,k):2-small[i][k]-sum(a*b for a,b in zip(small[i],small[k])) for i,k in I.combinations(range(12),2)}
 if min(cp.values())<0:return 'core'
 fixed=[0]*(len(F)+len(R));a3=[]
 for h in range(12):
  sgn=1 if h%6<3 else -1;ct=6 if h<6 else 0;k=sum(small[h][ct:ct+3]);n=sum(small[h][ct+3:ct+6]);l=k-n
  v=(-sgn,-sgn,sgn-l,sgn,0,-2*sgn,l,2,k+n) if h<6 else (-sgn,sgn-l,-sgn,0,sgn,l,-2*sgn,k+n,2)
  assert v in F
  fixed[F.index(v)]+=1;a3.append(v[:3])
 args=[]
 def place(typ,u,v,cell):
  union=u+v
  if any(cp[tuple(sorted((h,k)))]==0 for h,k in I.combinations(union,2)):return
  if any(sum(small[i][k] for k in union)>1 for i in union):return # no two edges on same neighbor in row
  for sites,op in ((u,v),(v,u)):
   if not ('f'==typ and len(sites)==2 and (sites[0]%6<3)==(sites[1]%6<3)):continue
   sid=sites[0]%6<3
   if any(any(small[k][i] for i in range(sites[0]//6*6+(0 if sid else 3),sites[0]//6*6+(3 if sid else 6))) for k in op):return
  args.append((typ,cell,u,v))
 for i in range(6):
  for k in range(6):
   if (i<3)==(k<3):place('x',(i,),(k+6,),-1)
 for cell,(typ,i,k,l,a) in enumerate(R):
  active=i if typ==0 else k
  for dark in range((0 if active==1 else 3),(3 if active==1 else 6)):
   for pas in masks(l,a,6 if typ==0 else 0):
    place('y' if typ==0 else 'z',(dark,) if typ==0 else pas,pas if typ==0 else (dark+6,),len(F)+cell)
 for cell,(x,y,r,c,d,l,m,a,b) in enumerate(F):
  if c or d:continue
  for u in masks(l,a,0):
   for v in masks(m,b,6):place('f',u,v,cell)

 n=len(args);M=[];H=[];b=[];w=[]
 for rs,dst,rhs in [(eq,M,b),(le,H,w)]:
  for a,tgt in rs:
   dst.append([int(a[cell]) if cell>=0 else 0 for typ,cell,u,v in args]);rhs.append(int(tgt-sum(v*z for v,z in zip(a,fixed))))
 for h in range(12):
  for tt in 'xyz':
   M.append([int(ty==tt and h in u+v) for ty,cell,u,v in args]);b.append(2)
 for (h,k),need in cp.items():
  p=[int(h in u+v and k in u+v) for ty,cell,u,v in args];M.append(p);b.append(need)
  if need>=2:
   for tt in 'yz':
    v=[int(p[col] and arg[0]==tt) for col,arg in enumerate(args)]
    if any(v):H.append(v);w.append(1)
 for h in range(12):
  x,y,r=a3[h]
  for ax,tgt in enumerate((2*(y+r),2*x,2*x)):
   a=[0]*n
   for col,(tt,ce,u,v) in enumerate(args):
    if h not in u+v:continue
    if tt=='f':a[col]=2*F[ce][ax]
    if (tt,ax)==('z',1):a[col]=-R[ce-len(F)][1]
    if (tt,ax)==('y',2):a[col]=-R[ce-len(F)][2]
   M.append(a);b.append(tgt-2*sum(a3[k][ax]*small[h][k] for k in range(12)))
 for i,arg in enumerate(args):
  if arg[0]=='x':
   a=[0]*n;a[i]=1;H.append(a);w.append(1)
 return F,R,args,M,b,H,w
def profile(E,dual,newprices):
 F,R,args,M,b,H,w=exact(E,4,0,None)
 ids=list(range(10,18))+list(range(49,len(M)));aa=[M[k]for k in ids];bb=[b[k]for k in ids]
 assert all((k<18)==(v[0]=='x')for k,v in enumerate(args))
 assert H[-18:]==[[int(i==k) for i in range(len(args))]for k in range(18)]
 extra=[];homo=[]
 for ty,wing in enumerate(('z','y')):
  for cls in range(4):
   row=[]
   for g,ce,u,v in args:
    flag=0
    if g==wing:
     _,i,k,l,a=R[ce-len(F)]
     flag=(i==k and a==2 and cls==(0 if i>0 else 1))or(i!=k and a==3 and cls==(2 if l>0 else 3))
    row.append(int(flag))
   extra.append(row)
  for s in [-1,1]:
   homo.append([int(g=='f' and sum((1 if h%6<3 else -1)==s for h in (u,v)[ty])==2 and F[ce][(2,1)[ty]]==s) for g,ce,u,v in args])
 gateprice=[]
 for ty,wing in enumerate(('z','y')):
  for s in (-1,1):
   row=[]
   for g,ce,u,v in args:
    z=0
    if g=='f' and sum((1 if h%6<3 else -1)==s for h in (u,v)[ty])==2:z=1+s*F[ce][(2,1)[ty]]
    if g==wing:
     _,i,k,l,a=R[ce-len(F)]
     if i==k==-s and a==0:z=-2
    row.append(z)
   gateprice.append(row)
 eql=aa+extra;lim=len(eql)+len(H)-2-18+4;rows=eql+H[2:-18]+homo+gateprice+H[-18:];nr=len(eql)

 rhs=bb+[0,0,1,1]*2+w[2:-18]+[1]*4+[0]*4+w[-18:]
 bad=[]
 for g,ce,u,v in args:
  flag=False
  if g in 'yz':
   q,c=(u,v) if g=='z' else(v,u)
   if len(q)==3:
    s=1 if sum(i%6<3 for i in q)==2 else -1
    t=4 if s==1 else 0
    flag=t not in [i%6 for i in q] or c[0]%6==t
  bad.append(int(flag))
 price=[[0,1],[1,-1],[2,-1],[3,1],[8,2],[9,-1],[13,2],[16,2],[19,2],[20,2],[21,-1],[25,2],[28,-1],[29,-2],[30,2],[32,-2],[33,2],[35,-2],[36,2],[40,-1],[41,-2],[42,2],[49,-2],[60,2],[61,2],[62,-2],[64,-2],[69,2],[70,2],[71,-2],[73,-2],[77,-2],[78,-2],[79,2],[81,2],[87,-2],[90,-2],[91,-2],[92,2],[94,2],[113,1],[115,1],[116,1],[118,1],[119,-1],[121,-1],[125,-1],[127,-1],[128,-1],[129,-1],[140,1],[141,1]]
 assert all(i<nr or v>=0 for i,v in price)
 assert sum(v*rhs[i]for i,v in price)==0
 assert all(sum(v*rows[i][k]for i,v in price)>=4*z for k,z in enumerate(bad))
 return F,R,args,rows,nr,rhs,[sum(v*rows[i][k]for i,v in price)for k in range(len(args))]


from itertools import combinations, product
def bit(n):return tuple(i for i in range(n.bit_length())if n>>i&1)
def mm(h):return sum(1<<i for i in h)
def ds(i):return 1 if i%6<3 else -1
pairs=list(combinations(range(12),2))
DARK=[mm(j for j in range(12)if (i//6==j//6 and ds(i)!=ds(j)and i%3!=j%3)or (i%6 in (0,4)and abs(i-j)==6))for i in range(12)]
F,R,G,O,nr,rh,face=profile(((0,0),(4,4)),[],[])
def gkey(k):
 ty,ce,u,v=G[k]
 if ty=='f':return None
 sig=-ds(u[0]) if ty=='x' else R[ce-len(F)][1 if ty=='y'else 2]
 return 'xyz'.index(ty),sig,mm(u+v)

def high_pair():

 bucket={}
 for k,(ty,c,u,v) in enumerate(G):
  if ty not in 'yz' or face[k] or R[c-len(F)][4]!=3:continue
  i,j=R[c-len(F)][1:3]
  raw0=i if ty=='y'else j;bucket.setdefault((ty,raw0),[]).append(mm(u+v))
 return [bucket[('y',1)],bucket[('y',-1)],bucket[('z',1)],bucket[('z',-1)]]
def rmake(extra,edges):
 n=15+len(extra);m=[0]*n
 def add(i,j):m[i]|=1<<j;m[j]|=1<<i
 for i,j in combinations(range(3),2):add(i,j)
 for h,k in pairs:
  if DARK[h]>>k&1:add(3+h,3+k)
 for i,(wing,hm) in enumerate(extra,15):
  add(wing,i)
  for h in bit(hm):add(3+h,i)
 for i,j in edges:add(15+i,15+j)
 return m
def feasible(A):
 return all((A[i]&A[j]).bit_count()+(A[i]>>j&1)<=2 for i,j in combinations(range(len(A)),2))

PRICES=[[[34,-2],[47,1],[151,2],[170,-4],[175,-4],[181,-2],[192,-1],[333,1],[335,1],[340,1]],[[35,-2],[55,1],[71,-4],[85,-4],[110,-2],[133,2],[196,-1],[306,-1],[307,-1],[337,1]]]
EXPECTED=[(1602,1440,153,2070),(2628,1224,297,531)]
def verify(hp,ig):
 core=rmake([(1,x)for x in hp[:2]]+[(2,x)for x in hp[2:]],[(0,3),(1,2)])
 n=19;W=(1,1,2,2);raw=(1,-1,1,-1)
 look={gkey(k):k for k in range(len(G)) if gkey(k) is not None and not face[k]}
 fix=[look[(w,r,h)]for w,r,h in zip(W,raw,hp)]
 pairs0=list(combinations(range(n),2));pi={ab:n+i for i,ab in enumerate(pairs0)}
 rem=[14-x.bit_count()for x in core]+[2-(core[i]>>j&1)-(core[i]&core[j]).bit_count()for i,j in pairs0]
 assert min(rem)>=0 and len(rem)==190
 bb=rem+[target-sum(row[k]for k in fix)for row,target in zip(O,rh)]
 q=dict(PRICES[ig]);assert all(i<190+nr for i in q)and sum(c*bb[i]for i,c in q.items())==-2
 bad=[];ncol=0;subcol=0
 for k,(ty,ce,u,v)in enumerate(G):
  if face[k]:continue
  far=ty=='f';wi=-1 if far else 'xyz'.index(ty);sg=0 if far else gkey(k)[1]
  fixed=(0 if far else 1<<wi)|(mm(u+v)<<3)
  if any((fixed&core[t]).bit_count()+(fixed>>t&1)>2 for t in range(n)):continue
  for ex in range(16):
   ids=bit(ex)
   if not far:
    if any(sum(W[j]==w for j in ids)>1 for w in range(3)):continue
    if any((W[j]==wi and raw[j]==sg)or(W[j]!=wi and (wi!=0 or raw[j]!=sg)) for j in ids):continue
   else:
    ax=F[ce][:3]
    if any(abs(2*ax[w]-sum(raw[j]*(1 if w==0 else -1)for j in ids if W[j]==w))>2-sum(W[j]==w for j in ids)for w in range(3)):continue
   y=fixed|(ex<<15)
   if any((y&core[t]).bit_count()+(y>>t&1)>2 for t in range(n)):continue
   hit=bit(y);ps=[pi[i,j]for i,j in combinations(hit,2)]
   if any(not rem[t]for t in ps):continue
   ncol+=1;pr=sum(q.get(t,0)for t in (*hit,*ps))+sum(c*O[t-190][k]for t,c in q.items()if t>=190)
   mismatch=bool(ids and ty in 'yz' and R[ce-len(F)][1]!=R[ce-len(F)][2])
   if not mismatch:subcol+=1;assert pr>=0
   if pr<0:bad.append((pr,ty,tuple(u),tuple(v),ids))
 assert ncol==700 and subcol==694
 expect=[(-2,'y',(c,),(11,),(1,))for c in (1,2)]if ig==0 else[(-2,'z',(2,),(d,),(2,))for d in (9,11)]
 assert bad==expect
 print('core',ig,tuple(bit(h)for h in hp),'columns',ncol,'restricted',subcol,'rhs',-2,'negative',bad)
def main():
 bk=high_pair();assert [len(z)for z in bk]==[4]*4
 cases=[];n=0
 for hp in product(*bk):
  for ym,zm in product((0,1),repeat=2):
   n+=1;edges=[(0,3),(1,2)]+([(0,1)]if ym else[])+([(2,3)]if zm else[])
   ex=[(1,x)for x in hp[:2]]+[(2,x)for x in hp[2:]]
   if feasible(rmake(ex,edges)):cases.append((hp,ym,zm))
 assert n==1024 and sorted(cases)==[(hp,0,0)for hp in EXPECTED]
 for i,hp in enumerate(EXPECTED):verify(hp,i)
 print('PASS: 256 x 4 anchor cases; two exact 19-site prices; 18+18 (1,3) forbidden.')
if __name__=='__main__':main()
