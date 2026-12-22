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

from itertools import product,permutations,combinations
from collections import Counter,defaultdict
import math,sys
def sg(t):return 1 if t%4<2 else -1
def ds(i):return 1 if i%6<3 else -1
def zzz(i):return (i%6+3)%6
def bit(n):return tuple(i for i in range(n.bit_length())if n>>i&1)
def mm(h):return sum(1<<i for i in h)
def Ks(t):
 res=[]
 for q,r in product(permutations(range(2)),repeat=2):
  for z in permutations(range(4)):
   if sum(sg(z[i])!=sg(i)for i in range(2))!=t:continue
   S=[0]*12
   def link(i,k):S[i]|=1<<k;S[k]|=1<<i
   for i in range(2):link(i,2+i);link(4+i,6+q[i]);link(8+i,10+r[i])
   for i in range(4):link(i,4+i);link(i,8+i);link(i+4,z[i]+8)
   reached={0};prev=set()
   while reached!=prev:prev=set(reached);reached|={h for i in prev for h in bit(S[i])}
   if len(reached)!=12:continue
   pair={(i,k):2-(S[i]>>k&1)-(S[i]&S[k]).bit_count()-(i//4==k//4)for i,k in combinations(range(12),2)}
   if min(pair.values())<0:continue
   res.append((S,pair,z))
 return res
def assign(S,pair,z,j,mode):
 # mode=0 C has passive Z, mode=1 D passive Y.
 activeW=1+mode;passiveW=2-mode
 acts=list(range(4))+list(range(4*activeW,4*activeW+4))
 possibles=[]
 zy=list(z) if mode else [z.index(i)for i in range(4)]
 mism=[i for i in range(4)if sg(i)!=sg(zy[i])]
 for high in ((mism if j==1 else [None])):
  pas=[]
  for i in range(4):
   base=(0 if sg(i)==-1 else 3)
   if i not in mism:pas.append([()]);continue
   if i!=high:pas.append([(base+x,)for x in range(3)]);continue
   odd=0 if sg(i)==1 else 4
   ma=zzz(odd);pas.append([(odd,ma,h)for h in range(base,base+3)if h!=ma])
  for ps in product(*pas):
   b=[2]*6;init=[0]*12
   for i,pp in enumerate(ps):
    init[4*passiveW+i]=mm(pp)
    for h in pp:b[h]-=1
   if min(b)<0:continue
   opts=[]
   for sign in (1,-1):
    R=[i for i in acts if (sg(i)if i>=4 else -sg(i))==sign];hs=range(0 if sign==1 else 3,3 if sign==1 else 6)
    opts.append([(R,h)for h in product(hs,repeat=4)if all(h.count(o)==b[o]for o in hs)])
   for l,r in product(*opts):
    masks=init.copy()
    for rr,hh in (l,r):
     for i,h in zip(rr,hh):masks[i]=1<<h
    words=tuple(mm([u for u,m in enumerate(masks)if m>>h&1]) for h in range(6));assert all(v.bit_count()==2 for v in words)
    if any(sum(w==v for w in words)>pair[bit(v)]for v in set(words)):continue
    edges=tuple(mm([i for i in range(6)if ds(i)!=ds(h)and i%3!=h%3])for h in range(6))
    if any((words[h]&words[k]).bit_count()+(edges[h]&edges[k]).bit_count()+(edges[h]>>k&1)>2 for h,k in combinations(range(6),2)):continue
    if any((S[i]&w).bit_count()+(masks[i]&edges[h]).bit_count()+int(w>>i&1)>2 for i in range(12)for h,w in enumerate(words)):continue
    # For passive exception, active parents at X and opposite wing are the omitted majority label and the odd dark's antipode, each once.
    if high!=None:
     p=4*passiveW+high;s=sg(high);odd=0 if s==1 else 4
     c=masks[p].bit_count()
     near=bit(S[p]);act=[j for j in near if j//4!=passiveW];assert len(act)==2
     req=(7 if s==-1 else 56)&~masks[p];req|=1<<zzz(odd)
     if (masks[act[0]]|masks[act[1]])!=req:continue
    possibles.append((tuple(masks),words))
 return possibles


sym=[]
for flip,swap in product(range(2),repeat=2):
 for orig in permutations(range(2)):
  pp=tuple( ((q//2)^flip)*2+orig[q%2] for q in range(4))
  ns=tuple(4*(k if not swap or not k else 3-k)+pp[t]for k in range(3)for t in range(4))
  ds0=tuple((6*((d//6)^swap)+3*(((d%6)//3)^flip)+(d%3 if not flip or d%3==2 else 1-d%3)) for d in range(12))
  sym.append((ns,ds0))
def cs(s,ns):
 v=[0]*12
 for i in range(12):v[ns[i]]=mm(ns[k] for k in bit(s[i]))
 return tuple(v)
def ch(w,ns,dd):
 v=[0]*12
 for i,row in enumerate(w):
  v[dd[i]]=mm(ns[k]for k in bit(row))
 return tuple(v)
def repk(s):return min(cs(s,ns)for ns,dd in sym)
def repw(s,w):
 rs=min(cs(s,ns)for ns,dd in sym)
 return min(ch(w[0]+w[1],ns,dd)for ns,dd in sym if cs(s,ns)==rs)


# Exact Case-31 independent column reconstruction. All real multiplicities are nonnegative integers.
from functools import cache
from collections import defaultdict
import json,zlib,base64
DARK=[mm(j for j in range(12)if (i//6==j//6 and ds(i)!=ds(j)and i%3!=j%3)or (i%6 in (0,4)and abs(i-j)==6))for i in range(12)]
pairs=list(combinations(range(12),2))
@cache
def common0():
 F,R,G,O,nr,rhs,z=profile(((0,0),(4,4)),[],[])
 X=[];Z={};near={};other=[]
 for k,(g,c,u,v)in enumerate(G):
  val=mm(u+v)
  if g=='f':
   X.append((k,val,F[c][:3],mm(h for h in range(12)if (val&DARK[h]).bit_count()+(val>>h&1)>=2)))
  else:
   key=(g,-99,-99,val)if g=='x' else (g,R[c-len(F)][1],R[c-len(F)][2],val)
   assert key not in Z;Z[key]=k;near[k]=(g,-1 if g=='x'else R[c-len(F)][4])
 return F,R,G,O,nr,rhs,z,X,Z,near
def combine0(s,p,z):
 ca=assign(s,p,z,1,0);da=assign(s,p,z,1,1)
 res=[]
 for c,ww in ca:
  for d,uu in da:
   w=ww+uu;U=tuple(v+(b<<6)for v,b in zip(c,d))
   if any((w[i]&w[h]).bit_count()+(DARK[i]&DARK[h]).bit_count()+(DARK[i]>>h&1)>2 for i in range(6)for h in range(6,12)):continue
   if any((U[a]&U[b]).bit_count()>p[a,b]for a,b in pairs):continue
   if any((s[a]&w[h]).bit_count()+(U[a]&DARK[h]).bit_count()+(U[a]>>h&1)>2 for a in range(12)for h in range(12)):continue
   res.append((ww,uu))
 return res
def replay(s,p,z,ws,sol):
 F,R,G,O,nr,rhs,face,X,Z,near=common0()
 w=ws[0]+ws[1];U=[mm(h for h in range(12)if w[h]>>a&1)for a in range(12)]
 fix=[]
 for i,m in enumerate(U):
  k=Z[(('x',-99,-99,m) if i<4 else (('y',sg(i),sg(z[i%4]),m)if i<8 else ('z',sg(z.index(i%4)),sg(i),m)))]
  assert face[k]==0;fix.append(k)
 spec={}
 for i in range(4,12):
  off=6 if i<8 else 0;rz=(U[i]>>off)&63
  if rz.bit_count()==3:
   odd=0 if sg(i)==1 else 4;rest=next(h for h in bit(rz)if ds(h)==-sg(i)and h!=zzz(odd))
   own=next(h for h in bit(s[i])if i//4==h//4)%4
   paired=z[own]if i<8 else z.index(own)
   spec[i]=(63<<off,0 if sg(own)!=sg(paired)else 1<<(off+zzz(rest)))
 cd=[2-(DARK[a]>>b&1)-(DARK[a]&DARK[b]).bit_count()-(w[a]&w[b]).bit_count() for a,b in pairs]
 need=[2-(U[a]>>h&1)-(s[a]&w[h]).bit_count()-(U[a]&DARK[h]).bit_count()for a in range(12)for h in range(12)]
 dt=[(a,b)for a,b in pairs if p[a,b]>(U[a]&U[b]).bit_count()]
 fp=[p[a,b]-(U[a]&U[b]).bit_count()for a,b in dt]
 block=mm(h for h in []) # no assumptions on fractionality or hidden solver.
 n=len(dt);oldR=[v-sum(row[i]for i in fix)for v,row in zip(rhs,O)]
 rhs2=fp+need+oldR[:nr]+cd+oldR[nr:]
 if sol[0]=='local':q=[0]*len(rhs2);islocal=True
 else:
  assert sol[0]=='ok';q=[0]*len(rhs2)
  for i,v in sol[1]:q[i]=v
  assert min(q[n+144+nr:])>=0;islocal=False
 qold=q[n+144:n+144+nr]+q[n+144+nr+66:]
 qG=[sum(c*row[i]for c,row in zip(qold,O)if c)for i in range(len(G))]
 lo=0;badpairs=[(1<<a|1<<b)for (a,b),t in zip(pairs,cd) if not t]
 f=[]
 for k,v,axis,bb in X:
  if face[k] or any(v&at==at for at in badpairs):continue
  if any((v&m).bit_count()>2 for m in U) or any((v&DARK[h]).bit_count()+(v>>h&1)>2 for h in range(12)):continue
  hit=bit(v);sat=mm(a for a,m in enumerate(U)if (m&v).bit_count()>=2);pall=mm(h for h in range(12)if (DARK[h]&v).bit_count()+(v>>h&1)>=2)
  # precompute number in each of six named coordinates.
  t0=qG[k]+sum(q[n+144+nr+t] for t,(a,b) in enumerate(pairs)if v>>a&v>>b&1)
  f.append((v,axis,pall,sat,hit,t0))
 for ii,(a,b)in enumerate(dt):
  pm=1<<a|1<<b;cc=mm(t for t in range(12)if (pm>>t&1)+(s[t]&pm).bit_count()>=2);fx=mm(h for h in range(12)if not need[12*a+h] or not need[12*b+h])
  ud=U[a]|U[b];zd=U[a]&U[b]
  # If a dark h already uses two common neighbors in P, it cannot use any more via the candidate's word.
  grouped=[([t for t in (a,b)if t//4==g],g)for g in range(3)]
  sgreq=[(len(lst),sum(sg(t)*(1 if g==0 else -1)for t in lst))for lst,g in grouped]
  count=0
  for v,ax,pall,sat,hit,t0 in f:
   if v&fx or ud&pall or sat&(s[a]|s[b]|pm):continue
   if any((v>>h&1)or (DARK[h]&v)for h in bit(zd)):continue
   if any(U[h]&v for h in bit(cc)):continue
   if any(abs(2*ax[g]-tot)>2-nn for g,(nn,tot)in enumerate(sgreq)):continue
   if any(h in spec and (v&spec[h][0])&~spec[h][1] for h in (a,b)):continue
   count+=1
   lo=min(lo,t0+q[ii]+sum(q[n+12*a+h]+q[n+12*b+h]for h in hit))
  if not count:
   if islocal:assert sol[1]==['row',a,b];return
   # A numeric Farkas model would have returned before building the chart.
   assert False,('missing physical candidates',a,b)
 assert not islocal
 for k,(g,h) in near.items():
  if face[k] or(g=='x'and k in fix)or(g!='x'and h==2):continue
  lo=min(lo,qG[k])
 # The variables count the 48 remaining F plus 24 remaining near sites, at most 120.
 assert sum(x*y for x,y in zip(q,rhs2))<120*lo,(lo,sum(x*y for x,y in zip(q,rhs2)))
def main():
 allK=Ks(1);assert len(allK)==26
 expected={1:([1,2],14,4),4:([4,7,8,11],138,69),14:([14,21],564,147),17:([17,20],238,63)}
 for i,(is0,n,num)in expected.items():
  s,p,z=allK[i];assert [ii for ii,(v,*_)in enumerate(allK)if repk(v)==repk(s)]==is0
  ws=combine0(s,p,z);assert len(ws)==n,(i,len(ws),n)
  keys={};
  for k,w in enumerate(ws):keys.setdefault(repw(s,w),k)
  assert len(keys)==num
  data=json.loads(zlib.decompress(base64.b85decode(PACK[i])))
  assert {int(k)for k in data}==set(keys.values())
  for k in keys.values():
   try:replay(s,p,z,ws[k],data[str(k)])
   except AssertionError as ex:raise AssertionError((i,k,str(ex))) from ex
  print('exact',i,is0,n,num,flush=True)
 print('PASS: 4 wing-isomorphism classes; 10 of 26 labeled jS=1 twelve-site hulls; 283 exact marked placements by symmetry.')

PACK={1:"c-nPVOO7Zv2)xUz-BJVo<|?B(K^8ecl)I;>!ZYtF%F49cU_Rx7zdzoOKR!SH`tzfGe)??w)jlJ*3~PpEhL)-2@ZTEzTARyWT+Z7bu1BlA&V9398@8xz9<|}JY9V_z%7hL1VB^|a^2XM+waV5mTmC}VDeR`Tblv2%d#`n9MTF8AcVpEG&7J~+*NIstkcKBxNI$r<<`s4c=bAmG9q=R_34667!=0<{>qCz9nVx@rwGaC#3gUiuT5G<T!xnF@y_t;^kV3Azt(og-OX1f6B-@;MKzRp+-G=;Xk->z+W;)bUhn_&^P34~H4oWD|I4LY_@pRpYqS<?dn3=u}Z<`1j?eKeEBbiwGG7(0GGXas9g4wh3@a*mI5ANF(kfclik`oMlrjeaW3pW#vxR|TAhaR9heF&$I@g!VG7l9g^N6>v}ZD+M+UbMZ9R05*(4IM_D_|80S=*$q(8BSKZr;&p+&AjJ~HZwOTLzaYeF~XDDuJ<unu@~z0-j^aF$}Q9Z9;@QmW4%yMn4o~7pHWXLmVRFE3=r6~0Sr7m<yKCZd)|2{W<}q6hPu?3Qec2cmCPKkhuOA(75$EWReQ!D;B{A4tY;APDdEE+T2F(fO(1mK*RFekoUV7Dco@Y1eNc7u0*&Q6-4p<2Le~cD$`fFVwYT}5R$$4EHj=*degGq6nGEu_LB|s|<r@Igc>@3wx*?GwBkKs)w%_K|+~0ZKv@wd2oY!wSt}1O5PIm!RN)13&!ns*EUWy4PRs1A?B`tVHQhGBVi_&PMh8JaHO_Tc`fBU7sLnZ+2&<zKEhIVE<JOubKHV1mb$!zWdgM&EwTYM=x1Wrm=RbeMkrZ#cm6655%q-sLO<ThAF?!=AGLHiGHkFEN9oVpxT^zflNU<E``igF)Zw6wFXa9XFO#1tI9^d5)56IQI4k8Bq~!-=a^^#3@0Of(%GoQPpaN;_%?o?+7>pk?c}281m!i9*c)*K|daokHr#Mx{<r5#GMC*(lVV?T@_ZY-^-0Pw*(BBq9+w)RnMA&!m*?*GZucAc523_8`+{7a2G(W$I5;cymxw2}e8>Z!t%Jqe8tx%^Z!Q*2IGTETS-gJ(W89oj{l!?;$&cWfplZS&VH5DAc+I!mxY_yw<Ck2boJ!;WDzJN$4W=NG7A{1SrcFiBQ+it<D+5qFj!|gZzrC8?()=b`0S2?e{DwQ<|+AO)q=1|Js|Y(@IU_##A$(HGO1xz52`@f~<Jez8SO_&+7Gi0be<YS!2QcZC29=!KG_{s*!E1-zK+lCpS~8v|k1|o!r{o@#{FZD}Yl2)~Wc8#;czxuO>6QL!D`i%s^}79{rj7#_u_}^IxwN^s9k~>y?}5wty1uk&4e|<@I|~jGsxdgsZas_t}yBES7z*P(^s(T5qju5VZQPk@i0`X1_yVpS4j_>9}L!EDJgL^rDpKd&m@v+>v&b)jj`r#thxl>B!gDKmP)Q@wqJ",4:"c-pO7UD6x7t=x;Br79Bq&sJPsK_2b`QrUY5bT>umv(NQO{Nm9k%?wEpKz9T5zrLk!|M>px|Ni;y@%_7{`p7>X-z}HNGd}bdU)18)A3q-7^6TzqxT)iz(eY=_7Jp}}{GxPx(G#vC9`v`_>uq@rj%l1kGhPeFF4x$cAm=xR#x5MYY3#wVGsi9(yT0C5@l?mXW8vAwM-s=%rcuh`%bH%+{^ZO0^)i^Q&A2RBCg-VVY0)NAcWuJJ6E^o-E#5l*sP*RSZM><jw{>#}t$$)Dnn8R0GDmJ4I)AYbCnY;I&ZRFcwY}DCeqAN5mKUyjN1pLv8a@=8vda2P55&;bmc0K8mWqWoOlxueS+gpfX4CAt7Bm*OrfU-UimHw=wWy`{Wxmg3vBD9X{3mN~@)cH}!I{$EkJ5YvUU@X%<VQ_DxyOhnVfOYIJ<R`DDa;?Y?)S&N+lFPi?ek;B9&B@%f2cVgugoTO-|zR;ZGh_6J@Xbf%owdDncctKj`_6WAIhU37q#^A?5;ujd~~1O*vpSAJz=|PJRauu2j{*a<~z5&!*Sg{1`ozid*6H_bHrs~`pYoz_Pv<)4%KHXa13lDp4vVZFIkM}71PeCg|U2>2Y08AJ0x?(jk#gso&#*k<Kly*N0o;RZEd{O`U7`tx3BT^-i^rwQYYQD#4pA8P;p0#4K4L@xk6ug&VFYIkIs0$CXKN-HcXLyYkOksVn1@DopS5+9va5|IcBe|^qhvL_in}`opHW103I1~YL9^-=M8uBl!c#mAjDfd6k1n~EQ-ju$#*}@F*(HK{wxLscRTOx#`lfhk@x;u%r3G>c)Z72jStKxdzW{{i%)xK{IrLj5iR@X_$g;*FVh!=_ii6R9@|cUYmZsj-uY(?Zbq*)BY18fh+93SkND6zsqGAyX3@w+d2;V_M2QswjaA*V!xJNUd?LO(Y-T$l;ue1hpXd}8`%X-s%&d5EgI`<o1Qio(9<%Z0je0Alv0Va>@7xr-YTZOoiU#X6iXhND`0)#Iz}=+8H<8<7@q>P7gHCRP5oYcvhT8{y+9u)2p(Lg@{rM`SEhn$zZUM@6Cs=<a{YE6TRd}5oc44+9bzWiCl6XVeo)UXpvQGw|;EqMSt!!7RaqYYgEVCGfE!#hUgnGiT5yhG?vPViP+dVAqC^S{s`JhLpCOPytYCwwmhmq&zRe0ajYbx*NIAL}^)o)O50(H^JOi&*J_3^XYbN{&gaDaK=E@!jyMp~;!7jC~82B-Wh;`}>=`63{)z_oI_h=c`l;p>YKaML<i!z3SLl1w5iMp9A5V#GSS?Bl)-_G0B{r099GqC<HU_KUk%ipagy+pNkv)*ea|&>=~;U!EcMJNT56btYXl8MsW^)ea`eLj8-Q_4(#+i_au&lFbiC9ItH{fAnqhFD+9p3&riX!(mkV(V|<KLa1;SO$O?k#guEET`rgBNia-$Ny>j;K$M&F(%Fcq$ktdN6;5Hg;`~nLL9P-S^yAyX?KrDZ<?5I;7fYXC%y%SYFT%yO*+uB>oegpHAUaq80W>!`8vTDmk&&oeX7CSsha!Yo-^g!`hV#hD%)Q!>uR%S}MDpAC1fqDV{H^R&>d$V^<Nfv%m8JbHIaThc!<3b1K3(j0JnGKlHGf(8ymR9b+vQe(bSwDdv^UY6`iJPQ_6zYHaF0!@cXfq2`NZV&4$AZydh6)9n%^S&d4=?_^Oom(Y%}5Db@7(F*aB7%|B_w9-<&sqW7A>5xEFaQ6dj&ByZY#$OQb1}(h;x|Do=46oNi~g2F>>@@C8r_ymGs7VOX~bQ`L}dj+i0-DmYfdjc&t{DFX`=fl&trXI4hQawr@+6o%8m1`Vh*(IEwms660^rJ|5wNZ`guEA){9mDu98?O0}uX(pCD8R9M}7CibHQfnum`SLH%L)eH-*}|d=7Tt--5~QMuM^%A!p=j(MT9F!2L6f^=N|cT&6C9-2cA1e_dx0L}4tvnqP%)+xrmC{yP%s$NW1G~C7N+n_IVc+`DLZwRr_NyF0e8k|s>-2|zCn}fiLfE08nZCRVsf2ADR&enJPsSPE~ezLw)ynYj7hn8N;Dd2R(sFRV9{5F>7?s<hz-Wxeo;F<ZJekGy#|rJT_HTd)nucJgh8AJWa&s~*+s4HcocD!P}y)13B{<ix}{^Ma%>ciM=(N~WxBNOT`#PNQ7!qVOEGR~A%YBfWD=V009C3H@^MJ-7~g3UX9Xg}d~=u7BYvT`gp5Q<j`vo^X~@Yf)Fdbi1tr$eD9b}fHX;uduLDLQ0eW&JO;Rj~O`(>AR&r#`;TEnYA#->7z{1^?V3uBwt{i&OD~|YeNO`%EtkRL4@^L1KM#EQ=+0LRG3W(Tw60>lcJ|K8eVk$3A4*)Ct%FW4In%gnTO92xjDnTwKDIqEPkC<`R*eEWc;gaYTjqUPMqOws^J{u(@HRT9@E1p97(T;6VH5Q6Ss>ea~m>+RN@l@h-FBMd-?$@FICl=A2{{>Rr^~U})(CjR_y$G#J#rDZ(vtsg94L=AiOUjO>nPM6j_W=M_z({2Tj`YSeY4vrI?s}E9%Uu%IG;89uyh_9>Z7a*Xu|r=+kw=|%lzSc5^xIn-;Yq@LwG&u5e({_)&6ek9MO#+RhyOf(RpOpsb>Exa3vJ+hmecLG9v~N?5cnPHzaIYu*QcF-&GAK~f1lZ(l26r2&kApTdJ8P_v-#IQ-?9$wND8dh3h2VCgQCVs)2^J3$rL%BEPlcHqmh+<pKE@hnC&8}#Pue4=XGx;n*>0&ih3Y;=H7=2HVC%jM7%2Cj6Eg;|HGAkd((sj?-`(e*ZFgko)CfSauI|3$KPOMd)qQ~N0H|kqodP>CRtij<7yp_HC38d0<c5Mmo{gTQSrA)i|p{~3NKaS2lufwmM=)LmgwA0A!VK#yF7Is`ZQU*sp3(cL<x_Fy_S4qiu{Q5OnG!wP$%v8Nvko%N%FR6H7|X~zNY;{CyP0?a1>S3&^HSfbRvTiuy;QS3*7*IuV01{oVZjKKtL{3&^}fP22n)>s)#_VA_ADeb{@R4Lk<D`O;u$q#CZTeb+#0o5n!A!-zhE6!wl93Gf;t<_xi%8(s&gw2unIIXoD%UDvz|&%7rnf*0<BcIxz4mtgRE%l@(-yzR*7>mW4AR9dq@nFhJi}KUVU+alI1P^8xn4BLWo-y#9!gt20_Ukr?bw3^7x0C52ZfHlB7SV20Q}_$EP(60}owl6gG_knhn@`v%u_FTjL$TsLNucr-c|gz?zONGplG#Z{1Bf`e|J8SiN7fo(?`08akBZ=6WMp>@3dxTre~g7X>qp$n({$>{xfq=gXl+!S;!^hP`$1<6SfN)?(<Ib=bGc4V=&SiemaqG&8^zX_hTy#<1_L*@jMOz6-jb!fbCv1jJ&F(>veTazSJvP*y%DAUE>V^Sta1kN4r(0+;3EUVKJs<bF&qM_$0b1bFGHBYWYx(X!g(4DUF)YKd->h{J=S{E~EHmOsr#FHv)9BDO8=2d=G9=%GSni`u$0+r3r$#LAV&{A~XhRo`9j8>R`*Wq%>P6Ea>wjbfPoq<7vgQKo;@VQlK+9XZem8&soC=%#%cP1<$ARRY)<|$q60`)$hqpAA|qi#>i<*-ZkNEg#bq;}jl>Dk#65TMS9#-O0ZMBJ$+mF=Xm?Gm<)!j=m6)fV;NBx%tMi@rljM1v+YFrk5+LrICSz>eskhlavkN8)B81>d<HsV7R@rg|rT@~obuZ2O?1MNihD1#>8(4?vkzDPDV#c!kier}tNvG-yGNZaPR1sDuGRs8lsOpLKn9JLe=oVU@vlG4W`8@}s{wwF6R8t$;aqmf3_&^<a}g$(BF~$2Oo=(}AVAh)Wso^Gw5zXQ3N9AWhNLb*N>=a%bT35vv*4w?t1~9Z(h&x66PGvb((o)$G+FC7z|o1tsCsgu_}VtQGY|V<m5m(W7Rk)GQuel(31A$Ffq$T(w4{G8Jf;3*j)L&%2~ZFOH0{ShYzVA#+qI3;RxW`+dMn-3|r~Tv)1d%ycLS(7a3akV~zrne=2g>24<F{%R(@^^(+ZL=K5)l(tHT_}`U&gqP~W8M$WjL8KP|Z6*j9>r<X#;Bf4W<FdoK5}xCVO)V;pL^!cBj2?Sc!}Sqyxr40n7*LM!Hfme=n0IDb6s8t<nu-KbPl>}p9U`&6`mG%&aXRU2*9=_3Q8O6p!Z9J83>akk8<XR$17+lB=?!2pg+z^DbSW_hPY%VKCQLJV)Me^84x1c)xTJAE3lMoom>23-EZsw*0*JG47cKza4X`~WVEi<=PS+>I--Xt`gD#-M6JsIFV%NjhD}feeOq)7jv;cZh1a9gmu0;ubuobA`*|ez-y9lX$okK$e)NyJHsMxlHYr)2*Dh_Q7q9+tkn-7(PyA-<GGTBaj0`;}fu5+l^QU#z(ZQ&+_%tA<;lL%?BIaPFyrgkP&&QG8u`<Yzw-fD1;#g+PD#let7Gs7{n7GfqQz9wtGD)A<0Lzh)*8$Qp$qW0xr5t#DfVsVma+$V_gQ8IpfZwWq^O2k93iOQ~%u&QH4SvWdP$B8-w8ESt4qXbm)g(wZ<(9qFKn>pbHJK~?q4z4DhDQbdMq?w(%0NgFpLvgAI_|v2u<2X?!!t(Uh&JZ9Vo+0#|QB!q!S)3@!f>4}9>g<HM-otN0^=EGwL7qkB_Xxb+2&JVZ;-?+-TtgZ!6KD5^q<UKKsAoHZ8e!9$R)BMQ5RjBWItiqxMXyE#?cBGeI?E~ifVVk<q8!Y3mF-xab>dD9S#=62Q%eeS0fpXvkeDRI7M)nCtSz(XyuEJeRMIIaXM!*VXd)WtN7I2Nc*U(v;T?|0S&&=8JE|)<Rh2{h?d-jXbXQ@toND5IY^5hva^DKMJcRI8?-XmcyXI%=`C;eY>$55cwtgSH*TEPbj&dT0Wvf@-#$Am@;rwAjMrc^O4nL$*`Lw&ZOHr-ju5ntg;x5-%)DJ#IURD5d*Wn~qxxVzoCeNWRRxotL%y`7ibhOvTxa?JBuP%G_v&-7#L#x6fSHblEJ6@C3Dfm2Q)9f6#`8br_?t=kIje~rS3686FQ*}15(#;RYJg1y=a<1ZtfBM4hR6HN+@$nx9@>?(0#+UQ(^hUK2bpE|At)=HL!>NhECV<W^oI^7-C=2K5)Xz_c`Mo*7-8o0BT6#4Hbmr<kXw=gX6|HZrftdB%e-9zj@f^JApu_9GhxD5-r#r4^`QOjz_j-q`Qm$shc0f4?XZn2-=6)N0?tlIB_{qxOSA3tH>+|gd-o3A<In{n<{vSX7{U5Zo76|",14:"c-pmETXOBV4cv>rb*cn_4>4Q0byqMSSwJd#4;~GQvgtG9Wb)%fQxZi24KyD5*T?zsk6$1E{Nv;J^{esmqTk1_aUJ$USMgsyYs@oYqK){ynqBz)`}m-H6+Xx=)??`3cCf7^F-N*^8NTE}=cNOYWB6}7TGij8Td*fe(Ut8&>GAGz9WQ&bjN>J?{CQmVK&`%&YCG}yaoBXT7uYZ1je54re|76u*FiszS7|mNU!mLKebD^>i}Zirqn?s|FV_{DyT-w`#L%PKJBR3=Z1GW!VmA)kbmb7GiqDRI>ie1x%E844y60k>Bx;Aad{jWODWVWDF(k;>;pZS$0l3IW_^2@uToaXA>plvxkc`82NachERKUgWC=!CDQggFZp$$@Ty7<WC=)WA>Xa%oows}8B>+y<qVL=md++;HL$2uN2*}60?(~H0AGP#Sdbm6Q6I3yLU-=lIBM~zHC#&19B>4Pf~$~n;Eu>iES`5+X_tSI&g)|0o(N2;(G<U)d16&!&}u55yfnVN$Zm}CQM400KT=}W4QI2NpSsk;^7RILK*oFX&>i$T|y#qPUdDn?gIjJw_EaOTVK<+f$Ajdz-Ci-V2TmSeMSvpt3eCBHfp>>|D!6TUbGc|gpgVK*bsXRtP_J;PJT8E6#($b|~TFDiA6SmGfSd;F@+yX~vcW1xs0{@ad=-P+lV(;N)n4#r?bx&OE-e~S|<_bL)MwY0*ikNL{_c0+BsI$w0<)qY<+!()UGQY&Hif@&qjeW+X<Uex`~;c8Wkt0B4R9&)-q^uaijnyq7CxZ#)=uyv##4luDDxNa5J?r{pGwhiC$HpR6qT41XsfoGsD;ercXu-JUn?RE-Z{NmWSdCC&*I8dpM*nOR=$M(_`4SvBqeO%JVePJ_$7SezDxy+9UTy=r3_Wxml9R{eDA#NDmy!;3+?jD<AbeFm69!@>>aq01DdUpx$9u9WsTl*P)-uE*Cz-AWy+d`^_v=TmEokqXl+c~^_kDJL%#J!x_2!)qbMZ($ZbEn@$DN7>5YXLjNT|MM)EFmXI!Z%1}CcY$_SC?Rn3Z60N#+8yFTxUiQFDFnE(=W$m_f1J0p-M^*NQxB!g%HO~36TYd_y!Cu-3dk=o<Fbfa8Q$iBJNR8Pzx5JgmN>?S1^l84a`yq)Y2NLC2-{?=ZhI8YLX1OZb`l7h$&T7%ybCD3^;Bwf|sNqb}<?{IK9Rzu7xoeHz9=S5QpKV1)0H17+@%-+@XTYswA1kKF2s(u-197`~8y<y%@uR3(lUJG<Fk@M4aB-6)db~P6G6X!GHi+VIgt5dWcsHBw`k0K}Qp_F?kSzA%%iu#KNEAv+9-OR4f^lv3h7<#Ss%6tcZE_nw%-IJH-sQq|eI9pAlHG;m0L!gc&nVXcg2Mk5*0&tOE5bG$UT*YDO_yGOI6Q_zFI?7|(B0puIxq=72C#g$xk!tB!a=ZB3FLBpKKN!|G*%V2z4HaYn`NyPOzgBoT9PsY0xQVroqa7$d2|y{&UE<S{DZH>X^TM&L~hE&fYEk|)UWEO|rAf%+WZyz{dN7&=5PMBr)=rGOBHYEF!B&7%0h0AaatxT8iCK1t>TGLP_C0T&)mJ+a?Xl#Kk>;?>|63O*|;_!fhT9T&CvAe&ymWyKg=oHwt(h33b?%@M~iL>vCS1!v$v&jXMJAl4^@_!;1@5rTQiJFd>CI^$x7<Kc{aIpa{ucujJ%6C8I~20;^oCPJ*#A_Y6&MkKVPXeEx;@@RFQDXE8%SKJYOM(q$XBgppO)-$-onZ?`($9wr9ZbJ44)}|!qxOa);04(bF)$)Ut9^o0>bKHx=hF<;NC0Hw=tBRX?YL&1X?lZ4?=rmWQ5il`_%g_8FtyAh0%@PN?+rWMnm@fe*Ex4_D;4}Bvus@hX$-J#Vig>_SD@dqgpP3gF!l2p-Jmg*gH3eY=C7&cB4~YQnDUn+OZ2<?~K--ft@26!yUA9u>y50?IK(+$Q@t-kImMWaOydlC1M1m!q@y<+6`uoePLQklS8OBsYb;VN-zkN|Oj|pix*J+v4?Tb{xli>0mW3tDXtQf0{%2&|4MhS{U=Ct~rzjFWTjLKcXvER@YfIEO=BRN74oT2Iy=;<z?>Y2#T)J-67nTdQ3>V$sY+gk2e0M)X`WZ7e~>@iusdL?);c)J!wf}W@C6D;jM4%T|;eWsSB@29W*^rCNQt3i8LPxA=5C#_{=DGPH{@09r5zND@U08*W(uJXmH-)2|$Vyty5^xF2*dkd(GM4leOQnk+xppLf|-p==z7r3{GiV|V{dg7cR?nFT1JmVee<pww>z!?A!tTx^{kS1FP()MC&dmyzvklI5&U%=YW_m@}sjLFXw@m6~0wEr1r5u&SCdVnmitmh{fn9KwBy&U=qwo&HvYO`R|_V8G#nwCKWJwwxUQ6nuLb;yiRIZKU{jtLji#O}J_9mMuUYqzN)^hMoHN_w$mgMR&_#MQ^!D%Q0pr0c<zbFu5ek@q4ip4#gA5&0dDMaGV2oZdaMKez7~w4dhvv~2f3%Kq-UpKkl<MF<6*i@wIA3&SxKlR#e>Zlx_>_S(N~Y!yW3TAdt;!bD$1IymDII=_ZDkx~3v#<9p9w1K-wlGv88_mL@lg&Wb{ZfTA68I@?Td|Yo^cSw)$dtL8GMnY>?nx=mtwuH*gbXt_mf?$M@ZxGs8R`Qxs%>1dmm+~6u)^oZfcpx~-b_W!M+%q3vL%uRu==G!_nC3Th6uH~^UVTE3eXgDpo^m~v$d8n;2B8155>_EY32VT*Q^Fb^{ufFp@_*j`pI~SWOheefA&L#Lase9hfa6x*GYidt|I?8pG5<b`|C*UUBfT3---LSfi1n8F_LI^<TV9H6c5W@Rj}$fCol45u>#U@@AHtKxUmNQ$n@1KNMT3+pT7|$50>&xiOdttn@fBB{vqU``spV5vBzUI4Ultm3d*8|M+E*(cq2F@<Bj#J@X}``RYFp=5w;y%7AWod#tDu=oOO&N?+-QDF$g$v)0OM0My!-<L!F2IjZHdBm3B_a|*9vApen)v|L<HE-?Gm`N9x0T!AFQt2GccS%KL-tZn@W5+LzfremD)S1PG06#{nhXUEz5KqrARN9DjNMUb+W!Y>qE3iCay5ga!1hUp^qrt4HRh=RUM#;E*0T_D+>)Ysa|z*LCyMLg}uL`6O=)VqP(P&issXK)a+1&_bxfeZwxGaJ5ju9861>sR}I)3+EUquv6f~9BVAc+IN^NC8aEa6p-L1hsoZ809jgJc-l;^*zE-vr>^q28N5=|xo3;lkUXnemn&nbXgB<B6I-@n!lQ(--n?jnZ_A;~1Ne~r{DVjYe^q11_py7m5jchy)d?@2xrW0MJnmwlYeBdlIBjId1QGQPm6<%-!ng-T@8b~paYh*HKpRUAv2%pDTNZGRc<hqIPEarz6(ca-iyXVX0QKGS=t*0AB4=T52BvS;5Q!M}ZMx)^yjXtZdB|A(#+e&^G@TRwtYRNhfX9J1QE4s2(6sI(!M*Apzy|=0TIn_5l&|q}gy5yjuOQp<HK6R5)WtZe2Z@y-QeZVkz%uh?aH&D?wVtlB<**p?7k1$}=K=Cm~7S^nL)X_2;`ANt8repnXqgXq#gVNm3IeBn)Z=z=tcqw`S6>0eK=jRm+-y2?);XZjOx@Qw4TP(BUjE{+uW6f`Hx(i-w(G?eFP5OLR>+jlh?VpO&rot)k*@0nX(~RS19shlzOlzk67lPUA{l_lq4StkYjdP#AeUlc`GcR85mv8RhC;T+}H}_xL`<dGIy-fX^`F+;QH1_jrKO?~u4QI3$_NhF}K9}c5aJrnMwr}S9*HVW(<H&XSXG!f|=Ay4P1bUPbW(k*O)cRU$xl1jL@X^Sl;*c@xU1J-cN)YrcMHoMEmLwhpboWv*K!W}6{{R5${-g",17:"c-qZ<OOj-}j^keL*xgK`{<W27cLg=*1+>-POC$gu_lSJec6(H#@Qn2E&pDC+k|6kh|0;j|$G`siKmYmH>tFvG<@K(Azy7uQ%YW<{KhBOHwXT=>PcuBLHaxBN$zKdUbCvjMb;e)VePaCV#-Ho;jt67nL2JVw{QdXquljtPe(<`p;^$d-`Eu~nDt@+xpM(ED`TraLZ)5Q7?&spW*vGq+_)z!FjPK<?7eC_RmoAk*4}R}&ZhUk6<P*D|F!+m!7p{v>-2B5ma51XAdi-qomR1jbVeK{j=e++BznJ$kO?{8}&Dwmh3;*lzyS9pp(kgCJyPwaW*}A{IUxM~=-+4zz=l#cx-@Kir@TYMhY%T;oz1rlB&`<th-&z=4SatHH7GH`ht#YXuFY_NSO8kcv{?yXqRqTyFkCs-|gUtueb>!d7{jo0cdd6>d{dbpf;;Fix-8!#lf39c60&G~1o!`}OU*$@;5BzV&^EbKx_)D(fsSCKe{$&1tyv_ROZ?m62vHkgEE4U)QJmY8My)}LS({W&fztAVLQ}y!a^IPzPA1<d{1cmq12H%k%(~OIu72R5{3hiFwrn5D5LwWR^`->G179O-#d1tu^8h5ns6n{c*n|HXD&ri+6g`2}nUvluS_>qP$TR+aUQFE)s7Q?+eyb*11<LDmp#q8w0tRF|0U!k{dLgiwAK14jd{VzM-`}g^7U%R~V6?3a<Xa4Cp;|qT5A+8IZ=y>YHr{4I`N8hgS+v)79Q_HVw%}joezVppKcOSlWo}GA`Rlbi<{x6Tx(|??(y0n#-Hjh*trOy${Kh+63=Z}+=cU}kNzdsnqkApGJG=9I2lcKzaBT9XB|1n+*Z~MBRHBRhTwG!L*H3p6pE5NN+jbC&w#aH}mzWR=p3>Ye})?4hd069Oy3J#gREAHWn-FH_+{Jc*fOy8}C>)!kY$6YFi8*2MY`}b@9TD}Je>HdVfrs6H`>EHc%es|+}cY&<JTNnT1m$WQyl(?A#?{RPHI3x#ca#6)qaH=tIzb)=}i?icyv3_v-r$65hK$}{I&EM>B?fdCx!8it%yq{DP`|~{-4vERd^R`Y>@@|LF{O&6r-TS?@z-`2%fv@4qZ9Xg}?%utjxXt(ewJKWmj%#1<5g(t?mt|b+Kzcsw?g{*#voug3|6uVnKTGE(J!)~;{Wy8Y#fVd`ago3A5%2wf_d)LPzKb~?o>yBuf$*1cE*9>KSWopHs4e#~UTm~y&kS%eUeln6aVPvRdk^iXH@@9nDF)7#morX<rXBZQ39&taGnRzYyoNuy%jdmX!fC<w9IuTB;0?ZCJ9yw-L->@wc#hbRffp^_O>wb(09(QzN6*-xRSO9?ibn(Qbp$7lGo27Si_jdu@xQ{Od$D%xRbM99we?<^-pR~rY@0Z>2hML_yN!_WZscqC>&J0$Z%`p+JB3iWdjh%;{XOD88&KB*jth=5|7K+pYTi2DW+!C44d8LFRlN6IH#mSCfn(uV9HU+5ARajs$9*#Ay|DstIL=D&!pr$N(#S6Op!u_a5uGG`@YK6&0~b%E%DKo#_z^4G;)ua7?@1x5f-A6M2gIMQLt4LM&v#N&eEz_egNKcK%l7>$ahlm(F>l;~eZ;@+s|=jNh7-+vv5ce0VQo>P8DGZFo;YAyA#Z6#G)df}5lLGa`o+YxXocZPEBplaDDYbu|5^R=$Jy^>e-Y&SAj%KG{@@C1zOn!jb&(4Ai^kuXSb}qxc=kQH@Cy*CW|J$e8UNbX-om5%IxXHdsB9rAJR*giq%e8MZlZ^QO!vLw#`RT!Fn#+rD?ro_B2AF*K=4l5&bX7XPG(+PvM`2?Kf=j}ev7RnZApNSW%@<Hmk9GN!hVJ^r-?9rQ1iP;V;wkt1X8|uGTUq7JbpE?f*=9@4fg;mz`^I=2b;`Zr;-*J_TOuh8Pq{eFamD;+^@P)9V7r3cEx79o7ohy#|nzGe~=7RvVout_gcgU8;h8!&HTXzYTSIMiE+l<3w*=|8rVP=7ib^@g9I=3l9Pe>l$(@=0sh^d156<P%+K^@p!|c3Fg}`d0zB|<5wGyc3F1P3aDq)r0NC*Zy@(2&K`H>$^nE!x3BWoe05uM^U;wyfe)CSQy}d*MDnR|Nvv+&K{Y4f)`e2EtzKaO{zKen$UEm~8;xy-a?jRL@mScT6BLIjsGOQp3B$(~+DmV`?OCr#dAY0}bN>Tw}dn^cX0pLWC0Z^BF#4l~G7K|@wL5=O~Y~amDO)njE04w~i99}^u2E44n3^w;^FY#G*EI2XfJtK3_=)0_r2m)X3E~qL>kMF&;iJT%-d}Low_{hGXhPVM<^{y#fWC!?QzNEl6?pnfKbb`6@D;@Je5RPJSK$Rc(fZBWF_nKUxHIW6tRuS}<dohRT!)~GvOYC81%!h-ac3q924~9pZ?A)2eXbNqnC<QRum*irK0B_(660enP6jWk#QHd!6QTKC#wkZmMW9!mTd`^!@ssgEa3y&*j@(a+YyB^0%qH#nt_LGX*c{VqEl)LzNDemgS_wvIjmWn4d^r+?|zhYIaV~BS2#v>lLVde+8E0BbuII>sqj<d--YR#nA0B2Yc7d!~D$TKP~chHO}nh^xw?mB#rq!|bWFV7gt_lzpOVN-;|!I3<pCeZ*9JcmblyJ1eee=rUc<>0R_@HA45c|<h;-FMZsq#DUI_9oK+cvr+{kxqD+2JVLw43dSr3Y#U@2(l7K<0RQQ<Qk+QUF>5dGnx1>o*jzQEO-ZAGfvDV-mytL^ef9pL2w(v`oz}qtYeL{q&qJN?%I9L#NFwhph4myPLN1=f8?O<mx_gPK+LN@J5GegJ%6tSf3tZ&9(+ZATkNj8-{SP~FNk|{|F&$P_hJ@i;^X)V0eZK%+jo!LgN6X!8O*;G&3EGW{rU{&YwQk(aA3It;=5fMxf6rw2;ls6ZU8sq9FDU&mdM>9@ut&v_Ef6oFyL=YjLpV?-<ZYOaTjzZ-(4{Sfg<4V%<#lp`sN5&xjO;}mIrT4{;W7&V?S&{{Q&6SzY5It)KDP7J)h%c4tPR@|A$G!rCLPIg#0l^{Z&!_L@?{1Ka^x*N?>zOJN)0{obbQmYC8NI_=2x-By$4(m(ZU%fO{=^6TE{P+~wK<LI~Cp;Mdv0^-f%`4D=5#hQs>AM{ro@?@j`@Un|12E>>j2PKNe%H^MpARgh&9obw~x)q;;O^Quk8UIFWT56`R3LM#VOaLR2&@+lzS0`evt$5IX;SESGEhUez+nk-4(5B%DNRUpJ)4(Ny}9ng^q@~Gd0>>b&*!h_T?ehA`)@E{3y1+A&LAAISqqNWT0&i{zx%25uWWD>y66tK7c;5bmZ@a{RHR~+ay;lUw&@0A$={{LWj1$0+(pqT189Z{zj)Bs#w_yRKCMF&KQ_zkb;<%lzwG-ym3lvix9fO_Pc0_trkLH!0iU)0|KOow{BU=wq7h##>l9OK9MiShm!5K(ugD+BIvJ$=Cr#Nfe1J1ZazxPyoi<>P{Ea)5?w<B2KU4PUZt9`b?4Q`QO85(~J5a0vbJOL4DAYJ#`jbFQyUKnxLqiWtk8fLS3Ez&f=RsE%yJ(Eari3NN$gu9%qc$bKm`fjBPGS3^9(z}}oFH2jS(b@GUa#;dXvm6_qlaTJz2c1gB?G>peU6U#JeH^_$E^-Lz9tZ1YvM&>GlCpmK%Bo6aQRxD*J;>rh4z?%h8m?R3w2RT*f0REr~vym#SL8kELBTpwZr6r7<VUaP6MaqEGN5oWzoWV?~3L|I07YfQSL>abH6_#ZyV}_y^vV?oS#KVih0Ue&K*q{Wy(2n>*4-V&vi;4L90%6Cmn&)tWIoMbAFmQ~y3h+xWgec}`#LqgwBxk_N9sHTs`#v$?w><^M*g$u8A+zH9n>CiWHUq59gZo&ecPI6X?i;B=B{djIt4tDuIP)i7;_jRYc7P40()wh`HIZw-8zR2q-2-vI?gm(70pI|P{EctxXLtef^A{VRBbl%xf2@v!73r|AtbaiBQ7G!b-x=dC<^AhWu)h@R*F)R~2;PN#g!LKe+eoaJc;U@#wP(r_;DI{60^3xUpHZfXm?NlHn*S)t&)B~!X1*uwQjTB9|DFQ=^E<8I7|jE){0wa+2>>z%euz%Nf5!5x1Ne2@nb|Ld{HY8-UVrM!&Gu3DW5hnV7psob2<PX@^u7viP1tX$nj@wQ>~9L<Cjp;C)?;^kEI<C*5!8bX-Gy?5^mx_7q^1M?RHnZQ=}ifK;ya5)0r|@C*Lpt7=nn2XGyJCs+E3#7D8D1~naF(@mv<%j@xU44Sc<}{QvI`;;&EpES@4L!d@$9IP%2;>5EQ6A3Dp3%M(*t~IpXfZpY{@LTc$vPoE_OxhvFyMZ-_-lzJ;$IVAloWNyMF#0r<NMdJ*aRk~z3+p7j?3uR#Q!1mKB}Fe6M+B#ysx0B!&-Up|{i`{u>Ei-r$2mpmf!l@gz&62KC;RvfaMtkbcT30H?!W-~%~A!G$*N9Ml^S&wB%-oQgVBp-y>h%F)_7r-{*>n6NTp{hU?|FKjPPyxo{^J)yxC9z?2-e1QAuqVUr#L|qvn{xg9zlL29XxfCP?;mKYWRyeaIEuDwrul6UMKkIKFNvsocf#qD`;Sw+-?i6m5JUs614QFDo(8!aBS5r$X4M0Tp&p>T16KmMcvki&>H`be<b`zqkrZyEJdJXO_N|R;RKg%0i=&m=5-Cvp#N-i}XCVa-e%djHIeB(`OL?-owN>3ZQ~DWCz{HpCpHh{YI+>~snTjfu9&G&iB2ii=QH;vF3$J(-Z>dBT-@RrMnK1DuZ4|y>WgNy2F+V?aNm<&z{m|=w)Z^ggd&`&qDzCHxZH2|wxa0vGfq5C_jT@uQt~~NRQUNZ=XgKjgc;f|1L^m%6Dleq*{ba`fYzXTPH|(o-Y!8;;{Jk4XE{$X?{->*)=+{8340z%<WTghfe@?zzEU`^_Or%(&{z66;$Lc*ngUk7<kEmv<R1*g%xEOY#)6_+MM%AWJNrp9<cVn8SNtV&5!)cUTMW)liH9l%=DCAo*OYF6<#hlDL*;yR;zTdV=FdgJf5{#%nwB%>0%K$?A25n+!mlEKYi#Z8D9^-YZ=iVX%Tm7~oAz+cIDx_;j!l<NUI`6B830snkO9ZkOqY6yzc_L7pF_dJ9^~}|_^x<8KfuznoJL29uQv=uc9A3@yWMth1e|cAgbtP(W<*Le(k)~-oPoOeM)yQdPUOZP};5x+##biuW3l0ez?h`98RAgA4RH?oBsJ=+bOmxooKQb~N^I{i8z6RgP3odwP4{FKKd@n7Y72w*Q=^LbRc&n|l1%w)#M2@)|6qTLGy>}L6DA{1)CKM5anHnbYePvBmWf~}jr~V*DC@O4u;ROt<D97xyZZu|Tlt6KQhmwX)6v#GIcVVgIE<Y3njCkfu4^Q%yhIcZh>4McAvbwCgP!V=lSC>Qsuh1A5*+o(+G@P9lrChK-oY2**tDy4W0<f~l?T|SdNp&MsC?t7X(vFeR4qOYDB_g))w9C6cd6%v-4CGzG0>QqZ2r49hlz~h#5Qjw*EF#Ghq7N2TC=~FN%WPSDQNpE5{ef5TRd|vF;z$e@*py_U)MjTXE4Uwiw_ZzWm8!xE682G3MiT$%3!JRooRtJo0CAX3C@dy8?dxQHS&n%()nnd#_IRl<1Ck92Sds%y=|Pau@G8w}%)YQ(!#Kx@;gK8!8^D<%-rK9zTg95L3`|R52+}ylOu3WADq)CNW6wg4=%yiPLuKZ>Ff$kqIP!NB8${`-Q`ZrK!^HxO5-XsIQ7!;0Y9Eyt3g^YdC<0;s!WP#PwG+`9{KX`D9I4uFAGw-30j&1|ZPs!IYdKh#l`5>J-9t5p@p!wt+>qt+&>A!b`77U+mE-_tPgLP2*g;$;YQOJC1?+d;@WC{f*E}a>vrugKc^O22vfaV|@EnbJ!6Yw;U)+lfI#8*+^Wz;Eq`Sc)u3P*nONnsbQ=2KAxEl8&L&?b`mh-@<?|>j3)zl7GX9%Y@3peqXK@ys{fq@&KzIK@K3_^g?e<9IwKJXrrX#iK^1`qNABx)jg-YCyT+AOrf0Kl4{X;~KVC10f1sH6(OY)fHTWOFFd$lS<1xZ5h^3RB`EG62`<nm7Zs8jIQ0+LZykNB4X*<0)nD<Oz88kf0#)Ie7V@ix^bBXE_HKCQj+j+>Yo12#yzXibNW~U}p$N8J$jgKwalOr;qYE6hAD*#z6`w(CC@R$q%ulJoe%Z?&0nkJm6w(1yFbSB=!^OL0=Bfc~8`|M0b=Ql-7&djCF}Acrf47v#AI(mQ<O_)c7Wz!gNbe2O)J-M_R*#(q3&rX~B=i!tBjbYYkI7YKQSf(wM5LDyTwNLE(gF08c73krRoG-z3~Kztfeb_pA-8N)Gr<X&V*~qq4$3QRXoUEBKusFHOmuwgvSjq&JmUkR9=QU{^_nkDO;t9CQxu6hq9$+_I;3-l}o0SEh9OQ7NV3O%_;P<Z&wTJqX4Yoa6nXw+OEnCp(_%c;4~UtrG?HktIZblkXs(BQ*tRL!kP~EDp+_f$LOTY|x-10cNbWN;uysuTYWX5W|rSDa<ND$k~M4L;4EpG3!f`PU9+c=mx(AcBiZYB@Tz`DqV%rJH%(PfJpBcAv*zEqE3k`y2KSnaNX6@gWo8Ea|ExDOtdI80I?^_YTfg@RoaQxCFi`iIB@kNeS?h1Kt@2RlT8FyBTvl~1TzooDf|knKRaP?G)|tLgJou>kdaxWHr+#etbCpyTH~GsC{$vg4uq1I!~Uc$W1>$iNZUQM*HCB0U|=64&JSqSTPo2ThwR;15m$_fNF(YkOA?H@;l7t9V0;0+7ty;@W*OA%UhiQ03&beEJ5J_BCBq`7ES%xd$Q3a^GuC$x#n+A63-uRKvfE5Tf2c1|v?@e!q|*=UW=GQLqmIu*31X3Wu^5?UG*?W4wt{&?dD+TSHn&5FEIL;MqRFZb$_@@zt3rrqsvHUB=c&1rEV_(Ea5l<yQkLks^6w7JMK%>dJl?BQSOQ2cnG4J!OKL3e{X?MkWC~SLfwW*+svn!;?Aet*9Fih9X&dS>Bz#6_bks;DWn|5w3ep7*!O*X)%u=ic@q%M9Bk;o9*k&6DO3zYObVcbBN+L;cmjG4D1n_%IQuR=nQiznFz}VD|$OyGi^k0y$jd;7Np3<avJc_%auV)8a=pjt_%$|xRgflAVjDPOkrKXaK5q1kVU0|`zN8(8Q1>Q7%e{1T;^!##{;-N~^NP5wqO1sm0$s8Cmht5IqHzVwzoQEK6Pa{Q9ZKY-(#Z;_~&pnh_@&FqjX$IvPs<R9Q+B2azg%0zp7uvhGnj-E-m80aQEBgos)!mNGsd_|YylaNkI{2V;>_39*sjSNWN`50jahUNvI;TU~RaI%}Pj~jp&|4*!MW|jv=&dr#`XOEz!e<jcH^$gIBWx2+6M&245Vf-4VpJd8B{@`i!3)))Xj<9)x~P=o$5Yd>A5*HsfCre?QnRkGd%m*k;(fC3A|(tey3~9W7pODPHr8nlR#58_RCot>#MK^}Hsbe>GR(c|#)$i?uFyks;9`!(+&dtbwOsz(TtNg=(;<*ejZD4Vb1N>3qcEGX<81T17DHyWF5vuTvS9G?g;xC#Y_UoPOG5+c1rLk?o$SH9dtk6Ygk3xt87$9w+fx~#<AAGnHe=sd5`JhNHY-LVm{tUA2zD;h5CV4s=g8WVGz=qq7mH$G<djRQDg!{LlHXHZw@AAdWrIBhj!+j>-Jnj5vF~E!i*PHdfyiO|Dw<FH%4D~5iJ6UsmPp9%0rl3ZQwFK)F8J$;L=oP2Bub@!WtDwqH^Iz!m1Y8wf`*FRK@WNh8BwfA+6@8R%EU9E@g7OcMQ@6Y9N>n!1K%Q!O)=-`AD#&xL8p3!H(0etp9r+0wlUQlD3PE9fs9Iun&*q@!Qye^2#590qHTnpR05*3^5C1`#>=t_EI~~}#z);>%G4uq+%mLm3@7=kuB<YI)R93}MA;covfa3m@<cqDy?zw=4GMvxgf~->H&mrFiS4-?BM^M_^oubcVTET50=a|^0O{r*ZuOJLZGk55DVB2kBY^8EbsHJJ5fYjz@PY=4<LfIc@J5ViKbrCSuL68Of(G{66&}x(WIA%MLjjy*Z|^+tYer@gzGo&?8a5T(yEJTkB%6rGZz1Xy%C16_7NHrAQC!7tg*F?83RGu1zsG5c(okY=^DCZ0JryN22xTX=v|RUWbg60@Rn7qPV6xmmwsV);VSjq8lzWzRO4?N%tqh^mkfy+CeP%sp&^qTolTnjVrQTTb-w2M3749G$(Y5h$p!XNM(I*3<#(Xhb&~bc&H8_9SINVtQMVGnKewo;$wn_&?lssAJY&_V93Ykh=PPLb32-Fw?frBfj?}5+Ac!%LmSF{7gx2fLcM|#gXzJz9M3+qyoQRem;@MQmZW4N;w?PT6@{p=6#Jn2=L><V~}q-2c>vca(DqadkRN20N<kcT+1sc&2SYo>}E4`xcpb|xG%*qLer>q<N-*kM;jRibz!%61HBKk|-MjbM*DoC(OmkcWB2g5;&Kz7uiI`U-P+_DWLdQI165a_gartUnl#k&WbHi-C<gx3Vi7IATmy1sPN-(K3{28N%rJUn$<M8Nl=uYO5{lt*C_&N>Rycq$X<U<9qnBWf^4|vlPWFe01a^#PBtOm+`}^NrIW7IOR`~OO;v8n^{F{;fPxn;})v0Kb?v8?@D0H5G5lNOT;k-CQFE8^=ZY*++mgk`8x$U)Sou-1IL(7jLCj)VogF#CJR&Rg;>TjATo4OMGxT)59SY?AyAmT1UGLb0_P97$smIo>a9l-8%B&Vsr5=vnj!y_Gl@P^;RT}$V{oBz-e!L{G3P`4bH3fjJkGCQ;dlBXiKjIt2U`fB<Mlpmm(*$RMRpadACsSW`uT)B`f_l?vu(UnR?59a7Kb8jH1Zg8hY+vh%yh-2F?vA{NZ7D!iLijgoBPzM6&^5P9bklyTKk^jk_EBc*_AvjRBNNkHnpZBm8AY`B4pj{+QJ`skOSWqV_dVChPays1;PmN<<mllOucrzh?o78G^8gI7S6_^KOX<7OPlH-mcO6ihv0q`k2!6F-OEu2P+=Siky=e@kO1{4t0-re=xQq2zJ(m4$KpjLK(=okg)j=ptBT%U_+t<EQW48*x>*2}LWnQbnDGj<eG-iFg0d|7)zlLzoXWH!4Ol8yL_jScbsC_kI^$?N9~n?OOsT$?y;{&TA<d|6Edne_z?7#)6!T14AIpgAso>!qcg90o5}Yjr-t#qoMpF`GcY!LTq!CvozVdz@X77)_o?8eWS*I=PuVMM(5f-v!PMN?st3rdQAuNVgTg5$7K~GO-S74O(kjM|qmCD*48>LwRb@}CzaEGP4K*TEO<s(a7&!v&`>7qj1(?X+{r9GDMB)AGEI0QT%lr<nr$a;=W!fH=~aVIbfmp5VAGEhVE(Hr(RF?h(6<$mNU6h882f#%227cW2M`{o>br9PV_yrOUG>xb$aCH+IBv$Ddcs@@VTuY~3CM1nJIS(q`Ll9Ok1-)B9~-?eAba0`-qI@MJo@>DSo2|N!7m%#alJxl)u&cHv<Oe+m|GS+Ju>)FrrAOCM7`Dj$LIXsW7)SXNKW+!x4NJx>*d}WPp5|EYhJIe@zs?VVnp?9h=9DzGr7Qcklk@{nnh(Sn0LeS9{hvwq0-P*lO-BtRLG!oISB*mbC&;1lgR8n@@2u1!ep^^1cyQzdG8BF8~Vi8NM+!P5)08<Et#&%}emGzq4%#B{8jhR1y;pDmD8K%v4r9#CJdYX9|?&^gimc8kbY@(Bysh$>x{E~n*G>-(y8Y|C_#H|=|vb7mm>&;!{G8y6|z_D^oLrtp!+f<T}Vp`zlV&u8;nLQJQvQ)`SP|>EkReV$Kkb)V;4mGkIlMp#oPs9IJUf1Yvmct>XG^QMV$Y`I`;+c=LS?Xxj=$!pcL?#bGdj_E`P0WzMlkEPUc>t|oQ25J88<<j&k9i5+KCm-Iv`8QN0hlE@v|fAis%A}&jxS;T^Ej4t>18Q;oyvet=Fg)%H&uemwkGLe7mLjilrF}iNRHk!j$-uwQr%5Bx*s6THs&TQ9qM8xN_K2@$IYgmWny`VtT#i_ma!-^^h_BAaPm>*sa#Fo2@#Smg``s;%C_di`nH4U7KC;|sG)Lnmk1rr7E#FZbA>>r3qzT^lpGpOO`8}B(&`Ypgr9u#FuK_S(5;|0i*l61s7a`+<<z6w{s?3mQFKcnGcvdZ%Z5YLk`%T+fo?{+CnH@bN~UBZh;>sd^HHeFO5MnKca-@wB@=VeE$xi0C*<;DEt6fyU4sxeEY><g0n4`UojhZc=?2h}B5ZZk2GY_LEjMx`Ui;G%^+;p!0ipPx842T+&dQ*et<>;ClN`3H35q(Jo*J9+V*l~f->uI+D22vNLK@2;xuyMZPi%&+qcZHR?8b#($;y7I{ZmkrbvjF!rUQw}ey)I>n=m~yUWOZ2vlkzP!btruu%hvroK?7bc%gUFOw14<_x|N3Hc)y4MB?L2tY-2#hjE%ozTgs5S<kMj;MQzO-LzApl*H00r?HVZl#l8;o@{t&ye={z^(q(bV%7W1zMLL1diA`t#?0<ya2qVui*>Q2V^0y-CvhD)U+QfG*N6Pf<6!Xkg&kkbXhjNqckV$vk1g)e%u>q>JColEb^&IN=u?Ou6vy+0O<gb(aj$T_GwP)m&yyWSt;4qoK)b46*`!H3<PvUB!f=<)rAO{>(XlX}c=ri-Wk^a5>D?E@62Z6XeJI*EhM#PO0XmqH4UXaf_@JE#Se<R+g+s(RQ}qf&iSrtG*Rne#7P{hI3SL@zX*8l*c$OBzeSb=ebT#oH=%`a>s>qn0CiF;)1+^6-GcFF$7U0*!dy~5fE``&@(lc5%sbP_49~s$(19s2unIr>5`L3IYmKkYcm993F3%!ucXj%low~Iuw_3;WXN>%fIdTAM5+w8b<T432>hZZMi21nh`*)=o85QdCShPq~Uwmolg1<;{0x#c~`1`Ua{B|cWr2DzLPGGs~Vw87N*Ovld}!sPa&2l{TwHIpSsMN8kRr{m7MWK8;5{%Wa;SyV@jrkD(@CFAkrN>QSlzKMRqwud03Qwhbry)x2xY}eJD^OXp%EBm3P+F_GR)0>WHLK(jrqAUAmmTLRK2k3GdK`t(vr(-@8vrlVG>2f49s&}HDmpYt^I5JS5Hm2SL!~b16dOgH$*#nb~WMn82VS|iq^`Icco-#pQnFpuOX^{iGiHjkXmxd#~Wf``U3n)VcM^vT7Tjs?9;4T#_U;WTJrGp6+F#*7~A9?M!PbxGoAAK=*VKteS^<p9e=a2-jkwyVQsB6g-PP(45%>iniAsR5VZF*$e^p<kR<XqMs<1%%}ux?wjr@B(s5G0{3waQpY3D1;-XT-a9eWdOV;YaEACJhf<z%O*|MRKt!<UIXrYC-@V>tb>}WRIkyKRaN?q?DE?++iO;mVYTI@^7n-Y|5uZ#qNh&QuIL5GkFTYzT#mFl=rA0OmR=AfEN5_u)60*IHP~QMr<v5lpxdYn`x)w2bO1^gP?vEU>R9(xS1(#^zN6!?w2?mqx+?TBG8Pq5VAMpo$P<1^PNjcC<0pI14n!yPK6`$6>ob{)_bUA{7xkhQ{2XTRFuRGGSE{(3-;&SmR+#2@~Se-_M3;-h?KVsO}d(1_#1UR*O<&uo(`Crw&nK7hSVdAPuVEQ{&p|H|0yRG2%i<^G$U6V?NCjyiYk7Vo9U10{!d4~qm~mNq&iZxZm`;*{wN*GRCdPK@WdvhvopWilB7Gb;B0fHHLlB!;23*X1DcCzSql-ZV)-M4Hc5(})b~>ATau!w8gmya%N^9seHXD9Xi}(0j{36nv~Qubsn?~kTP=u9YHI1p75<H>I?CMmR0nI7wb)QAt7Nsze)~Chve#v1Pisc?^gDwy<N9S*LbtT03{Cio&XVmf{ef^(lAN|kmF%Evzj}(?iW*->R<NrYVpd9-s_Y0TsI}K)GiIPBku;+766N86<@lHpgV3l%#gNcEEnzyTQ@G;P%%N)#5khg#q0h{r^HQy>Tdcgyi;ZCz$nxPPmIkEqA8j+M+}ZF-`?09iETz-wKIYfwWPc2t#F9lKvz}G&$LQQXRJfUB=kF-Dh`_%8bT#3F&kDDx9Y*POu%(FN_sIl%7jV-iOhOOj+9#2_OJl1Xd;M*8BFC`KL{=2S6}>Y7zg{YYr~3*1CwgQQ;p4ADi8WLd->42aV#m?sO)`v!;~vZEd;*NWR96)y;YgC(Gc-uuFH{Kp!J*?1Q;Yhivj+7TG)lpXGqoy3Ed!d7hU#zikv>ykSe)n36p1V8%E&=PIY=Q5MM{5qJKkS5?ev#Ns#r1PxAh2r@raJ7SkhFpI(xSBzOz;0+oVLX+M@=gxS(qu!q9`y5lA_FM=}Ras@h*2$oBufhWk%fO>>+6{ngRM$ZMdl-e2Ee^yl~c)A#!NIx#%!bK(}A59kfRMyf3Xjlz1Qt0Nfo%dy`3G3Ba4^9LCyQTObWc`>boLJ>~?jkK6gv{~%5YVgw=G{0A!v%}mgN}Ozxw)Cx6do+A+Lq$xHM9mf}62y4l33c2Y*<Uq54UGnNXc+MwDqcv@AWrl}{t``!9b_=VYUhGe-nK?5VI?UH?y#AI-fSs%QkcSUl0uYl(3kiz@`$pt2&A$(8tI9mlq@!!Wv-}89l=(s2&OjA5z~@WpEME>^*n7<xWO7c;CUjpNRKpDnPQ7u*2l4vn{<e8rHCL2m)Rnf5#oxPYNI@ot}IT0rIC0oWfPeps!~p<9s~mA5Pw7{k@FZ5>&HoQc6Lpt3$A5hXv+JR96ExF@|-&RgH0+gM8B3egy@HtJ=`-ZI4eKT;;x8OYN%@(pD^|_{cX!jvu$8}<_V#b0}xH6BHZkqLJk++45ojQZ%V;F#WqDUtGc*)7K~Q*bIA^mCH7(>nOU7LG8d`k89PXVN!Ms+l{7~4p4BbI1s~Z<4k=(mCJDMN2^EX_H>;8t-l}EE6bqRmRq>f>>Dm;Y=^-iWNzeLthVEH1My7K-9POxexfFh8jp#^dK|>TuhMhjntQAQJiG$L)BPu(C9*rhPWyt2Kxai`DQ^g@lHfLsF)}yjtDk1HvNtUMHv~-5uU5tBEYvsI;5}FNR0*X9K>iU+p^Oe~g?Uf*XY|L7enw+DKXQ>m4<btKi?c`C`*GES$&ZkG?B~CZflq7R8wtw2fQiyLxMWg(rgWOr>WLjF;4GA5osvu)D$-o-L(=fM_%5W<mvz3H_1+3@L0Z`p55rL{-%~I%0LMD>sPg=oO4PQ-DGMXdMDM~xA5+&P9CL<|91g<mjvgL%w{xwEX(GV~Is<@J!8Luu&{f-47-O!M5$J6N)-Q!>$>_O(JK5EQ_ryNr?DVm!MN+)ajAI`8;P;k>|39n~(D$_4VX0dSvHZ%U4ENbLjm<~woP4$)oD2<yH@`(ln<q%w;rG)t>ozeqH<q)6h3C??AMYX02D4fQ!uS!^%P&wosQizmPQEZm=eaYcOf5Z{I*@2TyIB6rNy$C0F!sH{DQ28WP5-OSS7jlgql9&XoENLXtbIc19Fj9#ORbockp^qF^Gi#c@3frSxatMoCLc@3eQ8rO)fF?fHRE$N9#8TF8f<$&98=JE3o*ONJP&k;K%0D%TRDhiF(ukKjv$w0~1h{XE+;oX^Kx_m=4t|r1Zvf)TDoOglD@Vhbtn-yNBvsl9Y5s@$np6Bg1)1sh-h`M#rXx#;dD7wisg`6zSd$)68pKV+oCHT(iH$Q`nlp&t?{owNI<BXs`48AwrJtZ?;lnOg*yi~Z)kbLFzNtt2G?4AtQ#NHBW`aifiKH5$sk2O8>{%XK;u4E}uz<!v7_{%kGNl@j+xVPx>nOJqxPDrAFum|GXO#j#O2R7$yw@38B3t^M6U4eetp74Mf2R!at-6BD&C}Yvrer^h3QY($(tL{u2B`s=SLfu|&Kb1fyhStCN`Qm-z+)Ex-M16xgfyW|b_HYJ8CueF$QH54m;Pp@fn5Hs1BH_u4M7b;gp<Zr;>~cfrW$|KXiGH*$?s*|ao9`@3}iw8N^4@@)GV|&j5Itcs0pbkN@E2#Y4M4P_*4T^Mxez%)GMG|?a}|59G2G8tCJOpzT}&Za3bcXEdV5@s6yZAmE%QY4~p(R16`>`M9SJ_KJw{;|LEcx-BQQ6!NZnzzsss?XyD2shIZ5}P{(&3xK*_<qAKJAo&?++sWu_jf8>Z+#dtcJpMk4ur7rQ2@AnK)i>$nCJT(nA%pnadk;6_Y|5MD^kB3($AUDGAP@u|4&Ul@n;7<wvJ0sO;PpI0`?vpNFGi8-6s~0W9yq<oVUAMKWW4%gRR?}_K@%NlmE~JmwR76_o-+oe2IEyMD(|D5{c;zF)5P1&SwTC;bl!|j@FiO8JEp@085^?7<h(&|c8Y)39g-H)Dh(QB}a~i$u*_Xo6Dm6l@S^p^M;z`M(J8(7vE)Bex>v5Px(%kJFs?>}sl6zDEo2Qa9K|&LAQtk-xA-h>kLg(lSVBsT8e%<K*FnpakPi+y4Rp%(_IwDFH1riil;>b2N573m$4HBD1w^CXl(<PvFNoO!1BvzkVxCyDzKCmQze5SBa^O%i!4(hmO0p%yVyX|T8!z;#YDWbZiPsy|tMRrZ3?+>Wc8QvwODwDh`L))3&o8u|o_=$M3e8Q=8p@Ph@Z0|NR{Jr#RXUAX9p|DeszYr0*^N|LzAU5)W0yTY0`eP}U+6YG5Vd-$Bj^Le(BlGD>;B5-d&=f?|?aZquTS5s-CPAU)q4OuClKh=z@Emq!JEfAG(xM(wO{R=U8U=^D17ICi+S5sxg_T<67(aV@nQWPvbhQz-bQ-f941ZD~xztlwzb3_Q^**rc>Dx}8gV`(}rE0^}c<Q`mi?(QLEFLs@#KOj8k+9%q1!Fm~MPF#Z_mQB%LA&Q47djmZZ5TS|jrRL22qlisM1%BU*6-o0ut=woJd_YiQ90ZH*iXg8;?oQ<=^Rc^;P3uGnmszQP*_R}HkPBD*f$UpxScSy3jaQ)ywTj>;YBe>)V()QZYPY%!N-SYP=@H3f=L70Xc?L#e?B?&?<wklXD%r~o%N|DkhWo+>HS5e$71T&cT=q5yMrc)2Hs`E3Sd)@u9gQufp3b=1_ul~@@;Swqr-EIr|wCk&QekYS>*)Ep7N5CS2%<xe_$Wr;&llt(4j7R#<5kSBb`UA>;ufGUMylgl1N4D^ic_A+R32Za)O(vgMC=5D3d+N7XCE7<z!#OPNAcsb(~*lY>?TCgcHd<M$SPSTdn&U2Ztiva-Lf@J%~5pbPwWy_wu8cqgG3*A{6%^csB;`IlcYJ0<<TOP*S_9k+A-jIm!!^PT+Zyj$FEeGaN?hL;6Lsgq?%gao(3s6=ujHnkKWegdMf5O(M|510bxZlp+Vf%j}b6Atc{T9rzl}@F8}1e8pOhPOWU2>H_VR#+jYp2&KCv4Bpw?M<-4in~iKR49a+F0<h$V3dsY0m*BVNJhZ!wax6>B+_R<p5L1RRu_D2@=Rh=Q>JV_3Gz;U!i9wJ#oJE}oOpYwJVY`TmFj~}!;WDbH3$Ug_A>G1|d+@;ILDrE1g~teHod;ND@KRG#Smm{C>MoEC7>A){+W9UN^tRWWZC-PpYWCpw%u;7J{#1_O!(UtRz8V2jnjoJ}`!(S-@sR#5liU|3oZs1Ke*ncnqcx?(P!5K8aH=Mn&ader8gWk-0b|_Xa`46+|Lp1W3u$ps^YqM4!>aLT9D;6CSgD#t&8^(=Xs5A(CymLz&NhxuFBzmALQRGtsK!)wli%EcE`88WcxZyw<iPsL)($@jC-d2Fdd#%WO7Z)r%ghaKk5IEKLN8NO&ZQxw?M#rl&9E?v#){9`Wq_Y3RPRGq;RB(}VK?7l8#!(8p6I(~Qd=`M1c{7^OX@U+d}kJAL7v-g*$+shBxK5GJX8uf?cAspRKRJ-i+l(>>Px9@s!CgX2^-ZV=+iN_yv8^;0^<yt=9eS>hGeuWv2909fFlFz6phFXdzj3yb5gmI*?j-05PdR_KO1dpeo0I?Q!YGiR|25=|E99nllnjnwXhEt+XTL}+pJm5O=B{C$&Vg-%jlU^Ts~Nwy;<pc<sr0E*0R91^x168m0=dSy6T5Kv#TsOIm@DBZ^eGsRB_7Hj0@K^D#|z<2Z`uxjL*oGv8iO_y?&Z$BKmW0-3(SWQuN6|?+<^nntA8>-Tj``>7gkdL*vz?4GAZZk>ko9BTdZ<ZzFLr1^S5I=9J}Gh~+al<tW#s^cIx(>UDp_d7Wlwer5nv_cPc#y4~5Vx3gJKUlyhbPv>2>yYKNiN9xOf=AAP>>$eq6w!63AeeW$*_QJ&UqOqS7CtBK8+mruB*|d(7;!n{X&IoUh%08!*b%A340>v(r<bVvLt4@<MPSdCH8pmQkd`nxjg*30c9z%;qs9K*oD4JK(xH%z;Ep!xW+@FQH>GCxbg5{Ni(GZP(Bkr+R*du40=)LG_xuknXW6Gd=>6a5)0dyH9W<!WY0sNE)4E>``1~62?s}4JDXe?Ca{O(C7n4$R(Yc3_0HTQuUC#0q}1tA}1X_H1UoaM>d&L->MY_azftTX(h8>W5RNDrV{dPy^xoCYvGXG7JI_@#I++t?AmJB4pb6hnbtw>sP9-xmm0q<?=3w$J3w4E9V|HkdJ<Y58(~m`c;Wr0LSZH?t@&tViifA6;!r@^@GWAlOSkX@-5Bfz^;%s$*DJ6;>gf{j`#nl_oK0sW}#!cDAQu^#Q6>X00l-b|F-iai-eO-oMoCDK=7^W>T~(Osn(9*arJ(GegiKOFW07t+FXcI1yYb-PV$g2S^Q>yQnXn*;W*NA6w|b$`pn*C?gAu5@q=s$wbs@96jYSb*q_+-KkQ~-ZBANA8IONCz&7AXQVd0=8Oi=q5!U`fedWJ&4CQ+T_5^pFpihwCiFp}AzA{goUh4%a0>hau67Q#Ug{=)n#oU2V35u{bEOGn^=T<<Co`p%t}Xh1wKxLNEFo>?K!yj<MtZ7oigk943m=LlN@XwDAxh;mB=v%uDzoqNxU{5*e5xF4KPMi23_5CG&@-_kp1}$9-fL2FJmxHSO&-~_Ai3I@DUJxPpbL$5gMA>C<>0g+Cz@YXR?J$UQWf9pWbYQzTqdI_Di=7EsHzcm$pMLlf1}ik8A#8l%D$x|%Iav+VmNY-Fm#kH4T0EPubn4+*qCv^;VBw8DQjk;8AV`2?!xyZ+f993uxsW4<RTI_dqYV#X^2i?ocDZpz}e<FBb>3p!4{32-wMZ?>ZI}E!{TgeE&>XqnrPIR<?_@Nk&PB-=nmibTn=ooI8$r&!O;}Z#!*K|F`aDrbx$jfLDY<DV$$~*M3ZyNo5J0$a$+b;O2VFTwvl9vn0J)pj#8(T^AJ(^GZhyiawFieF%v!B+2mc9kd6h^#xYurQZy7rn}#5&XM5-!V(Qfce$0KIOq&k60z3GP)cm7p30czk)zY0Io#0RoYDYCwB)vw?Iubkz9j!kD5Rdx6M*Xs%R;D>tRH}A4jv+Kk&-7}|S9qT^O4|(io-v5?%P36<0vuHzxBV)dvIzUtImTf~SvEdoZlT<*66~7n(>O~y8^uzvn`W3^^5_cn5=N_r9@V9`ueW^Aa>CJiV!io{Fl?Fptm@IG^O>ZJEgK9G46ba$?&|8wB4yDGLwS(a1kI6cTbT`QY0_f-@gp7Ci@hHRokGr$#%EJTELnx*<%`r0&COKfTeJt|cym-4TTV(~w^e#|M}yW$<lO7AVaZ^y)&$X0ze7Mdr=A>-ani+s4O(eO+8z&<m2qL>YJDO@bz{#A2o({U`naILEmNA_^$a-TlMhp(+{}T$H65{Yq*1SlzlsbkryNx!Om`}O1<qD~TBg~fl`3lHsz1jYHKO!VS~W|LRd{W3)vnoy4TVM6i!K?QwtW~!j`Y!9EHkpoxXM@V6V1+0vrYOi8)pl$GFK&Kq~A?VM|+ltwwy-g)=s&w(NEjYTN!O*4pRXi=+wx2$jR2T7Yqfv;=sYz92$|6t+$Xn(SRF?)EHPO5io`oNB(WA^ZIZEVG(98se!wqPzIrsLkNfF7@aEAHq{<gakTOawK1UZP}i|FRXO%hVFGo^o0O3#TC@-Qti5;JIMGOj$SIueDn!!68(#=JCY!TIdbFHOsh*Zo37_n0Rr}tJu4Wo}_wuU?o6Xe&34D)2A6GRKJR1R6rczOcY=UR}<vnq`gu_cX4eyjDF_a&?TN4NYaa}>4(&}Ge4V4?gnq4xK<v3VR#i{kFN#-adYL3%QoINAqzs5x`54TC-d?=a{sO_;{E9t$q72M8juQAz|=0qgftaRNSM`}JgYRE}H=z!{9MM+L9lqWvtTSmm2GUAa|;hCFNKX?7<87{R_qt94j>ZlAgb5F6a&p8qtuI0e36zw8x^C?PrL>LTIt#a@7Zi1l*cs=5z$Bpf2+fGf=9Q!e0d-O+m>6U&Tz2+po{!G<-+}2K(ItL0t0oto)zf9RVT$mc-j2Xi+ya=pY$xLmRSvW)H5SsT?3GbH3o&DD2CQI|YF->@~Y^g`-@U|wU>w)MrQ}YBgolLVU$FY4RqFc$9>tk8QZ1bnNxT&7GQXbUPQ{_D7;t!nX)FaJA+8?6{tD0~4K%+tf&Zjg(lW2aF=*>|VO=zALYw598pZ09x`pCE%MlMxtMrh8~9HbmGY(KR`ojKn$TFW}<6L`z1oTjN$31(Yqk-F8ieLm(GHsLxdy51``QVeaG9~P{mp9&q?0P&9kW??`yHCK?P4$Q|L_U6kqu~EX_xy-o(HpRNoo6-=K^MPU8)A&uikUN<!j^hT7{8R|lG*`m}V7A!~-kC@p##7uhML{>4V`K3QPFo-8j5Lr;_uMg*LK&z!f*1SL46!(rJ&j=~POr5-62Ub_cyk6}l{`6}#f<=-{wbV7$Y~r8dK-r;aZcgp`)y9xb{wBMU`a{k$^lE9#gTBnXte@oqGZ4U;*7TKl~b37dVcy7bh9C7CKIUZV+diFXKE9+Pic~muzku_<vg}(invdXD>U_hL$%c8-VoCYTS||WW6p4U%3Y<;KjAmtX~;v*0lZrpt(@$J?E>zZz@2qdcD+{lh#SA#%+Gk&&9EHjkuKw>{1P6Y%tc$y4xUO&^FMhGeb-O>&k@2xXx3VnqH(E3fYC+f;!6%IbRa)j94%@rDD{<<)2ZPez|BIFd<SPbh7|4auu`?hg#1S_b)+x(%-pqy6Y7rb8fB=7A4@$y%w~&KW2oWIc~EJ;Vi}XO$rC~OP*4s?YEzB*fovz|LZuz~6O&V<B$5Nu75S1=^hlwf*Jt6##{p6T{VmfKd%9+m2+)WnhI+}X{IUa$AAUa$YL<y_+L;9rkO2#0;MuclXrymzn3&fj0=Sy1XpT~hA|6V9<Dy^qXNo+HWFqSg>JYK}%-9|C;P-q+4yS+5mZHe9o~CFuTa8le6r$jkQG9F9JmQ=~Y(o2t(@nr$Wsz1hJg1ClLmK3ep5uoVahrTln}&>Z$#$!hn3y>%bCn!4GKkzOl}wK@s>-z>0;VA$wz3VEO<#z^i{fxa-(#qD3kDi9hBc!QRa&3Gx8an!J`?4I!z4}C?-RdptrUvB`!hzbvd!Rd#-N0hTk+}jpFQ3F(bG@=XHWl-VpXZ>@+(u372+p6eg30Yzp(c_fADxMYHU^eW~24U$nH%Y#3?_ZGNrl58LwPFM>bP?OskVm?~`vQ7@3}=w}~1}Ta1_a`|tnyZ)}4mB>"}
if __name__=="__main__":main()
